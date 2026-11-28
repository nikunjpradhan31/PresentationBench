"""Disk-backed response cache for LLM calls (spec section 9).

Keys are SHA-256 hashes of (model, messages, parameters). Enables resume without
duplicate charges. Cached entries are written atomically to a directory of JSON
files so interrupted runs are resumable.
"""

from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from pathlib import Path
from typing import Any, Optional


def _stable_dump(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


class ModelCache:
    def __init__(self, cache_dir: str | Path):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()

    @staticmethod
    def request_hash(model: str, messages: list[dict], params: dict[str, Any]) -> str:
        payload = {"model": model, "messages": messages, "params": params}
        return hashlib.sha256(_stable_dump(payload).encode("utf-8")).hexdigest()

    def _path(self, key: str) -> Path:
        return self.cache_dir / f"{key}.json"

    def get(self, key: str) -> Optional[dict]:
        path = self._path(key)
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text())
            # Treat truncated files (e.g. interrupted write) as a miss.
            if "response" not in data:
                return None
            return data["response"]
        except (json.JSONDecodeError, OSError):
            return None

    def put(self, key: str, response: Any) -> None:
        path = self._path(key)
        record = {
            "key": key,
            "created_at": time.time(),
            "response": response,
        }
        tmp = path.with_suffix(".tmp")
        with self._lock:
            tmp.write_text(json.dumps(record, default=str))
            os.replace(tmp, path)
