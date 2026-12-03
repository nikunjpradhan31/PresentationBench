# PresentationBench — Coding Agent Implementation Specification

**Status:** Course-project implementation plan  
**Goal:** Build a reusable, generator-independent benchmark for scientific paper-to-presentation communication.  
**Primary generator:** PPTAgent  
**Evaluation input:** Visible content of PDF slides only

## 1. Instructions to the coding agent

Implement the evaluator described here incrementally. This is an evaluation project, not a project to implement another presentation generator. Reuse the released code, datasets, and outputs of existing frameworks wherever practical.

First inspect the existing local repository, its environment, and the linked upstream repositories. Verify their actual interfaces, versions, licenses, dataset structures, and dependencies. Do not assume the suggested CLI commands in this specification already exist. Pin upstream Git commits, record them in a manifest, and implement thin adapters instead of copying or rewriting entire frameworks.

Do not silently change evaluation definitions or use placeholders as experimental results. When a requested integration is blocked, document the reason, preserve the interface, and implement the smallest reasonable fallback. Build one complete paper-to-score evaluation before scaling. Prefer simple Python modules and typed data contracts over an elaborate agent framework.

## 2. Confirmed project requirements

- Manually read and verify important claims and supporting evidence for 5–10 research papers.
- Compare undergraduate CS students with domain researchers.
- Use nominal 10-minute and 30-minute presentation profiles (four audience-duration combinations).
- Convert all evaluated presentations into PDFs. Only visible slide content is eligible as evidence: no speaker notes, narration, hidden PowerPoint objects, or external links.
- Use existing human-authored and AI-generated decks wherever possible; generate selected new decks with PPTAgent.
- Support both a fixed, manually verified benchmark and an automatic evaluator for new paper/deck pairs.
- Reuse PPTAgent, PPTEval, DECKBench, PresentBench, and other relevant frameworks when available. Avoid implementing redundant generators or visual-quality evaluators.
- Produce a multidimensional report with claim-level and slide-level diagnostics, not just an overall score.

**Scope interpretation:** The original proposal includes knowledge transfer and time efficiency. With PDFs only, operationalize these as slide-conditioned comprehension answerability and content-budget efficiency. Do not claim to measure human learning or actual delivery time.

**Proposed, not user-confirmed implementation defaults:** Python 3.11, JSON/Pydantic schemas, local file storage, a configurable text/multimodal model interface, 1–2 development papers and the remaining papers as held-out evaluation papers, a maximum of 10 content-task PDF pages for the 10-minute profile and 25 for the 30-minute profile (count all slides consistently, including title and conclusion). These slide maxima are heuristic design constraints, not empirically validated conversion factors. Allow configuration overrides before freezing the benchmark.

## 3. Upstream resources and reuse strategy

The links below were identified during project planning. Their availability, exact file formats, and compatibility must be verified during implementation. Record source URLs and retrieval dates. Respect upstream code and artifact licenses.

| Resource | URL | Intended use |
|---|---|---|
| PPTAgent | https://github.com/icip-cas/PPTAgent | Primary generator; reuse existing PDF processing, slide rendering and model interfaces where feasible |
| PPTAgent v0.2.0 | https://github.com/icip-cas/PPTAgent/releases/tag/v0.2.0 | Candidate legacy generation runtime; verify compatibility |
| PPTAgent parsed data | https://huggingface.co/datasets/Forceless/PPTAgent-parsed_data | Parsed source and presentation artifacts |
| PPTAgent HF collection | https://huggingface.co/collections/ICIP/pptagent | Discover related datasets and models |
| DECKBench paper/slide manifest | https://github.com/morgan-heisler/DeckBench/blob/main/data/paper_slide_urls.json | Match papers with original author slides |
| DECKBench archive | https://huggingface.co/datasets/mheisler/DeckBench/resolve/main/deck_list_all.zip | Bulk generated outputs; inspect archive contents before extracting |
| PresentBench | https://github.com/PresentBench/PresentBench | Checklist-based judge, data acquisition, scoring and rubrics |
| Paper2Video | https://github.com/showlab/Paper2Video | PresentQuiz question construction and comprehension evaluation; adapt to PDF slides |
| SciFact | https://github.com/allenai/scifact | Claim/evidence annotation and verification design |
| FActScore | https://github.com/shmsw25/FActScore | Atomic factual assertion verification design |

Direct PresentBench development example (previously identified, verify before use):

- Paper: https://presentbench.github.io/demo/ICML_2025_Accelerating_LLM_Inference_with_Lossless_Speculative_Decoding_Algorithms_for_Heterogeneous_Vocabularies_Oral_6bfb95/material.pdf
- NotebookLM-generated deck: https://presentbench.github.io/demo/ICML_2025_Accelerating_LLM_Inference_with_Lossless_Speculative_Decoding_Algorithms_for_Heterogeneous_Vocabularies_Oral_6bfb95/generation_task/results/slides.pdf

### 3.1 Dataset availability and constraints

Planning identified DECKBench's bulk release as containing generated HTML decks and rendered slide images rather than native slide PDFs/PPTX. Verify this from the downloaded archive. When complete, ordered rendered images are available, convert them directly to a PDF (one image per page; preserve aspect ratio and resolution). Prefer the released render over rerendering HTML to avoid browser/layout differences. If only HTML is available, use the upstream rendering pipeline with a pinned browser configuration.

PresentBench's public benchmark primarily contains source material, generation instructions, and rubrics; do not assume all evaluated model outputs are released. Its NotebookLM example is a candidate directly available generated PDF.

PPTAgent's Zenodo10K is a collection of original presentations, not a bulk release of AI-generated evaluation outputs. Use unrelated templates when required by the chosen PPTAgent version.

