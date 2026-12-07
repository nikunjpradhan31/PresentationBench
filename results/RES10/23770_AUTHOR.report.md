# Evaluation Report — 23770_AUTHOR

- paper_id: 23770
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:25:53.692743Z
- model: glm-5.3-flash | reference_hash: cfb12a80076e
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.697 |
| Essential claim recall | 0.800 |
| Unweighted required coverage | 0.676 |
| EG (evidence grounding, gated) | 0.471 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.945 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.986 |
| Budget compliance | 0.526 |
| Weighted claim efficiency (w/slide) | 1.395 |
| Redundancy ratio (5-gram overlap) | 0.122 |
| Information density | 0.549 |
| Words / slide | 82.368 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.667 |

- required claims: 17 | evidence claims: 7 | assertions: 17
- slides: 19 (max 10)
- target w/s: 150.0 | word_count: 1565.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: marginal impact on accuracy of collecting more input-output pairs
- C02: verdict=complete score=1.0 depth=2 slides=[7] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[7, 8] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[8, 13] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Bradley-Terry formula, BCE loss, exponential assumption
- C06: verdict=partial score=0.5 depth=2 slides=[13] critical=False
  - missing: T=3 heads, Ldiv/λdiv hyperparameter naming
- C07: verdict=partial score=0.5 depth=2 slides=[14] critical=False
  - missing: margin version when preference degree available
- C09: verdict=complete score=1.0 depth=3 slides=[8, 9, 10, 11, 12] critical=False
- C10: verdict=complete score=1.0 depth=3 slides=[16] critical=False
- C11: verdict=complete score=1.0 depth=3 slides=[17] critical=False
- C12: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: ECE=6.09% vs 9.19% figures
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: L1 distance to soft labels, ECE comparison among baselines
- C14: verdict=partial score=0.5 depth=2 slides=[15] critical=False
  - missing: ablation accuracy figures
- C15: verdict=complete score=1.0 depth=2 slides=[18] critical=False
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: SUN Attribute experiments, 6.66% figure, ResNet-18
- C19: verdict=complete score=1.0 depth=2 slides=[14] critical=False
- C20: verdict=complete score=1.0 depth=3 slides=[12] critical=False

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C12: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[18]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] The paper proposes using task-specific preference between pairs of input texts as auxiliary annotation to improve text c
- [supported] Auxiliary preference learning provides additional informative training signal by relatively ordering a pair of two texts
- [supported] The paper proposes prefer-to-classify (P2C), a multi-task learning framework with task and preference labels.
- [supported] P2C uses three different types of preference labels: generative (from large language models), extractive (from data anno
- [supported] P2C includes a component for selecting informative pairs of input texts.
- [supported] Generative preference labels are obtained from large language models such as GPT-3, with good quality from zero/few-shot
- [supported] Extractive preference labels are derived from data annotation records, where a sample with a higher vote count for a lab
- [supported] Subjective preference labels are obtained by directly asking crowd workers which sentence has the stronger property; the
- [supported] Comparing preference types: accuracy ordering is subjective > extractive ≈ generative; cost ordering is extractive > gen
- [supported] P2C adds preference prediction heads to a classifier (e.g., BERT) and introduces multiple preference heads, maximizing K
- [supported] P2C applies a consistency regularization loss between task and preference learning to impose that the preferred instance
- [supported] P2C selects informative pairs via disagreement-based sampling (high variance across preference predictors) and inconsist
- [supported] With generative preference, P2C consistently improves accuracy and calibration over fine-tuned RoBERTa-base baselines, a
- [supported] P2C with generative preference also outperforms GPT-3 baselines, indicating it is not just distilling instance-wise know
- [supported] With extractive preference (free), P2C outperforms strong baselines for learning with annotation records, achieving 7.59
- [supported] On DynaSent-R2 with the same number of additional annotations, preference labels are especially effective for hard sampl
- [supported] P2C shows consistent improvements across various NLP benchmarks with improved test accuracy and better calibration, sugg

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
