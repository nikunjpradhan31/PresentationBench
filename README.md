# PresentationBench

A reusable, generator-independent benchmark for evaluating scientific
paper-to-slide communication. This is an evaluation project: it builds and scores
a *scientific reference model* against the **visible content of PDF slides only**
(no speaker notes, narration, or hidden objects).

## Status

Agent-verified benchmark on 20 DECKBench papers (40 decks: 21 AUTHOR + 21 DECKBENCH
HTML). All plan metrics are implemented: IWCC, EG (P/R/A/I), SF, AA (depth + PK/CR/LA),
budget/WCE/redundancy/information-density, narrative coherence, visual quality, and
comprehension answerability (CA). GRAD10/30 are distinct intermediate profiles between
UG and RES. References are agent-verified (see `annotation/verify.py`); verification
failures are quarantined, not scored. PPTAgent generation is a future phase.

## Layout

- `src/presentationbench/` — package (schemas, parsing, annotation, evaluation,
  models, adapters, datasets, pipeline, reporting, cli).
- `configs/` — `models.yaml`, `profiles.yaml`, `benchmark.yaml`,
  `upstream_versions.yaml`.
- `data/` — downloaded papers/decks/assets and parsed outputs (gitignored).
- `third_party/` — pinned upstream clones (gitignored; commits in
  `configs/upstream_versions.yaml`).
- `results/` — evaluation reports (gitignored).

## Quick start

```bash
python -m venv .venv && .venv/bin/pip install -e .
cp .env.example .env   # set OLLAMA_API_KEY

# verify model endpoints
presentationbench models probe

# inspect the DECKBench manifest
presentationbench datasets inspect --source deckbench

# normalize papers/decks (renders images; --transcribe for raster decks)
presentationbench parse --manifest data/manifests/papers.jsonl

# build + verify + freeze a reference model (auto-verified; quarantined on failure)
presentationbench reference build --paper 1041
presentationbench reference verify --paper 1041          # or --all --no-llm for deterministic checks
presentationbench reference export-review --paper 1041
presentationbench reference validate --paper 1041

# evaluate a deck (all profiles; DECKBench decks are screening across profiles)
presentationbench evaluate --paper 1041 --deck 1041_AUTHOR --profile UG10 --reference-mode verified
presentationbench evaluate-batch --profile UG10 --reference-mode verified  # or --profile GRAD10 etc.

# see plan.txt for the 6 profiles (UG10/30, GRAD10/30, RES10/30) and all metrics
```

## Model endpoints

- Text/VLM via Ollama cloud (`https://ollama.com/v1`, OpenAI-compatible).
- Text: `deepseek-v4.1-flash` (reference/verifying); `glm-5.3-flash` (verification/QA); VLM: `deepseek-v4.1-flash`.

See `docs/upstream_integrations.md` for the upstream audit and reuse decisions.
