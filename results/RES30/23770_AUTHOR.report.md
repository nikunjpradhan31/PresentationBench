# Evaluation Report — 23770_AUTHOR

- paper_id: 23770
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:36:58.055244Z
- model: glm-5.3-flash | reference_hash: cfb12a80076e
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.579 |
| Essential claim recall | 0.600 |
| Unweighted required coverage | 0.559 |
| EG (evidence grounding, gated) | 0.471 |
| SF (scientific faithfulness) | 0.900 |
| Critical errors | 1 |
| Depth fit | 0.933 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.983 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.158 |
| Redundancy ratio (5-gram overlap) | 0.122 |
| Information density | 0.686 |
| Words / slide | 82.368 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.667 |

- required claims: 17 | evidence claims: 7 | assertions: 20
- slides: 19 (max 25)
- target w/s: 120.0 | word_count: 1565.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=2 slides=[4] critical=False
  - missing: marginal impact of new in/out pairs on model accuracy
- C02: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: explicit under-explored framing relative to RL/generation
- C03: verdict=complete score=1.0 depth=2 slides=[7] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[8, 13, 19] critical=False
- C05: verdict=missing score=0.0 depth=2 slides=[13] critical=False
  - missing: Bradley-Terry model name, exponential probability formula, BCE loss
- C06: verdict=partial score=0.5 depth=3 slides=[13] critical=False
  - missing: T=3 heads, Ldiv notation, λdiv hyperparameter
- C07: verdict=partial score=0.5 depth=3 slides=[14] critical=False
  - missing: margin version Eq. 6, condition on explicit preference degree
- C09: verdict=complete score=1.0 depth=3 slides=[8, 9, 10, 11, 12] critical=False
- C10: verdict=partial score=0.5 depth=3 slides=[16] critical=False
  - missing: four dataset names, Matthews correlation coefficient
- C11: verdict=complete score=1.0 depth=3 slides=[17] critical=False
  - missing: six dataset names not listed on slide (non-critical)
- C12: verdict=partial score=0.5 depth=3 slides=[18] critical=False
  - missing: ECE 6.09% vs 9.19%, DynaSent-R2 with 7.5k task labels and 5k preference labels
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: L1 distance to soft labels results, lowest ECE among baselines, alignment with annotators framing
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: component-wise ablation, all accuracy numbers
- C15: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: all three preference types improving hard samples, task labels improve easy samples
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: SUN Attribute experiment, 6.66% reduction, ResNet-18 setup
- C19: verdict=complete score=1.0 depth=3 slides=[14] critical=False
- C20: verdict=complete score=1.0 depth=3 slides=[11, 12] critical=False

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C12: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[18]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Success of NLP systems has been driven by large human-annotated benchmarks such as SQuAD, GLUE, and BIG-bench.
- [supported] NLP benchmarks are usually constructed by collecting/writing input texts and then labeling or verifying them by human an
- [supported] Collecting input texts is more costly and cumbersome than labeling, since distribution shift or spurious patterns hurt g
- [supported] It is preferable to pay additional human cost to auxiliary annotation, e.g., improving label quality with more annotator
- [supported] The paper proposes using task-specific preference between input texts as auxiliary annotation to improve text classifica
- [supported] The paper proposes three types of preference labels: generative (from large language models), extractive (from data anno
- [supported] The paper proposes a novel multi-task learning framework with task and preference labels called prefer-to-classify (P2C)
- [partial] Generative preference from large language models (e.g., GPT-3) offers good quality, low cost, and easy accessibility due
  - category: omitted_qualifier
- [partial] Extractive preference is derived from data annotation records: a sample with higher voting for a specific label is assum
  - category: omitted_qualifier
- [supported] Subjective preference is obtained by directly asking crowd workers (e.g., which sentence is more positive); it is the mo
- [supported] Accuracy ordering of preference labels: subjective > extractive ≈ generative.
- [CRITICAL] Cost ordering of preference labels: extractive > generative >> subjective (e.g., $1.6 for 10 subjective labels vs $8.0 f
  - category: reversed_result
- [supported] Accessibility ordering of preference labels: generative > extractive > subjective.
- [supported] In P2C, preference prediction heads are added on the classifier and multiple preference heads are used, maximizing KL di
- [supported] P2C applies consistency regularization between task and preference learning to impose the intuition that the preferred i
- [supported] P2C selects informative pairs via disagreement-based sampling (high variance across preference predictors) and inconsist
- [supported] With generative preference, P2C consistently improves accuracy and calibration, outperforms GPT-3 baselines, and achieve
- [supported] With extractive preference, P2C outperforms strong baselines for learning with annotation records, achieving 7.59% / 4.2
- [supported] Given the same number of added annotations, preference labels are effective for hard (high disagreement) samples with st
- [supported] P2C shows consistent improvements on various NLP benchmarks with improved test accuracy and better calibration, suggesti

## Comprehension QA

- [question_only] Q01: grade=0.0 grounded=False
- [question_only] Q02: grade=0.0 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
