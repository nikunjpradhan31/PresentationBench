# Evaluation Report — 1187_AUTHOR

- paper_id: 1187
- profile_id: UG30
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:15:26.281975Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.526 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.750 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.667 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.781 |
| Words / slide | 93.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.083 |

- required claims: 16 | evidence claims: 6 | assertions: 22
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 1124.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[3] critical=False
  - missing: explicit phrase 'distributional drift' not used, but OOD/ECE context implies it
- C02: verdict=complete score=1.0 depth=1 slides=[4] critical=False
- C03: verdict=partial score=0.5 depth=2 slides=[5, 6] critical=False
  - missing: 'simple' and 'model-agnostic' characterizations
- C04: verdict=complete score=1.0 depth=3 slides=[4] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire proposition
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire proposition
- C07: verdict=complete score=1.0 depth=2 slides=[5, 6] critical=False
- C08: verdict=partial score=0.5 depth=1 slides=[6] critical=False
  - missing: λ=10 and fixed across all settings
- C09: verdict=complete score=1.0 depth=2 slides=[6, 7, 10] critical=False
- C10: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: ResNet-50 backbone label
- C11: verdict=missing score=0.0 depth=0 slides=[7] critical=True
  - missing: all claimed values, ViT-B/16 backbone
- C12: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: mechanistic explanation for the failure
- C13: verdict=misrepresented score=0.0 depth=1 slides=[7] critical=True
  - missing: justification of flexibility/applicability claim
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire ablation
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: empirical range/norm analysis
- C16: verdict=complete score=1.0 depth=2 slides=[10] critical=False
  - missing: explicit 'model-agnostic' and 'safety-critical' language

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Deep learning is undergoing a paradigm shift with pre-trained large-scale language-vision models such as CLIP.
- [supported] Adapters, prompt learning, and TPT methods were developed to generalize to unseen related-domains.
- [supported] These adaptation methods improve discriminative performance of a zero-shot baseline but significantly degrade calibratio
- [supported] On ImageNet-V2, ECE is 2.87 for Zero-Shot, 3.94 for CoOp, 9.40 for ClipA, and 13.77 for TPT, showing increasing miscalib
- [supported] Recent literature (Wei+22) suggests miscalibration is caused by increasing logit norm during training.
- [supported] The underlying cause of miscalibration is the increase of logit ranges rather than the logit norm.
- [supported] The proposed formulation constrains training logits to the range of the zero-shot prediction for each sample.
- [supported] Sample-adaptive logit scaling (SaLS) rescales logits to the zero-shot min/max range at inference time.
- [supported] ZS-Norm applies zero-shot logit normalization during training via a softmax cross-entropy on scaled logits.
- [supported] A penalty solution adds ReLU-based constraint violations beyond zero-shot logit bounds to the training objective.
- [supported] On few-shot OOD results, applying the proposed methods to CoOp improves accuracy (up to +1.01 with Penalty) and reduces 
- [supported] On few-shot OOD results, SaLS reduces CoCoOp's ECE from 7.69 to 6.82 and ProGrad's from 7.66 to 6.90 without changing ac
- [supported] CLIP-Adapter degrades accuracy to 34.07 (ECE 15.45) versus zero-shot 40.62/7.18; SaLS reduces its ECE to 8.95 (-6.50).
- [supported] Penalty improves TIP-Adapter(f) accuracy from 41.45 to 43.73 (+2.28) and reduces ECE from 19.04 to 12.18; SaLS reduces E
- [supported] For TaskRes, SaLS reduces ECE from 11.25 to 9.03 (-2.22) while preserving accuracy of 41.18.
- [supported] TPT improves average OOD accuracy over zero-shot from 58.90 to 60.61 but increases ECE from 2.66 to 11.20.
- [supported] Applied to TPT, SaLS reduces average ECE to 9.05 while preserving accuracy of 60.61; ZS-Norm gives 10.49 ECE / 60.59 ACC
- [supported] C-TPT achieves 60.01 average accuracy with 2.88 ECE; applying ZS-Norm, Penalty, and SaLS yields 2.65, 2.51, and 2.71 ECE
- [supported] Reliability plots are presented to illustrate calibration.
- [supported] The work shows that the underlying cause of miscalibration in adaptation is the increase of logit ranges.
- [supported] The paper provides two training-time solutions (normalization and penalty) and an unsupervised inference-time scaling to
- [supported] The proposed solutions reduce miscalibration error on popular OOD classification benchmarks for adapters, prompt learnin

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
