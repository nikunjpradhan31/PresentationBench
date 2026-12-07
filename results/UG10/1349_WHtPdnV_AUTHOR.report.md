# Evaluation Report — 1349_WHtPdnV_AUTHOR

- paper_id: 1349_WHtPdnV
- profile_id: UG10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:32:04.475464Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.523 |
| Essential claim recall | 0.250 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 0.932 |
| Critical errors | 1 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.750 |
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

- required claims: 18 | evidence claims: 7 | assertions: 22
- slides: 30 (max 10)
- target w/s: 150.0 | word_count: 569.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[8, 9, 11, 12] critical=False
  - missing: Application examples (image editing, 3D mapping)
- C02: verdict=partial score=0.5 depth=1 slides=[10, 11] critical=False
  - missing: Explicit statement that learned methods lack geometric constraints, Poor generalization evidence
- C03: verdict=complete score=1.0 depth=1 slides=[12, 15, 18] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[15, 17, 18] critical=False
- C05: verdict=partial score=0.5 depth=1 slides=[13, 14, 25, 26] critical=False
  - missing: Geometric/semantic observability of cues, Contrast with prior perspective-only work
- C06: verdict=partial score=0.5 depth=1 slides=[17, 20] critical=False
  - missing: Implicit (not directly supervised) learning of confidences, Role in optimization convergence
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Objective function formulation, Confidences-as-weights weighting
- C08: verdict=partial score=0.5 depth=1 slides=[19] critical=False
  - missing: Differentiability claim, Unrolling vs implicit differentiation
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 2.9k panoramas and train/val/test split, 42k training images via 16 samples per panorama
- C11: verdict=partial score=0.5 depth=1 slides=[22] critical=False
  - missing: TartanAir results, Numeric AUC values (e.g., roll 0.4°, FoV 3.21°), Exception for finest-threshold FoV
- C12: verdict=partial score=0.5 depth=1 slides=[11, 12, 22] critical=False
  - missing: 'First deep method' priority claim, No scene assumption qualification
- C13: verdict=partial score=0.5 depth=1 slides=[26] critical=False
  - missing: FoV/k1/recall numbers (pinhole and distorted-trained), GT focal length qualification for pixel distortion error
- C14: verdict=partial score=0.5 depth=1 slides=[28] critical=False
  - missing: 13.1% improvement number, TartanAir dataset
- C15: verdict=complete score=1.0 depth=1 slides=[29] critical=False
  - missing: TartanAir dataset label
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: InLoc/DUC1/DUC2 localization experiments, Soft gravity prior in pose refinement, Comparison to UVP gravity
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Ablation results, Components validated: dataset, LM vs ParamNet, e2e training, uncertainties, SegNeXt
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Gravity vs FoV relative accuracy, Weaker latitude constraint discussion
- C20: verdict=complete score=1.0 depth=1 slides=[23, 25, 27, 29, 30] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[22, 12]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[26]
- C14: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[28, 27]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[29]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[21]

## Faithfulness diagnostics

- [supported] Camera calibration involves estimating intrinsic parameters (focal length, lens distortion) from 2D images of 3D objects
- [supported] Camera calibration also includes extrinsic parameters such as roll and pitch, which relate to the gravity direction.
- [supported] Single-image camera calibration estimates gravity direction and intrinsic parameters from one image.
- [supported] Existing (classical) algorithms relying on many lines are accurate.
- [supported] Existing line-based algorithms fail when few lines are available.
- [supported] Deep learning approaches to calibration use a black-box deep neural network to predict gravity and intrinsic parameters.
- [supported] Deep learning calibration methods are more robust but less accurate than classical methods.
- [supported] GeoCalib combines learning and geometry, being both more robust and more accurate.
- [supported] The perspective-field representation [Jin et al, CVPR 2023] includes a latitude component.
- [supported] The perspective-field representation [Jin et al, CVPR 2023] includes an up-vector component.
- [supported] GeoCalib's architecture uses a deep network to predict up-vector, latitude, and confidence maps from an input image's vi
- [supported] GeoCalib's training renders calibration parameters predicted by an LM solver from the network outputs and compares them 
- [supported] GeoCalib produces learned confidence maps for up-vector and latitude.
- [partial] Previous calibration research relies on proprietary datasets (SUN360, 360Cities).
  - category: omitted_qualifier
- [supported] The authors introduce OpenPano, a new dataset from public sources, making GeoCalib fully reproducible.
- [supported] GeoCalib is evaluated on MegaDepth (outdoor), Stanford2D3D (indoor), and LaMAR (phones) using field-of-view and gravity 
- [supported] GeoCalib estimates reliable uncertainties via an LM solver, outputting uncertainty (Σ) alongside gravity and intrinsics.
- [supported] GeoCalib supports any camera model, e.g., pinhole and distorted models.
- [CRITICAL] GeoCalib can handle lens distortion: trained only on pinhole images, it achieves pixel distortion error AUC values of +3
  - category: wrong_comparator
- [supported] GeoCalib supports optional prior calibration to leverage partial priors (known gravity or known FoV vs. no prior).
- [supported] Joint multi-image optimization of Gravity and FoV accuracy outperforms averaging for multiple images of the same camera 
- [supported] GeoCalib delivers more accurate and robust single-view calibration, with benefits including interpretable uncertainties,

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
