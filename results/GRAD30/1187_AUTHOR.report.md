# Evaluation Report — 1187_AUTHOR

- paper_id: 1187
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:39:11.671117Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.539 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.973 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.993 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.708 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.781 |
| Words / slide | 93.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.083 |

- required claims: 16 | evidence claims: 6 | assertions: 17
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 1124.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[3, 4] critical=False
  - missing: explicit statement that the problem was overlooked/unexplored
- C03: verdict=partial score=0.5 depth=2 slides=[5, 6, 10] critical=False
  - missing: model-agnostic characterization, description as simple
- C04: verdict=partial score=0.5 depth=2 slides=[4] critical=False
  - missing: supporting analysis (constant-shift and scaling arguments) as evidence
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire derivation
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire derivation
- C07: verdict=complete score=1.0 depth=2 slides=[5, 6] critical=False
- C08: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: λ=10, fixed across all settings
- C09: verdict=complete score=1.0 depth=3 slides=[6, 10] critical=False
- C10: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C11: verdict=misrepresented score=0.0 depth=0 slides=[7] critical=True
- C12: verdict=complete score=1.0 depth=2 slides=[7] critical=False
- C13: verdict=partial score=0.5 depth=3 slides=[7, 10] critical=False
  - missing: SaLS is not strictly best in all rows (ProGrad)
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: over-constraining ablation numbers
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: logit range and norm statistics for SaLS
- C16: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: explicit model-agnostic claim, safety-critical OOD framing

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Adapters, prompt learning, and TPT methods improve discriminative performance of the zero-shot baseline but significantl
- [supported] On ImageNet-V2, ECE is 2.87 for ZS, 3.94 for CoOp, 9.40 for ClipA, and 13.77 for TPT.
- [supported] Recent literature suggests miscalibration is caused by increasing the logit norm during training.
- [supported] The underlying cause of miscalibration is the increase of logit ranges instead of norm.
- [supported] The proposed formulation constrains training logits to the range of the zero-shot prediction via constraints l_i in [l_i
- [supported] Three solutions are proposed: sample-adaptive logit scaling (SaLS), zero-shot logit normalization during training (ZS-No
- [supported] Applied to CoOp, ZS-Norm improves avg OOD accuracy to 41.59 and ECE to 10.19; Penalty 41.87/8.06; SaLS keeps 40.86 accur
- [supported] Applied to CoCoOp, ZS-Norm gives 43.70 accuracy/7.12 ECE; Penalty 43.86/6.15; SaLS keeps 43.36 with ECE 6.82.
- [supported] Applied to ProGrad, ZS-Norm gives 42.21/7.98; Penalty 42.57/6.84; SaLS keeps 42.32 with ECE 6.90.
- [supported] Applied to CLIP-Ad, ZS-Norm gives 30.06/21.27; Penalty 35.20/11.22; SaLS keeps 34.07 with ECE 8.95 (baseline 34.07/15.45
- [supported] Applied to TIP-Ad(f), ZS-Norm gives 41.73/19.80; Penalty 43.73/12.18; SaLS keeps 41.45 with ECE 8.13 (baseline 41.45/19.
- [supported] Applied to TaskRes, ZS-Norm gives 41.30/9.07; Penalty 41.29/10.62; SaLS keeps 41.18 with ECE 9.03 (baseline 41.18/11.25)
- [supported] With TPT, SaLS retains TPT's accuracy (60.61) while reducing avg ECE from 11.20 to 9.05; Penalty gives 60.35 accuracy/9.
- [supported] With C-TPT, SaLS gives 60.01 accuracy and 2.71 avg ECE; Penalty 60.32/2.51; ZS-Norm 60.27/2.65 (baselines: zero-shot 58.
- [supported] Miscalibration in adaptation is caused by the increase of logit ranges.
- [supported] The work provides two training-time solutions (normalization, penalty) and an unsupervised inference-time scaling to con
- [supported] The solutions reduce miscalibration error on popular OOD classification benchmarks for adapters, prompt learning, and te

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
