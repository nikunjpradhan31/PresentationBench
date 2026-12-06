"""Command-line interface (spec section 12).

Subcommands are implemented incrementally; commands not yet wired raise a clear
error rather than producing fabricated output.
"""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .config import build_client


def _cmd_models_probe(args: argparse.Namespace) -> int:
    """Verify the configured model endpoints are reachable."""
    print("Probing model endpoints ...")
    text_client = build_client("verification", cache_dir=args.cache_dir)
    text = text_client.complete_text(
        [{"role": "user", "content": "Reply with exactly: ok"}], max_tokens=1000
    )
    print(f"  text model {text_client.model}: {text!r}")
    return 0 if text.strip() else 1


def _cmd_datasets_inspect(args: argparse.Namespace) -> int:
    """Inspect an upstream dataset manifest."""
    from collections import Counter
    from pathlib import Path

    source = args.source
    if source == "deckbench":
        path = (
            Path(__file__).resolve().parents[2]
            / "third_party/deckbench/data/paper_slide_urls.json"
        )
        data = json.loads(path.read_text())
        confs = Counter(v["conference"] for v in data.values())
        years = Counter(v["year"] for v in data.values())
        print(f"deckbench manifest: {len(data)} entries at {path}")
        print(f"  conferences: {dict(confs)}")
        print(f"  years: {dict(years)}")
        return 0
    print(f"unknown source: {source}")
    return 1


def _cmd_datasets_prepare(args: argparse.Namespace) -> int:
    """Build a curated manifest JSONL from an upstream source."""
    from .datasets.manifest import (
        iter_deckbench_records,
        save_manifest,
    )

    manifest_path = args.manifest or "data/manifests/papers.jsonl"
    records = list(iter_deckbench_records())
    save_manifest(records, manifest_path)
    print(f"wrote {len(records)} records to {manifest_path}")
    return 0


def _cmd_parse(args: argparse.Namespace) -> int:
    from .pipeline import run_parse

    manifest = args.manifest or "data/manifests/papers.jsonl"
    client = None
    if args.transcribe:
        from .config import build_client

        client = build_client("visual")
    summary = run_parse(manifest, transcribe=args.transcribe, client=client)
    print(json.dumps(summary, indent=2))
    return 0


