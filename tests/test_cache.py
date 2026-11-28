"""Tests for the disk-backed model cache (spec 9)."""

import json

from presentationbench.models.cache import ModelCache


def test_put_and_get(tmp_path):
    cache = ModelCache(tmp_path / "cache")
    key = cache.request_hash("m", [{"role": "user", "content": "hi"}], {"temperature": 0})
    assert cache.get(key) is None
    cache.put(key, {"choices": []})
    assert cache.get(key) == {"choices": []}


def test_truncated_file_is_miss(tmp_path):
    cache = ModelCache(tmp_path / "cache")
    key = cache.request_hash("m", [{"role": "user", "content": "hi"}], {})
    (tmp_path / "cache" / f"{key}.json").write_text("{")  # truncated
    assert cache.get(key) is None


def test_hash_is_deterministic_and_sensitive(tmp_path):
    c = ModelCache(tmp_path / "c")
    a = c.request_hash("m", [{"role": "user", "content": "x"}], {"t": 0})
    b = c.request_hash("m", [{"role": "user", "content": "x"}], {"t": 0})
    c2 = c.request_hash("m", [{"role": "user", "content": "x"}], {"t": 1})
    assert a == b
    assert a != c2
    assert len(a) == 64