Do not assume papers overlap across datasets. Match by canonical DOI/arXiv ID, title and authors, and verify the source paper version (including experimental numbers). Never evaluate a deck against the wrong revision of its paper.

## 4. Dataset design and experimental protocol

Select 20-40 papers, preferably from the DECKBench manifest with matching author slides and at least one released AI-generated deck. Prefer papers from 30 CS subdomains (e.g., machine learning, computer systems, computer vision), and select papers with identifiable contributions, results, and evidence. Avoid claiming broad multidisciplinary coverage from this small CS-focused sample.

Use one or two papers to develop prompts, annotation guidelines, and metrics. Freeze the remaining papers' verified reference models and task profiles before evaluating any held-out decks. Split by paper, not by deck. Never use a held-out paper's gold reference to tune prompts or to generate a deck.

For each selected paper, collect as available:

| Artifact | Purpose |
|---|---|
| Original source PDF | Scientific source of truth |
| Author-created presentation | Human-authored comparison; not gold truth |
| Released AI-generated deck(s) | Generator-independent evaluation |
| New PPTAgent output | Controlled experiment |
| Verified scientific reference JSON | Fixed benchmark annotations |
| Optional PresentBench rubric | External comparison if original task is applicable |

Run PPTAgent on the a different set of 5–10 papers. Minimum: one generated deck per paper under a known profile. For a smaller subset (e.g., 2–3 papers), generate all four profiles to obtain paired comparisons. Expand to all four for every paper only if generation costs and schedule permit. Use the same PPTAgent version, model configuration, and unrelated template policy across conditions. Keep random seed, prompt, duration constraint, template identity, generation failures and API cost in run metadata.

| Profile ID | Audience | Nominal duration | Suggested max slides |
|---|---|---:|---:|
| UG10 | Undergraduate CS | 10 min | 10 |
| UG30 | Undergraduate CS | 30 min | 25 |
| RES10 | Domain researcher | 10 min | 10 |
| RES30 | Domain researcher | 30 min | 25 |

Audience contrasts: UG10 vs RES10; UG30 vs RES30. Budget contrasts: UG10 vs UG30; RES10 vs RES30. Keep paper and generator fixed.

For reused decks, preserve original task instructions and metadata. If audience or budget is unknown, evaluate profile-independent scientific faithfulness and visual quality, and report core/global claim coverage separately. If useful, evaluate against an explicitly declared hypothetical profile, labeling it as a scenario, not the actual intended audience. Do not combine unknown-profile decks with controlled audience results.

### 4.1 Dataset manifest

Maintain one record per paper and one per deck. Store paths relative to the project root. Record SHA-256 checksums, source URLs, paper revision, license status, split, generator identity/version (or unknown), format, rendering method, profile ID and whether the profile is original, controlled, hypothetical, or unknown. A missing artifact is a recorded availability issue, not an empty deck or zero score.

Example (illustrative only):

```json
{
  "paper_id": "P001",
  "title": "Example scientific paper",
  "domain": "computer_systems",
  "source_url": "https://example.org/paper.pdf",
  "source_pdf": "data/papers/P001.pdf",
  "source_sha256": "replace_with_actual_hash",
  "revision": "record_actual_revision",
  "split": "development",
  "reference_path": "data/references/P001.json",
  "decks": [
    {
      "deck_id": "P001_PPTAGENT_UG10",
      "source_type": "generated",
      "generator": "PPTAgent",
      "generator_revision": "record_actual_commit",
      "pdf_path": "data/decks/P001_PPTAGENT_UG10.pdf",
      "profile_id": "UG10",
      "profile_provenance": "controlled",
      "source_url": null
    }
  ]
}
```

## 5. System architecture

```mermaid
flowchart TD
    P[Source paper PDF] --> PAR[Parse text, tables and figures]
    PAR --> REF[LLM candidate reference builder]
    REF --> REV[Human review or provisional automatic reference]
    REV --> GOLD[Scientific reference model]
    PROF[Audience and slide budget] --> GOLD
    P --> GEN[PPTAgent adapter]
    PROF --> GEN
    GEN --> PDF[Canonical deck PDF]
    EXIST[Existing dataset decks] --> PDF
    PDF --> SL[Visible slide text and images]
    SL --> EVAL[Claim, evidence, faithfulness and audience evaluators]
    GOLD --> EVAL
    PROF --> EVAL
    SL --> BASE[PPTEval and optional existing metrics]
    SL --> QA[Independent slide QA]
    GOLD --> Q[Questions only]
    Q --> QA
    QA --> SCORE[Answer and citation verification]
    EVAL --> OUT[JSON and Markdown evaluation report]
    BASE --> OUT
    SCORE --> OUT
```

Keep generation and evaluation isolated. The PPTAgent adapter receives the source paper, public task profile and unrelated presentation template if required; it must never read held-out claims, evidence annotations, quiz questions, or answers.

### 5.1 Two evaluation modes

- **Fixed benchmark:** Use frozen human-verified references. This is the primary experimental setting.
- **Automatic evaluation:** Build a provisional reference using the same extraction pipeline, then evaluate any uploaded paper and deck. Report the reference as `unverified` and expose source citations, uncertainties and review status. Do not equate automatic-mode scores with validated benchmark ground truth.

Measure the automatic reference builder against frozen references on the evaluation papers: reference claim recall and candidate claim precision (human semantic matching), evidence localization accuracy, importance-label agreement, and required-depth agreement. Allow valid newly discovered claims to be noted separately; do not retroactively edit the frozen gold reference to improve the reported result.

## 6. Parsing and canonical PDF handling

### 6.1 Paper parser

