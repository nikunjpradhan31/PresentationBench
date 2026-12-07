# Evaluation Report — 1187_DECKBENCH

- paper_id: 1187
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:38:00.535093Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.882 |
| Essential claim recall | 0.833 |
| Unweighted required coverage | 0.875 |
| EG (evidence grounding, gated) | 0.667 |
| SF (scientific faithfulness) | 0.920 |
| Critical errors | 1 |
| Depth fit | 0.954 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.988 |
| Budget compliance | 0.667 |
| Weighted claim efficiency (w/slide) | 2.233 |
| Redundancy ratio (5-gram overlap) | 0.006 |
| Information density | 0.432 |
| Words / slide | 64.867 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.833 |
| CA delta (deck - prior) | 0.542 |

- required claims: 16 | evidence claims: 6 | assertions: 25
- slides: 15 (max 10)
- target w/s: 150.0 | word_count: 973.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[5] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[3, 7] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[5, 6, 8] critical=False
- C05: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C07: verdict=complete score=1.0 depth=2 slides=[7, 8] critical=False
  - missing: Explicit statement of min-max scaling to zero-shot logit range before cross-entropy loss is only implied
- C08: verdict=complete score=1.0 depth=2 slides=[9] critical=False
- C09: verdict=complete score=1.0 depth=3 slides=[10] critical=False
- C10: verdict=partial score=0.5 depth=1 slides=[12, 13] critical=False
  - missing: Exact values 15.45, 8.95, 34.07
- C11: verdict=partial score=0.5 depth=1 slides=[12] critical=False
  - missing: Exact ECE and accuracy values
- C12: verdict=partial score=0.5 depth=1 slides=[12] critical=False
  - missing: ECE values 15.45 and 21.27, mechanism attribution (re-parameterization not preventing range de-adjustment)
- C13: verdict=complete score=1.0 depth=2 slides=[10, 12, 14] critical=False
- C14: verdict=partial score=0.5 depth=1 slides=[14] critical=False
  - missing: Exact ECE values for half and quarter range
- C15: verdict=complete score=1.0 depth=2 slides=[14, 13] critical=False
- C16: verdict=complete score=1.0 depth=1 slides=[3, 15, 2] critical=False

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 5, 6, 8]
- C10: P=0.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[12]
- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[12]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10, 12]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[14]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[13, 14]

## Faithfulness diagnostics

- [supported] CLIP adaptation methods (Adapters, Prompt Learning, TPT) significantly degrade calibration on OOD samples, while a zero-
- [supported] This calibration degradation on OOD samples is a critical issue for safety-critical applications such as healthcare and 
- [supported] The work provides the first empirical demonstration that CLIP adaptation degrades calibration under distributional drift
- [supported] The root cause of miscalibration is the logit range increase, not the logit norm increase.
- [supported] Three model-agnostic calibration solutions are proposed: zero-shot logit normalization (ZS-Norm), explicit constraint pe
- [supported] The three proposed solutions yield consistent calibration improvements across all adaptation families on OOD benchmarks.
- [supported] Vision-Language Models such as CLIP/ALIGN use contrastive learning to build joint embedding spaces.
- [supported] Fig. 1 shows CLIP-based adaptation methods are miscalibrated on OOD samples.
- [supported] Prior calibration work focuses on logit norm increase in fully-supervised models; CLIP adaptation literature overlooks c
- [supported] Fig. 2 shows logit norm decreases while logit range increases with miscalibration.
- [supported] Proposition 1: Adding a constant a > 0 to all logits increases the logit norm but preserves softmax probabilities.
- [supported] Proposition 2: Scaling logits by a > 1 increases the logit range and softmax confidence.
- [supported] Fig. 2 empirically validates that logit range increase correlates with miscalibration.
- [supported] ZS-Norm normalizes logits during training, the penalty method adds ReLU constraints to the loss function, and SaLS appli
- [CRITICAL] ZS-Norm integrates a logit normalization formula into the training objective, in contrast with [56], which normalizes by
  - category: reversed_result
- [supported] The penalty method directly enforces constraints, improves calibration consistently across methods, and requires no exte
- [supported] The penalty method uses an unconstrained ReLU penalty approximation with λ = 10 across all settings.
- [supported] SaLS computes a zero-shot prediction per sample and uses the ZS logit range to scale adaptation logits at inference time
- [supported] Experimental setup uses ImageNet shifts (V2, Sketch, A, R) for domain generalization and 11 fine-grained datasets (Calte
- [partial] In few-shot domain generalization, all adaptation methods degrade calibration versus zero-shot, the penalty method consi
  - category: omitted_qualifier
- [partial] TPT significantly degrades calibration versus zero-shot; SaLS reduces ECE by -2.0 for TPT and -0.9 for C-TPT, and the pe
  - category: wrong_comparator
- [supported] Table 3 reports TPT calibration results across 11 datasets, and Fig. 3 shows logit range decreases with calibration impr
- [supported] Calibration improvement correlates with reduced logit range, logit norm typically increases after calibration, and SaLS 
- [supported] Decreasing logit range below zero-shot values increases ECE; the optimal logit range matches zero-shot predictions, and 
- [supported] Calibration is as important as accuracy for reliable CLIP deployment, and the proposed solutions are model-agnostic, wor

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=0.5 grounded=False
- [question_only] Q06: grade=0.5 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
