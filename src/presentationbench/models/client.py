"""OpenAI-compatible model client with caching, retries, and JSON validation.

Wraps chat completions behind a thin interface so the same code drives the
Ollama cloud gateway (https://ollama.com/v1) or any other OpenAI-compatible
endpoint. Supports text and image inputs (vision) and schema-validated JSON
responses with bounded retries (spec section 9).
"""

from __future__ import annotations

import json
import logging
import os
import time
from typing import Any, Iterable, Optional, TypeVar

from openai import OpenAI

from ..schemas import BaseModel  # noqa: F401  (re-export convenience)

logger = logging.getLogger(__name__)

T = TypeVar("T", bound=BaseModel)


class ModelClientError(RuntimeError):
    pass


class ModelClient:
    def __init__(
        self,
        base_url: str,
        api_key: str | None = None,
        model: str = "deepseek-v4-pro:0813",
        temperature: float = 0.0,
        cache: Any | None = None,
        max_retries: int = 3,
        timeout: float = 300.0,
        reasoning_effort: str | None = "low",
    ):
        self.base_url = base_url
        self.model = model
        self.temperature = temperature
        self.cache = cache
        self.max_retries = max_retries
        self.reasoning_effort = reasoning_effort
        self._client = OpenAI(
            base_url=base_url,
            api_key=api_key or os.environ.get("OLLAMA_API_KEY", ""),
            timeout=timeout,
            max_retries=0,  # we implement our own bounded retry for validation
        )

    # -- raw completion ------------------------------------------------------

    def complete(
        self,
        messages: list[dict[str, Any]],
        *,
        model: str | None = None,
        temperature: float | None = None,
        max_tokens: int | None = None,
        use_cache: bool = True,
        **kwargs: Any,
    ) -> dict:
        """Return the full completion object (cached)."""
        use_model = model or self.model
        use_temp = self.temperature if temperature is None else temperature
        params: dict[str, Any] = {"temperature": use_temp}
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        if self.reasoning_effort is not None:
            params.setdefault("extra_body", {})
            params["extra_body"]["reasoning_effort"] = self.reasoning_effort
        params.update(kwargs)

        key = None
        if use_cache and self.cache is not None:
            key = self.cache.request_hash(use_model, messages, params)
            hit = self.cache.get(key)
            if hit is not None:
                return hit

        last_err: Exception | None = None
        for attempt in range(self.max_retries):
            try:
                resp = self._client.chat.completions.create(
                    model=use_model, messages=messages, **params
                )
                payload = json.loads(resp.model_dump_json())
                if use_cache and self.cache is not None and key is not None:
                    self.cache.put(key, payload)
                return payload
            except Exception as e:  # noqa: BLE001 - surface as ModelClientError
                last_err = e
                logger.warning("model call failed (attempt %d/%d): %s", attempt + 1, self.max_retries, e)
                time.sleep(2 ** attempt)
        raise ModelClientError(f"model call failed after {self.max_retries} attempts: {last_err}")

    def complete_text(
        self,
        messages: list[dict[str, Any]],
        *,
        model: str | None = None,
        max_tokens: int | None = None,
        use_cache: bool = True,
        **kwargs: Any,
    ) -> str:
        payload = self.complete(
            messages, model=model, max_tokens=max_tokens, use_cache=use_cache, **kwargs
        )
        try:
            choice = payload["choices"][0]
            message = choice["message"]
            content = message.get("content") or ""
            # Reasoning models emit a "reasoning"/"reasoning_content" field before
            # "content"; a small max_tokens can truncate during the thinking phase.
            if not content and choice.get("finish_reason") == "length":
                raise ModelClientError(
                    "completion truncated by max_tokens during reasoning; "
                    "increase max_tokens (current=%r)" % max_tokens
                )
            return content
        except (KeyError, IndexError) as e:
            raise ModelClientError(f"unexpected completion shape: {payload}") from e

    # -- JSON completion -----------------------------------------------------

    def complete_json(
        self,
        messages: list[dict[str, Any]],
        schema: type[T],
        *,
        model: str | None = None,
        use_cache: bool = True,
        retries: int | None = None,
        **kwargs: Any,
    ) -> T:
        """Complete and parse into a validated Pydantic model.

        Retries on empty or unparseable responses, bypassing the cache on retry so
        a transient empty response does not poison the result.
        """
        attempts = retries if retries is not None else self.max_retries
        last_err: Exception | None = None
        for attempt in range(attempts):
            raw = self.complete_text(
                messages, model=model, use_cache=use_cache, **kwargs
            )
            if not raw.strip():
                last_err = ModelClientError("empty model response")
                use_cache = False
                time.sleep(2 ** attempt)
                continue
            try:
                return self._parse_json(raw, schema)
            except ModelClientError as e:
                last_err = e
                use_cache = False
                time.sleep(2 ** attempt)
        raise ModelClientError(
            f"complete_json failed after {attempts} attempts: {last_err}"
        )

    @staticmethod
    def _extract_json(text: str) -> str:
        text = text.strip()
        if text.startswith("```"):
            # strip fenced code blocks
            lines = text.splitlines()
            if lines and lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].strip().startswith("```"):
                lines = lines[:-1]
            text = "\n".join(lines).strip()
        # tolerate leading prose before the JSON object
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end != -1 and end > start:
            return text[start : end + 1]
        return text

    @classmethod
    def _parse_json(cls, text: str, schema: type[T]) -> T:
        cleaned = cls._extract_json(text)
        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError:
            try:
                import json_repair  # type: ignore

                data = json_repair.repair_json(cleaned, return_objects=True)
            except Exception as e:  # noqa: BLE001
                raise ModelClientError(f"invalid JSON from model (unrepairable): {e}") from e
        try:
            return schema.model_validate(data)
        except Exception as e:  # pydantic ValidationError
            raise ModelClientError(f"JSON did not match schema {schema.__name__}: {e}") from e

    # -- vision helpers ------------------------------------------------------

    @staticmethod
    def image_message(
        text: str, image_paths: Iterable[str], *, detail: str = "auto"
    ) -> dict[str, Any]:
        """Build a user message embedding images as base64 data URLs."""
        content: list[dict[str, Any]] = [{"type": "text", "text": text}]
        for path in image_paths:
            with open(path, "rb") as f:
                data = f.read()
            import base64

            b64 = base64.b64encode(data).decode("ascii")
            ext = os.path.splitext(path)[1].lstrip(".").lower() or "png"
            content.append(
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/{ext};base64,{b64}",
                        "detail": detail,
                    },
                }
            )
        return {"role": "user", "content": content}