def _cmd_reference(args: argparse.Namespace) -> int:
    from pathlib import Path

    from .annotation.reference import build_candidate_reference
    from .annotation.review import (
        export_review_markdown,
        freeze_reference,
        load_reference,
        validate_reference,
    )
    from .config import PROJECT_ROOT, build_client
    from .datasets.manifest import load_manifest
    from .parsing.paper import load_parsed_paper

    manifest = load_manifest(args.manifest or PROJECT_ROOT / "data/manifests/papers.jsonl")

    # verify with --all does not need single-paper lookup
    if args.action == "verify":
        from .parsing.paper import load_parsed_paper as _lpp
        from .annotation.verify import verify_and_freeze
        from .annotation.review import load_reference as _lr

        if args.all:
            candidates = [p.paper_id for p in manifest]
        else:
            if not args.paper:
                print("specify --paper or --all", file=sys.stderr)
                return 1
            candidates = [args.paper]
        for pid in candidates:
            cpath = PROJECT_ROOT / "data/candidate_references" / f"{pid}.json"
            gpath = PROJECT_ROOT / "data/references" / f"{pid}.json"
            ppath = PROJECT_ROOT / "data/parsed/papers" / f"{pid}.json"
            if not cpath.exists():
                print(f"candidate missing for {pid} at {cpath}", file=sys.stderr)
                continue
            ref = _lr(cpath)
            parsed = _lpp(ppath) if ppath.exists() else None
            page_texts = parsed.pages if parsed else []
            client = None
            if not args.no_llm:
                try:
                    from .config import build_client as _bc
                    client = _bc("verification")
                except Exception as e:
                    print(f"  warning: LLM unavailable for {pid}: {e}", file=sys.stderr)
            out_path = gpath if not args.no_freeze else PROJECT_ROOT / "data/references" / "verify_logs" / f"{pid}.verify.json"
            report = verify_and_freeze(ref, page_texts, out_path, client=client)
            print(f"  {pid}: {report['status']} issues={report['issues'][:2] if report['issues'] else []} actions={report.get('actions',[])}")
        return 0

    paper_id = args.paper
    if not paper_id:
        print("specify --paper", file=sys.stderr)
        return 1
    paper_rec = next((p for p in manifest if p.paper_id == paper_id), None)
    if paper_rec is None:
        print(f"paper {paper_id} not found in manifest", file=sys.stderr)
        return 1

    parsed_path = PROJECT_ROOT / "data/parsed/papers" / f"{paper_id}.json"
    if not parsed_path.exists():
        print(f"parsed paper missing at {parsed_path}; run 'parse' first", file=sys.stderr)
        return 1
    parsed = load_parsed_paper(parsed_path)

    candidate_path = PROJECT_ROOT / "data/candidate_references" / f"{paper_id}.json"
    gold_path = PROJECT_ROOT / "data/references" / f"{paper_id}.json"

    if args.action == "build":
        client = build_client("reference_extraction")
        ref = build_candidate_reference(paper_id, parsed, client, paper_rec.source_sha256 or "")
        candidate_path.parent.mkdir(parents=True, exist_ok=True)
        candidate_path.write_text(ref.model_dump_json(indent=2))
        print(f"wrote candidate reference to {candidate_path}")
        print(f"  claims={len(ref.claims)} evidence={len(ref.evidence)} questions={len(ref.questions)}")
        return 0

    if args.action == "export-review":
        ref = load_reference(candidate_path)
        review_path = PROJECT_ROOT / "data/candidate_references" / f"{paper_id}.review.md"
        export_review_markdown(ref, review_path)
        print(f"wrote review worksheet to {review_path}")
        return 0

    if args.action == "validate":
        ref = load_reference(candidate_path)
        issues = validate_reference(ref)
        if issues:
            for i in issues:
                print(f"ISSUE: {i}")
            return 1
        print("reference valid")
        return 0

    if args.action == "freeze":
        from datetime import date

        ref = load_reference(candidate_path)
        ref = freeze_reference(
            ref,
            reviewer_id=args.reviewer,
            review_date=date.today().isoformat(),
            out_path=gold_path,
        )
        print(f"froze verified reference to {gold_path} (hash={ref.content_hash[:12]})")
        return 0

    print(f"unknown action {args.action}", file=sys.stderr)
    return 2


def _run_eval(paper_id, deck_id, profile_id, reference_mode, project_root):
    from .config import PROJECT_ROOT, build_client, get_profile
    from .evaluation.evaluate import evaluate_deck
    from .parsing.deck import load_slides
    from .parsing.paper import load_parsed_paper
    from .schemas import Reference

    if reference_mode == "verified":
        ref_path = project_root / "data/references" / f"{paper_id}.json"
    else:
        ref_path = project_root / "data/candidate_references" / f"{paper_id}.json"
    if not ref_path.exists():
        raise FileNotFoundError(f"reference missing at {ref_path}")

    reference = Reference.model_validate_json(ref_path.read_text())

    deck_path = project_root / "data/parsed/decks" / f"{deck_id}.json"
    if not deck_path.exists():
        raise FileNotFoundError(f"parsed deck missing at {deck_path}; run 'parse' first")
    slides = load_slides(deck_path)

    parsed_paper = load_parsed_paper(project_root / "data/parsed/papers" / f"{paper_id}.json")
    paper_text = "\n\n".join(parsed_paper.pages)

    max_slides = get_profile(profile_id)["max_slides"]
    client = build_client("verification")
    return evaluate_deck(
        reference, slides, profile_id, paper_text, client,
        deck_id=deck_id, max_slides=max_slides,
    )