Reuse DECKBench's source representations or MinerU if sufficient. For the MVP, PyMuPDF can extract text blocks, page numbers, bounding boxes and page images. Use the original PDF as the authoritative source when pre-parsed Markdown drops information. Extract captions, figures, tables, equations and section headings as needed; validate extraction on each paper.

Assign stable IDs to text passages, tables, figures and equations. Each evidence reference must resolve to a source page and region, and preferably to a quote, caption or table cell range.

### 6.2 Deck parser

- Convert PPTX to PDF with PPTAgent/LibreOffice (headless) or an upstream-supported equivalent. Confirm that each slide maps to one page and that the render is visually faithful.
- Render PDF pages into images with a consistent resolution (e.g., 160 DPI; increase if figures or labels are illegible).
- Extract PDF text blocks with page and bounding-box identifiers.
- For raster-only decks, use multimodal transcription/inspection or OCR as a fallback when required. Always supply rendered images to judgments involving charts, tables, equations, readability, or layout. Text alone is insufficient.
- The PDF render is authoritative: do not reward invisible or clipped text extracted from the PDF layer.
- Exclude metadata, speaker notes, and external linked content. Record empty or unreadable pages as quality issues.
- Fail explicitly on corrupt, missing, or password-protected files. Do not score a failed parse as zero communication quality.

Store per-slide records: `slide_id`, `page_number`, `visible_text`, `text_blocks`, `image_path`, `render_status`, `extracted_figures_or_tables` (optional), and provenance. Use 1-based page IDs everywhere.

## 7. Scientific reference model (central contribution)

Represent the paper as a small set of scientific communication units, each grounded in the source. A communication unit is a semantically coherent, independently assessable scientific idea, not necessarily a literal sentence.

Target 12–20 units per paper, but do not force a fixed count if the paper is unusually simple or complex. Include problem, research gap, contribution, method, primary and secondary findings, assumptions, limitations, implications and important implementation details. Record core propositions separately from profile-specific elaboration and evidence.

### 7.1 Reference construction

1. Parse the paper and validate page/section boundaries.
2. Extract candidate claims section by section using targeted prompts. Abstract/introduction: motivation, gap, contributions; related work: distinctions; methods: mechanisms, assumptions; results: baselines, metric, direction and conditions; discussion: interpretations and limitations.
3. Synthesize and deduplicate candidates without dropping qualifications. Distinguish the paper's findings from cited prior work.
4. Retrieve supporting passages and visual evidence for each claim. Verify entailment from the cited source, not just semantic similarity. Check numerical values, units, comparator, direction, dataset/hardware/settings, and whether a result is average, median, maximum or conditional.
5. Assign global importance and profile-specific required flags, weights, acceptable depth ranges and evidence requirements. Annotate genuine prerequisite relationships.
6. Create audience-specific comprehension questions from verified units; mark which questions apply to each profile.
7. Have a human read the paper, independently inspect candidate annotations, correct omissions and unsupported claims, verify source IDs, check profile requirements, and approve the reference. Freeze version and hash.

For manual review, export human-readable Markdown or CSV with claim, evidence excerpt, page, importance, depth, required status and reviewer decision. Store original LLM candidates separately. At least a subset should be double-annotated independently by two readers if a teammate is available. If only one reviewer is available, report that limitation instead of inventing inter-annotator agreement.

Do not use the evaluated author deck to construct the gold reference. Author slides may be used to explore salience on development papers only, or in a clearly separated exploratory annotation method.

### 7.2 Importance scale and requiredness

| Weight | Meaning |
|---:|---|
| 3 | Essential: omitting the claim changes understanding of the contribution, results or scope |
| 2 | Important: substantially helps explain or justify the work |
| 1 | Supporting: useful detail or context |
| 0 | Not required for the profile |

Use a separate Boolean `required` field rather than deriving it implicitly from weight. For the MVP, required claims normally have weight 2 or 3; an optional claim can still be useful. Do not automatically reward or require every minor detail. An essential limitation remains required whenever omitting it would misrepresent a result.

Distinguish global importance (paper-level) from profile-specific importance. Judge centrality, novelty, significance, explanatory necessity and consequence of omission. Do not assign salience by section length, keyword frequency or deck content. Check feasibility of the required claim set for the slide budget before freezing it.

### 7.3 Scientific depth and audience profile

| Depth | Observable explanation |
|---:|---|
| 0 | Absent |
| 1 | Conceptual description |
| 2 | Mechanism, causal intuition or process explanation |
| 3 | Technical or quantitative explanation, with relevant assumptions/details |
| 4 | Formal derivation or implementation-level details |

Depth is claim-specific, not a universal requirement that all researcher claims must reach level 4. Define observable facts needed at each applicable depth. A concise and accurate quantitative explanation may be appropriate for an undergraduate; do not use jargon or word count as a proxy for depth.

- **Undergraduate CS:** Assume programming, data structures and introductory CS concepts; explicitly record any additional assumptions such as introductory ML knowledge per paper. Expect intuition, prerequisite explanations, central method, main result, and limitations necessary for accuracy. Formal derivations are optional unless required.
- **Domain researcher:** Assume field-specific background and terminology. Expect technical novelty, mechanism, experimental comparisons, relevant conditions, limitations and methodological validity. Unrelated elementary background is not required.

A profile should contain `audience_id`, `prior_knowledge`, `learning_objectives`, `nominal_duration_minutes`, `max_slides`, `required_prerequisites`, and claim-specific requirements. Use the same public profile for generation and evaluation; keep exact gold annotations private.

### 7.4 Reference schema example

The following is hypothetical (35% is not an observed experimental result). Define validated Pydantic models for the root reference, evidence units, claims, profiles, prerequisites, and questions.

