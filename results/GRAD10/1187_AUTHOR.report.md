# Evaluation Report — 1187_AUTHOR

- paper_id: 1187
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:18:49.444541Z
- model: glm-5.3-flash | reference_hash: 81352f8e2797
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.592 |
| Essential claim recall | 0.833 |
| Unweighted required coverage | 0.531 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 1.875 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.624 |
| Words / slide | 93.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.500 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.083 |

- required claims: 16 | evidence claims: 6 | assertions: 21
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 1124.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: explicit statement that the calibration problem was overlooked in the CLIP adaptation literature
- C03: verdict=complete score=1.0 depth=2 slides=[5, 6, 7, 8, 10] critical=False
  - missing: the exact phrase 'model-agnostic', though implied by application across methods
- C04: verdict=complete score=1.0 depth=2 slides=[4, 10] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: theory that adding a positive constant to non-negative logits changes norm but not softmax probabilities
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: proposition that scaling logits by a>1 increases range and max-class probability
- C07: verdict=complete score=1.0 depth=2 slides=[5, 6] critical=False
- C08: verdict=partial score=0.5 depth=2 slides=[6, 10] critical=False
  - missing: λ=10 and statement that it is fixed across all settings
- C09: verdict=complete score=1.0 depth=2 slides=[6, 10] critical=False
  - missing: explicit mention that it requires no validation data (implied by 'unsupervised')
- C10: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C11: verdict=misrepresented score=0.0 depth=0 slides=[7] critical=True
  - missing: figures 63.63, 40.98, 49.23; backbone ViT-B/16
- C12: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: mechanistic explanation for why ZS-Norm fails for CLIP-Adapter (overfitting to few support samples)
- C13: verdict=partial score=0.5 depth=2 slides=[6, 7, 8, 10] critical=False
  - missing: explicit statement that SaLS is the best of the three methods and applicable to any few-shot model output without modification
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: over-constraining experiment with ECE 21.31 and 31.51
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: empirical logit range/norm statistics with SaLS
- C16: verdict=partial score=0.5 depth=1 slides=[7, 8, 10] critical=False
  - missing: explicit 'model-agnostic' claim and appeal to safety-critical OOD scenarios

## Evidence diagnostics

- C04: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Deep learning is undergoing a paradigm shift with pre-trained large-scale language-vision models, such as CLIP.
- [supported] Adapters, prompt learning, and TPT methods have been developed to generalize to unseen related-domains.
- [supported] Adapter, prompt learning, and TPT methods improve discriminative performance over a zero-shot baseline, but calibration 
- [supported] On ImageNet-V2, ECE is 2.87 for zero-shot CLIP, 3.94 for CoOp, 9.40 for ClipA (CLIP-Adapter), and 13.77 for TPT.
- [supported] Recent literature (Wei et al.) suggests miscalibration is caused by increasing the logit norm during training.
- [supported] The underlying cause of miscalibration is the increase of logit ranges instead of norm.
- [supported] The method formulates training as minimizing cross-entropy subject to logits of each sample being constrained to the min
- [supported] Sample-adaptive logit scaling (SaLS) linearly rescales each sample's logits into its zero-shot logit range as an unsuper
- [supported] ZS-Norm applies zero-shot logit normalization during training with the proposed scaling inside the softmax cross-entropy
- [supported] A Penalty solution integrates explicit logit range constraints into the objective via ReLU penalty terms with weight lam
- [supported] Across few-shot prompt learning methods (average OOD), zero-shot achieves ACC 40.62 and ECE 7.18; CoOp: 40.86/10.97; CoC
- [supported] With ZS-Norm, Penalty, and SaLS improve calibration for CoOp (ECE 10.19, 8.06, 7.82) and CoCoOp (7.12, 6.15, 6.82) with 
- [supported] For adapters (average OOD), CLIP-Ad achieves ACC 34.07 and ECE 15.45; SaLS reduces its ECE to 8.95 with unchanged accura
- [supported] For TIP-Adapter(f), ACC/ECE are 41.45/19.04; SaLS reduces ECE to 8.13 at unchanged accuracy, and Penalty improves ACC to
- [supported] For TaskRes, ACC/ECE are 41.18/11.25; ZS-Norm, Penalty, and SaLS reduce ECE to 9.07, 10.62, and 9.03 respectively with c
- [supported] In test-time prompt tuning, TPT achieves average accuracy 60.61 over 11 datasets but average ECE 11.20, versus zero-shot
- [supported] Applying SaLS to TPT yields the same per-dataset accuracies as TPT but reduces average ECE from 11.20 to 9.05.
- [supported] C-TPT achieves average accuracy 60.01 and ECE 2.88; combining with the proposed ZS-Norm, Penalty, and SaLS yields averag
- [supported] The underlying cause of miscalibration in adaptation is the increase of logit ranges.
- [supported] The authors provide two training solutions (normalization, penalty) and an unsupervised inference-time scaling that cons
- [supported] The solutions reduce miscalibration error in popular OOD classification benchmarks for adapters, prompt learning, and te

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
