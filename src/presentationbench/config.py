"""Configuration loading helpers.

Reads the YAML files under configs/ and exposes typed-ish accessors plus a
factory for the model client. Credentials come from environment variables via
python-dotenv (.env), never from config files.
"""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

from .models import ModelCache, ModelClient

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_DIR = PROJECT_ROOT / "configs"

load_dotenv(PROJECT_ROOT / ".env")


@lru_cache(maxsize=None)
def load_yaml(name: str) -> dict[str, Any]:
    path = CONFIG_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"config file not found: {path}")
    with open(path) as f:
        return yaml.safe_load(f) or {}


def models_config() -> dict[str, Any]:
    return load_yaml("models.yaml")


def profiles_config() -> dict[str, Any]:
    return load_yaml("profiles.yaml")


def benchmark_config() -> dict[str, Any]:
    return load_yaml("benchmark.yaml")


def upstream_versions() -> dict[str, Any]:
    return load_yaml("upstream_versions.yaml")


def get_profile(profile_id: str) -> dict[str, Any]:
    profiles = profiles_config().get("profiles", {})
    if profile_id not in profiles:
        raise KeyError(f"unknown profile_id {profile_id!r}")
    return profiles[profile_id]


def build_client(role: str = "verification", *, cache_dir: str | None = None) -> ModelClient:
    """Build a ModelClient for a configured role (spec section 9)."""
    cfg = models_config()
    defaults = cfg.get("defaults", {})
    role_cfg = cfg.get("roles", {}).get(role, {})

    base_url = defaults.get("base_url", "https://ollama.com/v1")
    api_key_env = defaults.get("api_key_env", "OLLAMA_API_KEY")

    cache_path = cache_dir or cfg.get("cache", {}).get("path", "data/parsed/model_cache")
    cache = ModelCache(cache_path)

    return ModelClient(
        base_url=base_url,
        api_key=os.environ.get(api_key_env),
        model=role_cfg.get("model", defaults.get("model", "deepseek-v4-pro:0813")),
        temperature=role_cfg.get("temperature", 0.0),
        cache=cache,
        timeout=defaults.get("timeout_seconds", 300),
        reasoning_effort=defaults.get("reasoning_effort", "low"),
    )