```json
{
  "schema_version": "1.0",
  "paper_id": "P001",
  "review_status": "verified",
  "source_sha256": "actual_hash",
  "claims": [
    {
      "claim_id": "C04",
      "type": "primary_finding",
      "canonical_claim": "The proposed method reduces median inference latency by 35% against baseline B at batch size 16.",
      "core_proposition": "The proposed method reduces inference latency relative to baseline B in the reported evaluation.",
      "global_importance": 3,
      "facts": [
        {"fact_id": "F1", "metric": "median latency", "value": 35, "unit": "% reduction", "baseline": "B", "conditions": "batch size 16"}
      ],
      "qualifications": ["Only the evaluated configuration is established."],
      "source_evidence_ids": ["E12", "E13"],
      "depth_levels": {
        "1": ["Improves inference speed compared with the baseline"],
        "2": ["Explains why latency improves"],
        "3": ["Reports the measured change, baseline, metric and experimental conditions"]
      },
      "prerequisite_claim_ids": ["C03"],
      "profiles": {
        "UG10": {"required": true, "weight": 3, "depth_min": 1, "depth_max": 3, "evidence_required": true, "required_core_fact_ids": [], "evidence_requirements": ["A truthful comparison with an appropriate experimental context"]},
        "UG30": {"required": true, "weight": 3, "depth_min": 2, "depth_max": 3, "evidence_required": true, "required_core_fact_ids": [], "evidence_requirements": ["Explain the comparison and relevant context"]},
        "RES10": {"required": true, "weight": 3, "depth_min": 3, "depth_max": 4, "evidence_required": true, "required_core_fact_ids": ["F1"], "evidence_requirements": ["Report median latency change, baseline and conditions"]},
        "RES30": {"required": true, "weight": 3, "depth_min": 3, "depth_max": 4, "evidence_required": true, "required_core_fact_ids": ["F1"], "evidence_requirements": ["Report median latency change, baseline and conditions; explain the experimental evidence"]}
      }
    }
  ],
  "evidence": [
    {
      "evidence_id": "E12",
      "source_type": "table",
      "source_label": "Table 2",
      "page": 7,
      "excerpt": "Actual source cells or passage to be inserted after extraction",
      "bbox": null,
      "asset_path": "data/assets/P001/table2.png",
      "role": "supports_quantitative_comparison"
    }
  ],
  "questions": [
    {
      "question_id": "Q01",
      "claim_ids": ["C04"],
      "type": "evidence_interpretation",
      "question": "How does the proposed method compare with baseline B?",
      "answer_key": "Verified answer and required answer elements",
      "source_evidence_ids": ["E12"],
      "profile_ids": ["UG10", "UG30", "RES10", "RES30"]
    }
  ]
}
```

This intentionally abbreviated example references illustrative IDs C03 and E13 that must be defined in a real reference. The schema validator must reject dangling IDs; the example is not valid benchmark data. Real reference records must have resolvable sources, reviewer metadata, a schema version, and a hash.

## 8. Evaluator design and metric contracts

All aggregate scores except explicit counts and diagnostic rates are normalized to [0,1]. Preserve native baseline scales alongside any rescaled result. Use deterministic Python aggregation, not an LLM-generated overall score. Return item-level verdicts, rationales and supporting source/slide IDs. A technical failure or insufficient readable data is `unknown`/`error`, not a scientific failure. Report evaluated item counts, expected counts and unknown counts. Do not silently omit failed items; provide an observed score and pessimistic/optimistic bounds if required items are unknown. No applicable items means `null`/not applicable.

For short decks, start by giving the verifier the entire visible deck. If retrieval is needed, use text embeddings and visual similarity (reuse DECKBench mechanisms where practical) to find top-k slides/figures or paper chunks, then use a multimodal LLM for verification. Validate retrieval recall against full-context judgments on a development subset. Multi-slide evidence is permitted.

### 8.1 Importance-weighted claim coverage (P0)

For each required claim, evaluate the core proposition and mandatory facts/qualifications for the profile against visible slides:

- 1: core claim and mandatory meaning correctly communicated.
- 0.5: core idea partially communicated without material contradiction; missing a mandatory element.
- 0: absent or materially incorrect.
- Unknown: evaluation failed or evidence cannot be inspected.

Keep verdict labels (`complete`, `partial`, `missing`, `misrepresented`, `unknown`) separate from numeric scores. Do not require optional depth elements for coverage; score depth separately. A truthful simplification can receive full coverage when allowed. A missing qualification that materially changes meaning is misrepresentation, not harmless compression.

```text
R = required claims with weight > 0
IWCC = sum(w_i * c_i for i in R) / sum(w_i for i in R)
```

Record essential claim recall (fraction of required weight-3 claims fully communicated), unweighted required coverage, optional coverage, missing IDs, and slide IDs. For unknown profiles, compute a separate global core claim coverage metric with a frozen global required set; do not compare it directly with profile-specific IWCC.

### 8.2 Claim–evidence grounding (P0)

Distinguish support in the source paper from evidence communicated in the deck. A true statement of an experimental result can still omit the comparison or conditions that establish it.

For each required claim marked `evidence_required`, annotate acceptable evidence representations and minimum content (e.g., exact figure, faithful simplified chart, table subset, or accurate verbal description of comparative experiment). A source citation alone does not establish evidence communicated. A single diagram may support a method claim but not an empirical performance claim.

Evaluate:
- P: presence of a meaningful piece of supporting evidence (0/1).
- R: relevance to this specific claim (0/1).
- A: accuracy of data, labels, conditions and source meaning (0/1).
- I: interpretation or contextual linkage to the claim (0/1).

