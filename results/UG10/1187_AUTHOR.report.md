# Evaluation Report — 1187_AUTHOR

- paper_id: 1187
- profile_id: UG10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:23:36.636945Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.579 |
| Essential claim recall | 1.000 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 0.979 |
| Critical errors | 1 |
| Depth fit | 0.979 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.745 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 1.833 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.624 |
| Words / slide | 93.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.500 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.083 |

- required claims: 16 | evidence claims: 6 | assertions: 24
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 1124.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[3] critical=False
- C02: verdict=missing score=0.0 depth=0 slides=[2, 3] critical=False
  - missing: explicit statement that calibration of CLIP adaptation is an unexplored/overlooked problem
- C03: verdict=complete score=1.0 depth=1 slides=[5, 6, 10] critical=False
  - missing: explicit 'model-agnostic' label
- C04: verdict=complete score=1.0 depth=2 slides=[4, 10] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: the lemma/proof about additive constants and norm-invariance of softmax
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: scaling lemma proof
- C07: verdict=complete score=1.0 depth=0 slides=[5, 6] critical=False
- C08: verdict=missing score=0.0 depth=0 slides=[6] critical=False
  - missing: λ=10.0 fixed across all settings
- C09: verdict=complete score=1.0 depth=0 slides=[6, 10] critical=False
- C10: verdict=complete score=1.0 depth=1 slides=[7] critical=False
  - missing: explicit ResNet-50 backbone label
- C11: verdict=missing score=0.0 depth=0 slides=[7] critical=False
  - missing: ECE 63.63/40.98 and accuracy 25.86/49.23 figures for ViT-B/16
- C12: verdict=partial score=0.5 depth=0 slides=[7] critical=False
  - missing: explanation of why ZS-Norm fails for CLIP-Adapter (re-parameterization, support-sample overfitting)
- C13: verdict=complete score=1.0 depth=1 slides=[7, 8, 10] critical=False
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: over-constraining ablation (half/quarter zero-shot range results)
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: empirical range/norm statistics under SaLS
- C16: verdict=partial score=0.5 depth=1 slides=[3, 10] critical=False
  - missing: 'model-agnostic' statement, safety-critical OOD scenario appeal

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Deep learning is undergoing a paradigm shift with pre-trained large-scale language-vision models, such as CLIP.
- [supported] Adapters, Prompt Learning, and TPT methods have been developed to generalize for unseen related-domains.
- [supported] These adaptation methods improve the discriminative performance of a zero-shot baseline, but calibration is significantl
- [supported] Zero-shot CLIP on ImageNet-V2 has an ECE of 2.87.
- [supported] CoOp on ImageNet-V2 has an ECE of 3.94.
- [supported] ClipA on ImageNet-V2 has an ECE of 9.40.
- [supported] TPT on ImageNet-V2 has an ECE of 13.77.
- [supported] Recent literature (Wei et al., 2022) suggests that miscalibration is caused by increasing the logit norm during training
- [supported] The underlying cause of miscalibration is the increase of the logit ranges instead of norm.
- [supported] The proposed constrained formulation restricts training logits to the range of the zero-shot prediction (logits between 
- [supported] A sample-adaptive logit scaling (SaLS) is proposed, which rescales logits linearly into the zero-shot logit range.
- [supported] A zero-shot logit normalization during training (ZS-Norm) is proposed for the main cross-entropy objective.
- [supported] An explicit penalty term is integrated into the training objective penalizing logits outside the zero-shot logit range.
- [supported] With CoOp, ZS-Norm gives 41.59 avg OOD accuracy (+0.73) and ECE 10.19 (−0.78); Penalty gives 41.87 (+1.01) and ECE 8.06 
- [supported] CoCoOp baseline: 43.36 ACC, 7.69 ECE; w/ ZS-Norm 43.70 ACC, 7.12 ECE; w/ Penalty 43.86 ACC, 6.15 ECE; w/ SaLS 43.36 ACC,
- [supported] ProGrad baseline: 42.32 ACC, 7.66 ECE; w/ ZS-Norm 42.21 ACC, 7.98 ECE; w/ Penalty 42.57 ACC, 6.84 ECE; w/ SaLS 42.32 ACC
- [supported] Zero-shot baseline: 40.62 avg OOD ACC, 7.18 ECE.
- [supported] CLIP-Ad baseline: 34.07 ACC, 15.45 ECE; w/ ZS-Norm 30.06 ACC, 21.27 ECE; w/ Penalty 35.20 ACC, 11.22 ECE; w/ SaLS 34.07 
- [supported] TIP-Ad(f) baseline: 41.45 ACC, 19.04 ECE; w/ ZS-Norm 41.73 ACC, 19.80 ECE; w/ Penalty 43.73 ACC, 12.18 ECE; w/ SaLS 41.4
- [supported] TaskRes baseline: 41.18 ACC, 11.25 ECE; w/ ZS-Norm 41.30 ACC, 9.07 ECE; w/ Penalty 41.29 ACC, 10.62 ECE; w/ SaLS 41.18 A
- [CRITICAL] On a 10-image-test OOD benchmark, zero-shot CLIP has 58.90 avg ACC and 2.66 avg ECE, while TPT achieves 60.61 ACC and 11
  - category: scope_expansion
- [supported] C-TPT achieves 60.01 avg ACC and 2.88 avg ECE; with SaLS, 60.01 ACC and 2.71 ECE; w/ Penalty 60.32 ACC and 2.51 ECE.
- [supported] The proposed solutions (normalization, penalty, and unsupervised test-time SaLS scaling) constrain the logit range based
- [supported] The proposed solutions reduce miscalibration error in popular OOD classification benchmarks for adapters, prompt learnin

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
