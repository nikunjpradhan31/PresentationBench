# Evaluation Report — 1187_AUTHOR

- paper_id: 1187
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:57:06.094127Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.645 |
| Essential claim recall | 0.833 |
| Unweighted required coverage | 0.594 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.955 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.989 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.042 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.781 |
| Words / slide | 93.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.800 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.083 |

- required claims: 16 | evidence claims: 6 | assertions: 25
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 1124.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[3] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[3, 4] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[5, 6, 10] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[4] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma on constant shift of non-negative logits
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Scaling proposition
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C08: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: λ=10 fixed across settings
- C09: verdict=complete score=1.0 depth=3 slides=[6, 10] critical=False
- C10: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C11: verdict=misrepresented score=0.0 depth=0 slides=[7] critical=True
- C12: verdict=complete score=1.0 depth=3 slides=[7] critical=False
  - missing: Attribution mechanism for the degradation
- C13: verdict=partial score=0.5 depth=2 slides=[7, 10] critical=False
  - missing: Explicit statement that SaLS is the best method
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Range-shrinking ablation numbers
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Empirical range/norm measurements under SaLS
- C16: verdict=partial score=0.5 depth=1 slides=[5, 7, 10] critical=False
  - missing: Model-agnostic label, safety-critical framing

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Deep learning is undergoing a paradigm shift with pre-trained large-scale language-vision models such as CLIP.
- [supported] Adapters, Prompt Learning, and TPT methods have been developed to generalize for unseen related-domains.
- [supported] These adaptation methods improve discriminative performance over the zero-shot baseline but calibration is significantly
- [supported] Zero-shot calibration on ImageNet-V2 has ECE of 2.87.
- [supported] CoOp calibration on ImageNet-V2 has ECE of 3.94.
- [supported] ClipA calibration on ImageNet-V2 has ECE of 9.40.
- [supported] TPT calibration on ImageNet-V2 has ECE of 13.77.
- [supported] Recent literature (Wei+22) suggests miscalibration is caused by increasing the logit norm during training.
- [supported] The underlying cause of miscalibration is the increase of the logit ranges instead of the norm.
- [supported] The method constrains training logits to the range of the zero-shot prediction via a constrained optimization problem (m
- [supported] Proposes sample-adaptive logit scaling (SaLS) scaling logits so they fall within the zero-shot logit range.
- [supported] Proposes zero-shot logit normalization during training (ZS-Norm) using rescaled logits l'_i in the cross-entropy objecti
- [supported] Proposes integrating explicit constraints in the objective via a penalty term with ReLU violations scaled by λ.
- [supported] Applied to CoOp over OOD benchmarks: Zero-Shot 40.62 ACC / 7.18 ECE; CoOp 40.86 / 10.97; w/ ZS-Norm 41.59 / 10.19; w/ Pe
- [supported] Applied to CoCoOp: CoCoOp 43.36 / 7.69; w/ ZS-Norm 43.70 / 7.12; w/ Penalty 43.86 / 6.15; w/ SaLS 43.36 / 6.82 (avg OOD 
- [supported] Applied to ProGrad: ProGrad 42.32 / 7.66; w/ ZS-Norm 42.21 / 7.98; w/ Penalty 42.57 / 6.84; w/ SaLS 42.32 / 6.90 (avg OO
- [supported] Applied to CLIP-Ad: CLIP-Ad 34.07 / 15.45; w/ ZS-Norm 30.06 / 21.27; w/ Penalty 35.20 / 11.22; w/ SaLS 34.07 / 8.95 (avg
- [supported] Applied to TIP-Ad(f): TIP-Ad(f) 41.45 / 19.04; w/ ZS-Norm 41.73 / 19.80; w/ Penalty 43.73 / 12.18; w/ SaLS 41.45 / 8.13 
- [supported] Applied to TaskRes: TaskRes 41.18 / 11.25; w/ ZS-Norm 41.30 / 9.07; w/ Penalty 41.29 / 10.62; w/ SaLS 41.18 / 9.03 (avg 
- [supported] For TPT: TPT achieves 60.61 avg ACC and 11.20 ECE; w/ ZS-Norm 60.59 / 10.49; w/ Penalty 60.35 / 9.78; w/ SaLS 60.61 / 9.
- [supported] For C-TPT: C-TPT achieves 60.01 avg ACC and 2.88 ECE; w/ ZS-Norm 60.27 / 2.65; w/ Penalty 60.32 / 2.51; w/ SaLS 60.01 / 
- [supported] Zero-shot baseline achieves 58.90 avg ACC and 2.66 avg ECE across the 11 OOD datasets.
- [supported] Provided two solutions (normalization, penalty) during training and an unsupervised scaling at inference time to constra
- [supported] The solutions reduce miscalibration error in popular OOD classification benchmarks for adapters, prompt learning, and te
- [supported] Zero-shot ImageNet ACC 56.03 and ECE 5.04; per-dataset ACC values given for ImageNet-A 58.17, Caltech 85.68, Pets 83.62,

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