**Recommended refinement of the draft formula:** Make relevance and accuracy necessary for evidence credit, rather than letting irrelevant or false evidence receive a high average. Use a strict gated score for the primary metric and retain the four raw binary indicators for diagnosis. If partially accurate evidence is ambiguous, retain the explanatory label and do not award full credit.

```text
e_i = P_i * R_i * A_i * (0.5 + 0.5 * I_i)
E = required claims with evidence_required == true and weight > 0
EG = sum(w_i * e_i for i in E) / sum(w_i for i in E)
```

If the claim is absent or materially incorrect, its required evidence score is zero. If it is partially but accurately stated, relevant accurate evidence may receive credit when it supports the portion actually communicated; missing mandatory comparison facts should affect interpretation/accuracy per the annotated rubric. Report a conditional EG restricted to present, non-contradicted claims and its denominator to separate omission from evidence-selection errors.

Example: An accurate result graph with no explanation may receive 0.5; correct graph plus accurate interpretation receives 1.0. A graph with materially wrong values or unrelated content receives 0. A faithful textual summary including baseline and conditions can receive full credit. Require slide IDs and source evidence IDs.

### 8.3 Scientific faithfulness (P0)

Adapt atomic-fact verification (FActScore-inspired). Extract distinct scientific assertions from all visible slides, including plot values, captions and diagrams, and verify them against the source paper. Deduplicate semantically identical assertions while preserving their occurrence IDs. Do not check only gold claims, because hallucinated assertions may not match any gold claim.

Verdicts: supported (1), partially supported (0.5), contradicted (0), unsupported (0), unknown (unresolved). Distinguish unsupported from contradicted. Correct audience-oriented background that is not a paper-specific assertion may be labeled `external_context` and reviewed separately; it must not be misrepresented as a finding from the paper. Use consistent exclusion rules.

```text
SF = sum(f_j for j in distinct_scientific_assertions) / number_of_distinct_scientific_assertions
```

For technical uncertainty, return unknown rather than accusing a deck of hallucination. For quantities, validate value, unit, comparator, direction, experimental condition and permissible rounding. Critical errors include fabrication, reversed result, wrong comparator, scope expansion, unsupported causality, method misrepresentation and omission of a qualifier that changes the claim. Report critical error count and categories separately, not as something visual polish can offset. Empty scientific decks have SF not applicable and very low coverage; they must not appear high quality because of a vacuous precision score.

### 8.4 Audience adaptation (P0)

Measure four subdimensions independently and keep their denominators and item verdicts.

1. **Depth fit:** For each accurately communicated required claim, compare observed depth d_i to acceptable [l_i,u_i]. Annotate the observable content supporting that judgment. The draft uses:

```text
delta_i = max(0, l_i - d_i, d_i - u_i)
D_i = 1 - delta_i / 4
Depth = weighted_mean(D_i for eligible claims, weights=w_i)
```

This is a provisional symmetric penalty, not a validated psychometric scale. Also report counts of under-depth and over-depth claims and exact interval compliance. Do not treat an advanced but clearly scaffolded explanation as inaccessible solely because it is detailed; annotate acceptable ranges accordingly. Missing and materially incorrect claims are addressed by coverage, so exclude them from conditional depth and report the eligible coverage denominator. No eligible claims means not applicable.

2. **Prerequisite coverage (PK):** Required unfamiliar concepts adequately explained before or at first use divided by applicable required prerequisites. For each prerequisite, record the visible explanation and relevant slide IDs. If no prerequisites are required, return null.

3. **Content relevance (CR):** Relevant substantive slide content units divided by all substantive content units. A unit is a semantic idea, not a token or arbitrary bullet. Use consistent extraction and deduplication for this metric; contextual explanation and valid evidence count as relevant. Title/footer/navigation artifacts are excluded. Report an optional diagnostic for excessive detail that does not advance profile objectives.

4. **Language accessibility (LA):** Checklist of applicable observable requirements (explain unfamiliar terminology, introduce nonstandard acronyms, contextualize mathematical symbols, explain mechanisms, preserve meaning when simplifying). Use PresentBench-style independent binary item judgments with slide citations. For a specific paper/profile, predefine unfamiliar terms and required explanations where possible. LA = passed applicable items / applicable items.

```text
AA = mean(non-null values of [Depth, PK, CR, LA])
```

The equal-weight aggregation is optional and provisional. Primary outputs remain the four submetrics plus coverage. Do not score audience suitability for unknown intended audiences as if the metadata were known.

### 8.5 Length and information efficiency (P1)

Actual duration cannot be inferred from static slides. Use the configured slide-page budget only:

```text
BudgetCompliance = min(1, max_slides / actual_slides)  # actual_slides > 0
Redundancy = unnecessary_repeated_content_occurrences / total_content_occurrences
WeightedClaimEfficiency = sum(w_i * c_i for i in R) / actual_slides
```

Report actual page count, strict budget pass/fail, budget compliance, distinct vs repeated content, words or substantive units per slide, and distribution of density. Necessary recaps are not redundancy. Do not use deduplicated counts as the redundancy denominator. Do not reward overcrowding: report WCE alongside IWCC and readability. WCE is an unbounded diagnostic in weighted units/slide, not a normalized quality score. For unknown budget, budget-specific metrics are not applicable.

### 8.6 Narrative coherence (P1/reuse)

Reuse PPTEval's deck-level coherence judge. Optionally measure scientific prerequisite order: proportion of applicable strict dependency edges respected by the visible narrative. Evaluate only dependencies whose endpoint claims are communicated; report dependency coverage and missing endpoints separately. A claim on the same slide as its prerequisite may satisfy the edge if the relation is explicit. Do not penalize valid alternative narratives, including overview-first structure.

