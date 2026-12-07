# Evaluation Report — 1187_AUTHOR

- paper_id: 1187
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:23:43.856194Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.539 |
| Essential claim recall | 0.833 |
| Unweighted required coverage | 0.469 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 1.708 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.624 |
| Words / slide | 93.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.083 |

- required claims: 16 | evidence claims: 6 | assertions: 18
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 1124.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[3] critical=False
- C02: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Statement that miscalibration in CLIP adaptation has been overlooked/unexplored
- C03: verdict=partial score=0.5 depth=2 slides=[6, 10] critical=False
  - missing: Model-agnostic characterization
- C04: verdict=complete score=1.0 depth=3 slides=[4] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Derivation that constant addition increases norm but leaves softmax unchanged
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Proposition on scaling by a>1 increasing range and max-class probability
- C07: verdict=partial score=0.5 depth=2 slides=[5, 6] critical=False
  - missing: Explicit statement that ZS-Norm applies min-max scaling to zero-shot range within training loss
- C08: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: λ=10 and fixed across all settings
- C09: verdict=complete score=1.0 depth=2 slides=[6, 10] critical=False
- C10: verdict=complete score=1.0 depth=4 slides=[7] critical=False
- C11: verdict=misrepresented score=0.0 depth=2 slides=[7] critical=True
- C12: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: Attribution of the failure mechanism (range de-adjustment, overfitting to few support samples)
- C13: verdict=complete score=1.0 depth=3 slides=[7, 10] critical=False
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Logit-range ablation results (half/quarter zero-shot range)
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Empirical logit range vs norm analysis for SaLS
- C16: verdict=partial score=0.5 depth=1 slides=[7, 10] critical=False
  - missing: Explicit model-agnostic claim, Safety-critical OOD scenario framing

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Adapters, prompt learning, and TPT methods improve discriminative performance over the zero-shot CLIP baseline but signi
- [supported] Reliability plots on ImageNet-V2 show ECE of 2.87 for ZS, 3.94 for CoOp, 9.40 for ClipA, and 13.77 for TPT.
- [supported] Recent literature (Wei et al. 2022) attributes miscalibration to increasing logit norm during training.
- [supported] The underlying cause of miscalibration is the increase of logit ranges rather than logit norm.
- [supported] The problem is formulated as minimizing the main objective H(Y,P) with logits constrained to the range of the zero-shot 
- [supported] Sample-adaptive logit scaling (SaLS) rescales each sample's logits linearly to its zero-shot logit range during inferenc
- [supported] ZS-Norm integrates zero-shot logit normalization during training.
- [supported] A penalty-based method integrates explicit logit-range constraints into the training objective via ReLU terms.
- [supported] Applied to CoOp, ZS-Norm, Penalty, and SaLS reduce ECE (10.97 to 10.19, 8.06, 7.82) with Penalty improving accuracy to 4
- [supported] Applied to CoCoOp, Penalty improves accuracy to 43.86 and reduces ECE to 6.15 from 7.69; all methods reduce ECE without 
- [supported] Applied to ProGrad, Penalty improves ACC to 42.57 and reduces ECE to 6.84 from 7.66.
- [supported] Applied to CLIP-Adapter, SaLS reduces ECE from 15.45 to 8.95 and Penalty improves ACC from 34.07 to 35.20 and ECE to 11.
- [supported] Applied to TIP-Adapter(f), SaLS reduces ECE from 19.04 to 8.13 and Penalty improves ACC to 43.73 with ECE 12.18.
- [supported] Applied to TaskRes, all proposed methods reduce ECE (11.25 to 9.07, 10.62, 9.03) with ACC preserved or slightly increase
- [supported] For TPT, the proposed methods reduce average ECE (11.20 to 10.49, 9.78, 9.05) while maintaining average accuracy (~60.6)
- [supported] For C-TPT, ZS-Norm, Penalty, and SaLS improve average accuracy to 60.27, 60.32, 60.01 (vs 60.01) and Penalty/SaLS reduce
- [supported] The proposed solutions (training normalization and penalty, plus unsupervised scaling at inference) constrain logit rang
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
