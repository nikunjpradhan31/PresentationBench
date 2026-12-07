# Evaluation Report — 23770_DECKBENCH

- paper_id: 23770
- profile_id: UG10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:33:37.678615Z
- model: glm-5.3-flash | reference_hash: cfb12a80076e
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.851 |
| Essential claim recall | 0.800 |
| Unweighted required coverage | 0.844 |
| EG (evidence grounding, gated) | 0.294 |
| SF (scientific faithfulness) | 0.982 |
| Critical errors | 1 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.750 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.625 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.488 |
| Words / slide | 73.167 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.625 |
| CA delta (deck - prior) | 0.583 |

- required claims: 16 | evidence claims: 7 | assertions: 28
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 878.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[3, 11] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[3, 12] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[5, 10, 12] critical=False
- C05: verdict=complete score=1.0 depth=2 slides=[4] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[5] critical=False
- C07: verdict=partial score=0.5 depth=2 slides=[5, 10] critical=False
  - missing: Margin version of consistency loss (Eq. 6) used when y_pref degree is available
- C09: verdict=complete score=1.0 depth=2 slides=[3, 6] critical=False
- C10: verdict=complete score=1.0 depth=2 slides=[7] critical=False
- C11: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: 7.59% relative test error reduction vs. vanilla training, Explicit six-dataset list (Offensive, Polite-Wiki, Polite-SE, MNLI, DynaSent-R1, DynaSent-R2)
- C12: verdict=complete score=1.0 depth=2 slides=[8, 9, 12] critical=False
- C13: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: L1 distance to soft labels being lowest among baselines (Vanilla, Soft-labeling, CS-KD, Multi-annotator)
- C14: verdict=partial score=0.5 depth=2 slides=[5, 8] critical=False
  - missing: Offensive ablation numbers (77.81 vs 75.88), Per-component ablation evidence that each component individually improves accuracy
- C15: verdict=partial score=0.5 depth=2 slides=[9, 10] critical=False
  - missing: Improvement on hard samples across all three preference types, Definition of hard samples via annotator disagreement, Task labels improving easy samples
- C16: verdict=complete score=1.0 depth=2 slides=[9] critical=False
  - missing: ResNet-18 trained from scratch detail (minor)
- C19: verdict=complete score=1.0 depth=1 slides=[5, 10] critical=False

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7, 12]
- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8, 12]
- C12: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8, 9, 12]
- C13: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C14: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[5, 8]
- C15: P=1.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[9, 10]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]

## Faithfulness diagnostics

- [supported] Current NLP success relies on costly human-annotated benchmarks
- [supported] New data collection is expensive with marginal accuracy gains, so complementary annotation on existing benchmarks (e.g.,
- [supported] The approach uses task-specific preferences between input text pairs as auxiliary signal, enabling pair-wise comparison 
- [supported] Three preference collection methods are proposed: generative (LLMs e.g. GPT-3), extractive (from existing annotation rec
- [supported] Preference signals provide new/complementary training information
- [supported] The problem is formulated with preference labels y_pref in {0,1,0.5}, a Bradley-Terry-style preference predictor over a 
- [supported] P2C uses multi-task learning with a classification head plus multiple preference heads (T=3) and a KL-based diversity re
- [supported] P2C uses consistency regularization enforcing that preferred samples have higher classification confidence (hinge-style 
- [supported] P2C uses informative sampling based on disagreement and inconsistency
- [supported] Generative preferences use GPT-3 API prompts at medium cost with N random pairs per dataset
- [supported] Extractive preferences come from annotation records (e.g., voting scores), yielding up to N^2 pairs for free
- [supported] Subjective preferences collect 5,000 pairs via crowd workers at high cost and are the most accurate signal
- [supported] With generative preferences, P2C achieves 11.55% average relative test error reduction vs. Vanilla and outperforms GPT-3
- [supported] Generative preference learning improves calibration (lower ECE)
- [supported] CoLA: 65.4±1.0 MCC vs. 63.7±1.0 for Vanilla
- [supported] SMS Spam: 97.4±0.4 bAcc vs. 96.9±0.3 for Vanilla
- [supported] With extractive preferences, P2C achieves 4.27% average relative error reduction vs. best baselines and outperforms all 
- [supported] Extractive preferences lower ECE (6.09% vs. 9.19% for same label count) and better align with annotators (Fig 3a)
- [CRITICAL] Subjective preference achieves the best performance (71.74% Acc) with the highest improvement on hard samples (Acc_hard 
  - category: fabrication
- [supported] 5,000 generative preference labels outperform 5,000 additional task labels
- [supported] P2C generalizes to image classification (SUN Attribute) with 6.66% average error reduction (Table 7)
- [supported] Preference labels provide relative ordering that is complementary to instance-wise task labels; classifier confidence al
- [supported] P2C jointly optimizes task and preference learning, with consistency regularization bridging the two tasks
- [supported] Preference learning is dominant in RL/generation (e.g., RLHF) but under-explored for classification; learning-to-rank fo
- [supported] P2C transforms classification into preference learning, providing new annotation via pairwise preferences beyond prior a
- [supported] The core contribution is task-specific pairwise preferences as auxiliary annotation plus the P2C framework for joint cla
- [supported] Key results: 11.55% error reduction (generative), 4.27% error reduction (extractive), 6.09% ECE (subjective)
- [supported] P2C enables a new annotation paradigm offering free value from existing datasets (extractive) and a cost-effective alter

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