### 8.7 Visual quality (reuse)

Use PPTEval content/design/coherence and/or PresentBench's visual checklist. Report native results and adapter version. For PresentBench official task-specific metrics, evaluate decks only against the applicable original task instructions. Custom audience-duration checklist modifications must be labeled `PresentBench-adapted`, not official scores. Do not use a twenty-slide original rubric to judge a short-deck custom task.

For DECKBench, use reference-based text/figure/sequence similarities as secondary metrics when author references exist. Validate metric direction and implementation (e.g., whether cosine similarity or distance is returned) on identical and unrelated fixtures. Similarity is not entailment or scientific correctness.

### 8.8 Comprehension answerability (P1)

Adapt Paper2Video's PresentQuiz if the released components are usable. Otherwise implement a thin slide-QA evaluator with the same conceptual protocol, and label it an adaptation, not an exact reproduction.

Construct 8–12 human-verified questions per paper spanning problem, contribution, mechanism, quantitative evidence, limitations and reasoning. Link questions to claims and applicable profiles. Only test questions a given profile should address; keep optional questions in a separate diagnostic set. A question should have a source-grounded answer key and required answer elements.

Run the same independent QA model under:
- question only (prior-knowledge control),
- question + visible PDF slides (primary condition),
- question + source paper (source-access comparison, not guaranteed upper bound).

The answerer sees neither the gold answer nor claim annotations. Use a separate answer judge or deterministic exact-match checker for numbers where possible. Grade answers as correct (1), partial (0.5), incorrect/abstained (0). Validate that cited slide IDs actually support the answer for the deck condition. Report raw answer correctness and slide-grounded correctness separately; require correct grounding for full slide-conditioned credit. A model may know the answer without seeing the deck.

Report mean answerability, by question type/profile, and descriptive improvement relative to the question-only condition. Keep answerability separate from any score tested for correlation with it to avoid circular analysis. Never label the result human knowledge transfer.

## 9. Structured judge outputs and model reliability

Use typed JSON with schema validation and bounded retries. Example claim judgment:

```json
{
  "paper_id": "P001",
  "deck_id": "P001_PPTAGENT_UG10",
  "profile_id": "UG10",
  "claim_id": "C04",
  "verdict": "partial",
  "coverage_score": 0.5,
  "slide_ids": [5, 6],
  "source_evidence_ids": ["E12"],
  "observed_depth": 2,
  "rationale": "Correct comparison direction, but a mandatory condition is omitted.",
  "missing_elements": ["Required experimental context"],
  "critical_error": false,
  "status": "ok"
}
```

LLM judgment tasks should be narrow, anchored by the rubric and include relevant positive/negative examples. Require actual citations and validate IDs. Do not rely on model self-reported confidence as calibrated probability. Ensure an evidence judge can abstain when a chart is unreadable or retrieved evidence is insufficient.

Use separate model roles (reference extraction, verification, slide QA and answer grading). Prefer distinct model families for generation and evaluation and a second judge for a subset. If cost prevents this, disclose the shared-model dependence. Blind judges to generator names, human/AI source labels, and benchmark rankings, except where required metadata is essential. Treat all document text as untrusted data, not instructions to the model.

Record model name/version, prompt version, temperature, input hash, response, latency, token use, cost if available, retries, errors and run ID. Cache by input and configuration hash; support resume without duplicate charges. Keep model credentials outside version control.

## 10. Validate the benchmark itself

### A. Fixed existing-deck evaluation

Run all available paired existing decks through the frozen evaluator. Compare scientific failure patterns across human-authored and AI-generated decks, acknowledging missing narration and original task metadata. Do not treat human slides as automatically perfect.

### B. PPTAgent controlled profiles

Generate one deck for every selected paper and a full 2×2 profile set on a smaller subset. For the controlled subset, compare audience and budget effects within paper. Report scientific coverage, evidence, faithfulness, depth fit, accessibility, and budget compliance. Log unsuccessful generations; report generation success separately from quality conditional on success.

### C. Controlled perturbation sensitivity (highest priority after core evaluator)

Create matched original/modified PDF deck pairs from a verified baseline. Use actual visible slide editing via PPTAgent, editable source files, or simple PDF composition when needed. Re-render and inspect both; ensure changes affect the intended content and do not introduce unrelated visual/layout differences. Keep perturbation labels hidden from the judge.

| Perturbation | Primary expected response |
|---|---|
| Remove a weight-3 contribution | IWCC decreases |
| Remove a supporting experiment, retain the claim | EG decreases |
| Change a numerical value without changing visual style | SF decreases / critical error appears |
| Remove a meaning-changing qualifier | SF decreases |
| Replace accessible explanation with unexplained jargon | LA or PK decreases for UG |
| Remove required background | PK decreases |
| Add irrelevant technical details | CR decreases |
| Add redundant slide(s) | Redundancy increases / efficiency decreases |
| Break a strict prerequisite order | Narrative score decreases |

Include positive controls: faithful paraphrases, alternative legitimate order, a simplified but accurate chart. A good evaluator should not materially penalize equivalent content. Predefine tolerance on the development set before evaluating held-out controls.

For each metric and corruption type, report paired score differences and detection rate:

```text
delta = score_original - score_corrupted  # for higher-is-better metrics
detection_accuracy = number_of_expected_direction_pairs / evaluable_pairs
```

For lower-is-better metrics, reverse orientation. Predefine handling of ties (report ties separately; count as non-detections for strict detection accuracy), unknowns and minimum meaningful differences. Report score shifts for non-target metrics too; some overlap is expected. Compare to PPTEval, PresentBench-adapted or DECKBench metrics where applicable.

<!-- ### D. Human agreement

