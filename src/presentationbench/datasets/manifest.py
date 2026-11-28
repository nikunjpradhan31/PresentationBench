"""Dataset manifest handling (spec 4.1).

Load the DECKBench paper/slide URL manifest, build PaperRecord/DeckRecord
objects, compute SHA-256 checksums, and download source PDFs.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterator

import requests

from ..schemas import (
    DeckRecord,
    DeckSourceType,
    PaperRecord,
    ProfileProvenance,
)
from ..config import PROJECT_ROOT

THIRD_PARTY = PROJECT_ROOT / "third_party"
DECKBENCH_MANIFEST = THIRD_PARTY / "deckbench" / "data" / "paper_slide_urls.json"


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_deckbench_manifest(path: str | Path = DECKBENCH_MANIFEST) -> dict[str, dict[str, Any]]:
    return json.loads(Path(path).read_text())


def load_manifest(path: str | Path) -> list[PaperRecord]:
    """Load a curated manifest JSONL into PaperRecord objects."""
    path = Path(path)
    records: list[PaperRecord] = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(PaperRecord.model_validate_json(line))
    return records


def save_manifest(records: list[PaperRecord], path: str | Path) -> None:
    """Write PaperRecord objects to a manifest JSONL file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        for rec in records:
            f.write(rec.model_dump_json(exclude_none=True) + "\n")


def iter_deckbench_records(
    conferences: set[str] | None = None,
) -> Iterator[PaperRecord]:
    """Yield PaperRecords from the DECKBench manifest, with author slides as a deck."""
    data = load_deckbench_manifest()
    for paper_id, meta in data.items():
        if conferences and meta.get("conference") not in conferences:
            continue
        deck = DeckRecord(
            deck_id=f"{paper_id}_AUTHOR",
            source_type=DeckSourceType.human_authored,
            generator="author",
            source_url=meta.get("slides_url"),
            profile_id=None,
            profile_provenance=ProfileProvenance.unknown,
            format="pdf",
        )
        yield PaperRecord(
            paper_id=paper_id,
            title="",
            domain=meta.get("conference"),
            source_url=meta.get("paper_url"),
            source_pdf=None,
            split="development",
            decks=[deck],
        )


def download(url: str, dest: str | Path, *, timeout: int = 120) -> Path:
    """Download a file to dest, skipping if already present with nonzero size."""
    dest = Path(dest)
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=timeout) as r:
        r.raise_for_status()
        tmp = dest.with_suffix(dest.suffix + ".part")
        with open(tmp, "wb") as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)
        tmp.replace(dest)
    return dest
