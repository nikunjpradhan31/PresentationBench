# PresentationBench

A reusable, generator-independent benchmark for evaluating scientific
paper-to-slide communication. This is an evaluation project: it builds and scores
a *scientific reference model* against the **visible content of PDF slides only**
(no speaker notes, narration, or hidden objects).

## Status

Scaffold + M0–M3 implemented: upstream reuse audit, data ingestion, reference
model construction, and the core P0 metrics (IWCC, EG, SF, audience depth) plus
efficiency, with one complete paper-to-score evaluation on a development paper
(DreamBooth, CVPR 2023).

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

# build + review + freeze a reference model
presentationbench reference build --paper 23180
presentationbench reference export-review --paper 23180
presentationbench reference validate --paper 23180
presentationbench reference freeze --paper 23180 --reviewer <id>

# evaluate a deck
presentationbench evaluate --paper 23180 --deck 23180_DECKBENCH --profile UG10 \
    --reference-mode automatic
```

## Model endpoints

- Text/VLM via Ollama cloud (`https://ollama.com/v1`, OpenAI-compatible).
- Text: `deepseek-v4-pro:0813`; VLM: `deepseek-v4.1-flash`.
- Local embeddings: `qwen3-embedding:4b` (ollama `localhost:11434`).

See `docs/upstream_integrations.md` for the upstream audit and reuse decisions.