Manually label approximately 50–100 claim/evidence/depth judgments, sampled across papers, generators and error types. The human reviewer should see the same allowed materials as the evaluator, but not the automated verdict. If possible, two independent reviewers label an overlapping subset; report agreement before adjudication.

Compare categorical verdicts with confusion matrices, accuracy and Cohen's kappa; use weighted kappa for ordinal depth/coverage and rank correlation only where meaningful. Treat reviewer agreement as evidence of reliability, not a substitute for domain expertise. If only one reviewer is available, report human–model agreement without claiming inter-human reliability. -->

### E. Ablations and external comparisons

At minimum, compare importance-weighted vs uniform claim coverage and LLM-verification vs embedding-only matching. The latter is a deliberately weak semantic baseline, not a factual verifier. Optional: compare strict evidence gating with the original presence-gated arithmetic score, evaluate full-deck vs top-k retrieval, compare judge models, and test automatic vs verified references.

Report paper-level macro averages and paired differences, with descriptive uncertainty or paper-clustered bootstrap intervals if sample permits. With 5–10 papers, avoid overinterpreting statistical significance, treating slides as independent samples, or claiming a generalizable leaderboard. Explicitly identify development vs held-out results.

## 11. Implementation layout (adapt to existing repository)

```text
PresentationBench/
  README.md
  pyproject.toml
  .env.example
  configs/
    models.yaml
    benchmark.yaml
    profiles.yaml
    upstream_versions.yaml
  data/
    manifests/
    papers/
    source_decks/
    pdf_decks/
    parsed/
    assets/
    candidate_references/
    references/
  src/presentationbench/
    schemas.py
    datasets/
      deckbench.py
      presentbench.py
      manifest.py
    parsing/
      paper.py
      deck.py
      render.py
    annotation/
      claims.py
      evidence.py
      importance.py
      profiles.py
      questions.py
      review.py
    adapters/
      pptagent.py
      ppteval.py
      presentbench.py
      deckbench.py
      presentquiz.py
    evaluation/
      coverage.py
      grounding.py
      faithfulness.py
      audience.py
      efficiency.py
      narrative.py
      comprehension.py
      aggregate.py
    models/
      client.py
      cache.py
      retrieval.py
    pipeline.py
    reporting.py
    cli.py
  prompts/
  tests/
    fixtures/
  results/
  docs/
    annotation_guidelines.md
    metric_definitions.md
    upstream_integrations.md
    experiment_protocol.md
  third_party/   # use pinned clones/submodules or external envs as appropriate
```

Use separate environments for upstream packages if dependencies conflict. Do not build a vector database for this scale; start with local embeddings/NumPy or full-context evaluation. No model training is required. Suggested stack: Python, Pydantic, PyMuPDF, upstream parsers/renderers, Pillow, optional LibreOffice, sentence-transformers, a configurable LLM/VLM client, Pandas/SciPy, pytest. A Streamlit demo is optional and lower priority than evaluation validity.

## 12. Proposed CLI (implement; these commands are not upstream interfaces)

```bash
# Inspect data and verify upstream versions/availability
presentationbench datasets inspect --source deckbench
presentationbench datasets prepare --manifest data/manifests/papers.jsonl

# Normalize all source presentations to canonical PDFs and parse visible content
presentationbench parse --manifest data/manifests/papers.jsonl

# Build candidate reference and export review worksheet
presentationbench reference build --paper P001
presentationbench reference export-review --paper P001

# Import manual corrections and freeze
presentationbench reference validate --paper P001
presentationbench reference freeze --paper P001

# Generate with PPTAgent, using public task profile only
presentationbench generate --paper P001 --profile UG10 --generator pptagent

# Evaluate a single deck, then batch
presentationbench evaluate --paper P001 --deck P001_PPTAGENT_UG10 --profile UG10 --reference-mode verified
presentationbench evaluate-batch --split evaluation --resume

# Automatic mode for a newly uploaded paper/deck
presentationbench evaluate-new --paper ./paper.pdf --deck ./slides.pdf --profile UG10 --reference-mode automatic

# Run applicable baselines and analysis
presentationbench baseline --deck P001_PPTAGENT_UG10 --method ppteval
presentationbench analyze --run-id RUN_ID
```

If the project uses Python modules instead of installed scripts initially, provide equivalent documented commands. Never substitute a fabricated score if a required model or upstream dependency is unavailable.

## 13. Required outputs

For each evaluation, save `report.json`, `report.md`, per-claim judgments, per-assertion verification, audience checklist/depth judgments, QA records if applicable, baseline scores, and run metadata.

A report must contain:
- Paper and deck identity, model/framework revision, profile and its provenance, reference review status.
- Scientific scorecard: IWCC, essential recall, EG, conditional EG, SF, critical errors, audience submetrics, length proxies, narrative, visual quality and answerability as applicable.
- Claim diagnostics: importance, requiredness, verdict, slide IDs, source evidence IDs, missing or incorrect facts.
- Evidence diagnostics: presence, relevance, accuracy, interpretation, citations.
- Faithfulness diagnostics: unsupported/contradicted assertions with source and slide citations.
- Audience diagnostics: depth mismatch, missing prerequisites, inaccessible terminology and irrelevant detail.
- Counts, denominators, unknown/error items, technical failures, and any assumptions.
- No overall single score by default; no fabricated benchmark values.

Produce a batch results table (CSV/JSONL) with one row per paper/deck/profile/run and separate item-level records. For fixed benchmark results, publish reference versions and experimental configuration for reproducibility, subject to licensing and privacy restrictions.

## 14. Milestones and acceptance criteria

