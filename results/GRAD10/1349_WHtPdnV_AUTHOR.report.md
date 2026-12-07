# Evaluation Report — 1349_WHtPdnV_AUTHOR

- paper_id: 1349_WHtPdnV
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:38:48.261610Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.523 |
| Essential claim recall | 0.250 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 0.891 |
| Critical errors | 2 |
| Depth fit | 0.931 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.983 |
| Budget compliance | 0.333 |
| Weighted claim efficiency (w/slide) | 0.767 |
| Redundancy ratio (5-gram overlap) | 0.327 |
| Information density | 0.126 |
| Words / slide | 18.967 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.545 |
| CA delta (deck - prior) | -0.045 |

- required claims: 18 | evidence claims: 7 | assertions: 23
- slides: 30 (max 10)
- target w/s: 150.0 | word_count: 569.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[8, 9, 10, 11, 12, 5] critical=False
  - missing: named applications (image editing, 3D mapping), generalization failure of deep methods
- C02: verdict=partial score=0.5 depth=1 slides=[10, 11, 12] critical=False
  - missing: absence of geometric constraints as stated cause, cross-domain generalization
- C03: verdict=complete score=1.0 depth=2 slides=[1, 12, 15, 18] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[15, 18] critical=False
- C05: verdict=partial score=0.5 depth=2 slides=[13, 14, 15, 25] critical=False
  - missing: observability from geometry and semantics, prior-work perspective-projection scope
- C06: verdict=partial score=0.5 depth=2 slides=[17, 20] critical=False
  - missing: not directly supervised, implicit learning to aid convergence
- C07: verdict=partial score=0.5 depth=1 slides=[16, 17] critical=False
  - missing: explicit weighted least-squares formulation, confidences as weights
- C08: verdict=partial score=0.5 depth=1 slides=[18, 19] critical=False
  - missing: differentiability mechanism (unrolling / implicit derivatives)
- C09: verdict=missing score=0.0 depth=0 slides=[21] critical=False
  - missing: 2.9k panoramas, 2.6k/147/148 split, 42k training images, 16 images per panorama
- C11: verdict=partial score=0.5 depth=2 slides=[22] critical=False
  - missing: specific numbers (roll 0.4°, FoV 3.21°), UVP exception at finest FoV thresholds
- C12: verdict=partial score=0.5 depth=1 slides=[12] critical=False
  - missing: first deep method claim, no scene assumption qualifier
- C13: verdict=partial score=0.5 depth=2 slides=[26] critical=False
  - missing: numeric FoV/k1/recall values, distorted-training improvement, GT focal length qualification
- C14: verdict=partial score=0.5 depth=2 slides=[27, 28] critical=False
  - missing: 13.1% AUC@1° improvement, TartanAir dataset
- C15: verdict=complete score=1.0 depth=2 slides=[29] critical=False
  - missing: TartanAir dataset qualifier
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: visual localization experiment, InLoc/DUC evaluation, UVP comparison
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: ablation table/results, component-wise contributions
- C18: verdict=missing score=0.0 depth=0 slides=[22] critical=False
  - missing: gravity > FoV accuracy comparison, latitude constraint being weaker
- C20: verdict=complete score=1.0 depth=2 slides=[23, 25, 27, 29, 30] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[22, 12]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[26]
- C14: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[28, 27]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[29]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[21]

## Faithfulness diagnostics

- [supported] Camera intrinsic parameters include focal length and lens distortion
- [supported] Extrinsic parameters include roll and pitch, which relate to the gravity direction
- [supported] Single-image camera calibration estimates gravity and intrinsic parameters
- [supported] Line-based algorithms are accurate when many lines are available
- [supported] Line-based algorithms fail when few lines are available
- [supported] Deep learning approaches to calibration are more robust but less accurate than classical methods
- [supported] GeoCalib, combining learning and geometry, is both more robust and more accurate
- [supported] GeoCalib builds on the perspective-field representation (latitude and up-vector) of Jin et al., CVPR 2023
- [supported] A deep network predicts latitude and up-vector from visual cues in an input image
- [supported] Predicted latitude and up-vector are rendered from camera parameters and compared for optimization
- [supported] The network predicts confidence maps alongside latitude and up-vector
- [supported] Calibration is obtained via optimization with an LM solver over camera parameters (gravity + intrinsics)
- [supported] Training uses a loss against ground truth (GT)
- [supported] GeoCalib was trained on a new dataset, OpenPano, from public sources
- [partial] Previous research used proprietary datasets (SUN360, 360Cities); OpenPano makes GeoCalib fully reproducible
  - category: omitted_qualifier
- [supported] GeoCalib outperforms learning-based (DeepCalib*, ParamNet*, Perceptual, CTRL-C) and classical (MSCC, VP) baselines in fi
- [CRITICAL] GeoCalib estimates reliable uncertainties that correlate with gravity error (confidence grows for more difficult example
  - category: reversed_result
- [supported] GeoCalib supports any camera model, including pinhole and distorted models
- [CRITICAL] GeoCalib can handle lens distortion: pixel distortion error AUCs of +3, +6, +5, +9 (higher is better), despite being tra
  - category: fabrication
- [supported] GeoCalib supports optional prior calibration (partial priors)
- [supported] Leveraging known gravity or known field-of-view priors improves accuracy on MegaDepth, Stanford2D3D, and LaMAR
- [supported] Joint multi-image optimization improves calibration accuracy over averaging as the number of images increases, even with
- [supported] Benefits of geometric optimization in GeoCalib: interpretable uncertainties, flexible camera models, optional partial pr

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=1.0 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.5 grounded=False
- [question_only] Q07: grade=1.0 grounded=False
- [question_only] Q08: grade=0.5 grounded=False
- [question_only] Q09: grade=0.5 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=1.0 grounded=False
- [deck] Q01: grade=0.5 grounded=True