def _cmd_generate(args: argparse.Namespace) -> int:
    from pathlib import Path

    from .config import PROJECT_ROOT, build_client, get_profile
    from .datasets.manifest import load_manifest, save_manifest
    from .generation import deckbuilder
    from .schemas import DeckRecord, DeckSourceType, ProfileProvenance

    manifest = load_manifest(args.manifest or PROJECT_ROOT / "data/manifests/papers.jsonl")
    paper = next((p for p in manifest if p.paper_id == args.paper), None)
    if paper is None:
        print(f"paper {args.paper} not found in manifest", file=sys.stderr)
        return 1
    parsed_path = PROJECT_ROOT / "data/parsed/papers" / f"{args.paper}.json"
    if not parsed_path.exists():
        print(f"parsed paper missing at {parsed_path}; run 'parse' first", file=sys.stderr)
        return 1

    profile = get_profile(args.profile)
    profile_desc = (
        f"{profile['audience_label']}; nominal {profile['nominal_duration_minutes']} min; "
        f"prior knowledge: {', '.join(profile['prior_knowledge'])}"
    )
    num_slides = profile["max_slides"]
    profile_desc += f"; objective: {'; '.join(profile.get('learning_objectives', []))}"

    deck_id = f"{args.paper}_GEN_{args.profile}"
    out_dir = PROJECT_ROOT / "data" / "pdf_decks"
    client = build_client("verification")
    info = deckbuilder.generate_deck(
        parsed_path, profile_desc, num_slides, out_dir, deck_id, client
    )

    pdf_path = info["pdf"]
    from .datasets.manifest import sha256_file
    rec = [d for d in paper.decks if d.deck_id == deck_id]
    known = {d.deck_id for d in paper.decks}
    deck_rec = DeckRecord(
        deck_id=deck_id,
        source_type=DeckSourceType.generated,
        generator="presentationbench_local_simple_generator",
        generator_revision="0.1.0",
        pdf_path=str(Path(pdf_path)),
        profile_id=args.profile,
        profile_provenance=ProfileProvenance.controlled,
        source_url=None,
        sha256=sha256_file(pdf_path),
        format="pdf",
        rendering_method="python-pptx+libreoffice",
        license_status="generated",
    )
    if deck_id in known:
        paper.decks = [deck_rec if d.deck_id == deck_id else d for d in paper.decks]
    else:
        paper.decks.append(deck_rec)
    save_manifest(manifest, args.manifest or PROJECT_ROOT / "data/manifests/papers.jsonl")

    # register this deck in the parsed cache so evaluation can load it
    from .pipeline import run_parse
    run_parse(args.manifest or PROJECT_ROOT / "data/manifests/papers.jsonl")
    print(f"generated {deck_id} -> {pdf_path}")
    return 0


def _cmd_evaluate(args: argparse.Namespace) -> int:
    from .config import PROJECT_ROOT
    from .reporting import write_report

    try:
        result = _run_eval(args.paper, args.deck, args.profile, args.reference_mode, PROJECT_ROOT)
    except FileNotFoundError as e:
        print(str(e), file=sys.stderr)
        return 1

    out = write_report(result, PROJECT_ROOT / "results")
    print(f"wrote report to {out}")
    print(f"  IWCC={result['scorecard']['iwcc']:.3f} EG={result['scorecard']['eg']:.3f} "
          f"SF={result['scorecard']['sf']:.3f}")
    return 0