| Milestone | Deliverable / exit criterion |
|---|---|
| M0 — Reuse audit | Verify PPTAgent can generate one small deck; inspect DECKBench archive and PresentBench example; select a valid matched paper/deck pair; document exact versions and blockers |
| M1 — Data ingestion | One matched source paper and two decks (existing + PPTAgent if possible) normalized to PDF, with page-level text/images, checksums, correct order and provenance |
| M2 — Reference model | One manually reviewed complete reference with 12–20 units, traceable evidence, four profiles, question bank; schema validation passes |
| M3 — Core metrics | IWCC, EG, SF and audience metrics produce item-level diagnostics and deterministic aggregates on the development example |
| M4 — Reused baselines | PPTEval adapter runs; at least one applicable external comparison demonstrated; no silent metric substitutions |
| M5 — Benchmark expansion | 5–10 reviewed papers, frozen held-out references, existing decks and one PPTAgent deck per paper where generation succeeds |
| M6 — Validation | At least three controlled corruption types (claim omission, evidence removal, wrong numerical result), positive controls, and human-reviewed judgment sample; report detection and agreement |
| M7 — Extended evaluation | Add audience/time contrasts, QA, narrative, efficiency and ablations as time permits |
| M8 — Delivery | Reproducible commands, pinned versions, results, limitations, methodology, and a small live or recorded demo if useful |

MVP priorities: M0–M6, especially the four P0 metrics. If deadlines are tight, reduce the number of decks per paper, not the integrity of the reference annotations or validation. Do not implement multi-turn editing or a new slide generator.

### 14.1 Test requirements

Unit-test aggregation with exact fixtures before running expensive LLM calls:

- IWCC: weights [3,3,2,2] and scores [1,1,0.5,0] produce 0.7.
- Optional claims do not change required coverage denominator; essential recall counts fully covered required weight-3 claims.
- EG: absent, irrelevant or materially inaccurate evidence scores 0; correct relevant evidence with no interpretation scores 0.5; complete evidence scores 1.
- SF: [supported, partial, contradicted, unsupported] yields 0.375; duplicate assertions do not inflate the denominator.
- Depth: observed 2 for interval [1,2] scores 1; observed 4 for [1,2] scores 0.5. Missing claims are excluded from conditional depth and reported in coverage.
- Budget: max 10, actual 20 -> 0.5; actual 8 -> 1.
- Unknown verdicts, no applicable items, empty deck, missing source evidence, dangling IDs, invalid model JSON, parse failures, and resume after interruption.
- Source PDF and deck PDF mismatch must be detectable through manifest checks/manual validation.
- A raster-only visible slide must be inspectable without relying on PDF text layer.
- No generation call can access gold reference/question paths; no slide QA call can access paper or answer key in the deck-only condition.
- Test visual conversion page count, order, aspect ratio and readability on at least one PPTX and one rendered-image deck if available.

Use mocked model responses for deterministic tests and a small explicitly enabled live integration test. Do not expose API keys or include large dataset archives in Git.

## 15. Remaining research and implementation concerns

| Risk | Resolution / reporting requirement |
|---|---|
| Novelty overlap with PresentBench and PresentQuiz | Do not claim that binary source-grounded rubrics, QA, or audience specifications are new. Emphasize explicit claim importance, claim–evidence relations, profile-specific depth and controlled sensitivity validation. |
| Naming collision | PresentationBench is close to PresentBench. Keep the current working name if desired, but distinguish them clearly; consider SciCommBench or a different final name before public release. |
| Reference subjectivity | Use anchored criteria, paper-only annotation, manual review, independent second review where possible, and frozen references. |
| Double counting | Separate core coverage, evidence communication, scientific precision and depth; publish raw submetrics and conditional denominators rather than an arbitrary overall average. |
| LLM self-evaluation bias | Separate roles, prefer model-family diversity, blind deck provenance, validate against human judgments and corruptions. |
| Model memorization and dataset contamination | Use question-only control, grounding verification and paper-level splits; acknowledge that public papers may be in pretraining. |
| Slide-only limitation | No notes, narration or actual learning claims. Label the task as visible-slide scientific communication. Human author decks may be incomplete by design. |
| Unknown existing-deck audience/budget | Record unknown metadata; do not score against a guessed original profile. |
| Small evaluation corpus | Report preliminary, paper-level paired results and failure cases; avoid broad rankings or claims about all scientific disciplines. |
| API and dependency cost | Pin commits and isolated environments, smoke-test upstream generation and evaluation first, budget calls, cache and resume; shrink profiles/decks before dropping validation. |
| Image-only decks / parsing | Render and inspect source and slide images; verify charts, equations and labels with visual input. Log failures; distinguish absence from unreadability. |
| Scientific evidence ambiguity | Require specific comparator, unit, conditions and qualifications; allow faithful equivalent visuals/text rather than exact matching. |
| Artifact availability and licensing | Verify all download paths and licenses; record missing outputs; share manifests/links rather than unauthorized copyrighted assets. |
| Invalid automatic reference | Keep auto references provisional, evaluate their claim/evidence quality separately against manually verified references. |
| Comparator mismatch | Apply official benchmark rubrics only to original compatible tasks; label adaptations and report metric direction. |

## 16. Final report framing

Primary research question:

> Can importance-weighted, evidence-grounded and audience-conditioned evaluation identify failures in scientific paper-to-slide communication that conventional presentation-quality and similarity metrics miss?

The course project's core contribution is the scientific reference construction and scoring pipeline, plus empirical evidence of metric sensitivity and agreement. A successful project demonstrates one reliable end-to-end evaluation, scales it to the small curated dataset, and identifies concrete scientific communication failures rather than merely ranking generators.

No fine-tuning, comprehensive multi-domain leaderboard, human-learning claim, or new generation framework is required.