def _cmd_evaluate_batch(args: argparse.Namespace) -> int:
    from .config import PROJECT_ROOT
    from .datasets.manifest import load_manifest
    from .reporting import write_report

    manifest = load_manifest(args.manifest or PROJECT_ROOT / "data/manifests/papers.jsonl")
    targets = []
    for p in manifest:
        if args.split and p.split != args.split:
            continue
        for deck in p.decks:
            if args.deck_type == "generated" and deck.source_type.value == "human_authored":
                continue
            if args.deck_type == "author" and deck.source_type.value != "human_authored":
                continue
            if args.generator_substr and args.generator_substr not in (deck.generator or ""):
                continue
            targets.append((p.paper_id, deck.deck_id))

    if args.limit:
        targets = targets[: args.limit]

    print(f"batch targets: {len(targets)} deck(s)")
    if args.dry_run:
        for paper_id, deck_id in targets:
            print(f"  {paper_id:16} {deck_id}")
        return 0

    results = []
    for paper_id, deck_id in targets:
        if args.resume and (PROJECT_ROOT / "results" / args.profile / f"{deck_id}.report.md").exists():
            print(f"  skip {deck_id} (report exists)", flush=True)
            continue
        try:
            result = _run_eval(paper_id, deck_id, args.profile, args.reference_mode, PROJECT_ROOT)
            write_report(result, PROJECT_ROOT / "results")
            sc = result["scorecard"]
            results.append({"paper_id": paper_id, "deck_id": deck_id,
                            "iwcc": sc["iwcc"], "eg": sc["eg"], "sf": sc["sf"],
                            "essential_recall": sc["essential_recall"]})
            print(f"  done {deck_id}: IWCC={sc['iwcc']:.3f} EG={sc['eg']:.3f} SF={sc['sf']:.3f}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"  ERROR {deck_id}: {e}", flush=True)
            results.append({"paper_id": paper_id, "deck_id": deck_id, "error": str(e)})

    summary = PROJECT_ROOT / "results" / "batch_summary.json"
    summary.write_text(json.dumps({"profile": args.profile, "decks": results}, indent=2))
    print(f"wrote batch summary to {summary}")
    return 0


def _cmd_analyze(args: argparse.Namespace) -> int:
    """Analyze benchmark results: per-profile AUTHOR vs DECKBENCH deltas."""
    import csv
    import json
    from pathlib import Path
    from collections import defaultdict

    results_dir = Path(args.results_dir or "results")
    report_files = sorted(results_dir.rglob("*.report.json"))
    if args.profile:
        report_files = [f for f in report_files if args.profile in str(f)]

    rows: list[dict[str, Any]] = []
    for rf in report_files:
        try:
            data = json.loads(rf.read_text())
            sc = data.get("scorecard", {})
            rows.append({
                "paper_id": data.get("paper_id", ""),
                "deck_id": data.get("deck_id", ""),
                "profile_id": data.get("profile_id", ""),
                "deck_type": "AUTHOR" if "AUTHOR" in data.get("deck_id", "") else "DECKBENCH" if "DECKBENCH" in data.get("deck_id", "") else "unknown",
                "iwcc": sc.get("iwcc", float("nan")),
                "eg": sc.get("eg", float("nan")),
                "sf": sc.get("sf", float("nan")),
                "aa": sc.get("audience_adaptation", float("nan")),
                "ca": sc.get("ca", float("nan")),
                "budget": sc.get("budget_compliance", float("nan")),
                "wce": sc.get("weighted_claim_efficiency", float("nan")),
            })
        except Exception:
            continue

    if not rows:
        print("no reports found", file=sys.stderr)
        return 1

    # Write benchmark_summary.csv
    csv_path = Path(args.output or results_dir / "benchmark_summary.csv")
    if rows:
        fieldnames = list(rows[0].keys())
        with open(csv_path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {len(rows)} rows to {csv_path}")

    # Per-profile paired deltas
    by_profile: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        by_profile[r["profile_id"]].append(r)

    analysis_lines = ["# Benchmark Analysis", ""]
    for profile_id in sorted(by_profile):
        prof_rows = by_profile[profile_id]
        # Group by paper
        by_paper: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
        for r in prof_rows:
            by_paper[r["paper_id"]][r["deck_type"]] = r
        deltas = []
        for pid, decks in by_paper.items():
            if "AUTHOR" in decks and "DECKBENCH" in decks:
                d = {}
                for k in ("iwcc", "eg", "sf", "aa", "ca"):
                    av = decks["AUTHOR"].get(k)
                    dv = decks["DECKBENCH"].get(k)
                    try:
                        if av == av and dv == dv:  # not NaN
                            d[k] = dv - av
                    except Exception:
                        pass
                deltas.append(d)

        analysis_lines.append(f"## {profile_id} (n={len(prof_rows)} decks, {len(deltas)} paired)")
        if deltas:
            for metric in ("iwcc", "eg", "sf", "aa", "ca"):
                vals = [d[metric] for d in deltas if metric in d]
                if vals:
                    mean = sum(vals) / len(vals)
                    analysis_lines.append(f"- {metric} DECKBENCH-AUTHOR mean delta: {mean:+.3f} (n={len(vals)})")
        analysis_lines.append("")

    analysis_path = Path(args.analysis_output or results_dir / "analysis.md")
    analysis_path.write_text("\n".join(analysis_lines))
    print(f"wrote analysis to {analysis_path}")
    print("\n".join(analysis_lines))
    return 0


def _not_implemented(name: str):
    def _run(args: argparse.Namespace) -> int:
        print(f"command '{name}' is not implemented yet", file=sys.stderr)
        return 2

    return _run


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="presentationbench")
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_models = sub.add_parser("models", help="model endpoint utilities")
    p_models.add_argument("action", choices=["probe"])
    p_models.add_argument("--cache-dir", default=None)
    p_models.set_defaults(func=_cmd_models_probe)

    def _cmd_datasets(args: argparse.Namespace) -> int:
        if args.action == "inspect":
            return _cmd_datasets_inspect(args)
        return _cmd_datasets_prepare(args)

    p_ds = sub.add_parser("datasets", help="dataset utilities")
    p_ds.add_argument("action", choices=["inspect", "prepare"])
    p_ds.add_argument("--source", default="deckbench")
    p_ds.add_argument("--manifest", default=None)
    p_ds.set_defaults(func=_cmd_datasets)

    p_parse = sub.add_parser("parse", help="normalize papers/decks to canonical PDF + slide content")
    p_parse.add_argument("--manifest", default=None)
    p_parse.add_argument("--transcribe", action="store_true", help="VLM-transcribe raster-only slides")
    p_parse.set_defaults(func=_cmd_parse)

    p_ref = sub.add_parser("reference", help="build/validate/freeze scientific reference models")
    p_ref.add_argument("action", choices=["build", "export-review", "validate", "freeze", "verify"])
    p_ref.add_argument("--paper", required=False, default=None)
    p_ref.add_argument("--manifest", default=None)
    p_ref.add_argument("--reviewer", default="reviewer")
    p_ref.add_argument("--all", action="store_true", dest="all", help="operate on all papers in manifest")
    p_ref.add_argument("--no-freeze", action="store_true", help="verify only, do not freeze")
    p_ref.add_argument("--no-llm", action="store_true", help="skip LLM checks")
    p_ref.set_defaults(func=_cmd_reference)

    p_eval = sub.add_parser("evaluate", help="evaluate a single deck")
    p_eval.add_argument("--paper", required=True)
    p_eval.add_argument("--deck", required=True)
    p_eval.add_argument("--profile", required=True)
    p_eval.add_argument("--reference-mode", choices=["verified", "automatic"], default="verified")
    p_eval.set_defaults(func=_cmd_evaluate)

    p_batch = sub.add_parser("evaluate-batch", help="batch-evaluate decks")
    p_batch.add_argument("--split", default=None, help="filter manifest split (development/evaluation)")
    p_batch.add_argument("--deck-type", choices=["generated", "author", "all"], default="all")
    p_batch.add_argument("--generator-substr", default=None, help="only decks whose generator contains this substring")
    p_batch.add_argument("--profile", default="UG10")
    p_batch.add_argument("--reference-mode", choices=["verified", "automatic"], default="automatic")
    p_batch.add_argument("--manifest", default=None)
    p_batch.add_argument("--limit", type=int, default=None)
    p_batch.add_argument("--resume", action="store_true", help="skip decks whose report already exists")
    p_batch.add_argument("--dry-run", action="store_true")
    p_batch.set_defaults(func=_cmd_evaluate_batch)

    # Remaining commands (spec 12) are registered as placeholders until wired up.
    p_gen = sub.add_parser("generate", help="generate a deck from a paper (local simple fallback)")
    p_gen.add_argument("--paper", required=True)
    p_gen.add_argument("--profile", required=True)
    p_gen.add_argument("--generator", choices=["simple"], default="simple")
    p_gen.add_argument("--manifest", default=None)
    p_gen.set_defaults(func=_cmd_generate)

    p_analyze = sub.add_parser("analyze", help="aggregate benchmark reports into summary CSV + analysis")
    p_analyze.add_argument("--results-dir", default="results")
    p_analyze.add_argument("--profile", default=None, help="filter to profile (optional)")
    p_analyze.add_argument("--output", default=None, help="output CSV path")
    p_analyze.add_argument("--analysis-output", default=None, help="output analysis markdown path")
    p_analyze.set_defaults(func=_cmd_analyze)

    for cmd in ("evaluate-new", "baseline"):
        p = sub.add_parser(cmd)
        p.add_argument("_args", nargs=argparse.REMAINDER)
        p.set_defaults(func=_not_implemented(cmd))

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
