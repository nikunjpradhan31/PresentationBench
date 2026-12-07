# Evaluation Report — 1349_WHtPdnV_AUTHOR

- paper_id: 1349_WHtPdnV
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:44:14.621218Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.670 |
| Essential claim recall | 0.375 |
| Unweighted required coverage | 0.667 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 0.904 |
| Critical errors | 1 |
| Depth fit | 0.947 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.987 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 0.983 |
| Redundancy ratio (5-gram overlap) | 0.327 |
| Information density | 0.158 |
| Words / slide | 18.967 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.545 |
| CA delta (deck - prior) | -0.045 |

- required claims: 18 | evidence claims: 7 | assertions: 26
- slides: 30 (max 25)
- target w/s: 120.0 | word_count: 569.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[1, 8, 9, 10, 11, 12] critical=False
  - missing: Explicit application examples (image editing, 3D mapping)
- C02: verdict=partial score=0.5 depth=1 slides=[10, 11] critical=False
  - missing: Explicit statement that deep methods lack geometric constraints as the cause
- C03: verdict=complete score=1.0 depth=2 slides=[1, 12] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[15, 16, 18, 19] critical=False
- C05: verdict=partial score=0.5 depth=3 slides=[13, 14, 15, 26] critical=False
  - missing: Qualification on prior work focusing on perspective projection, Observability from geometry and semantics
- C06: verdict=complete score=1.0 depth=3 slides=[17, 20, 24] critical=False
- C07: verdict=complete score=1.0 depth=2 slides=[18, 19] critical=False
- C08: verdict=partial score=0.5 depth=2 slides=[19, 20] critical=False
  - missing: Explicit statement of differentiability mechanism (unrolling/implicit derivatives)
- C09: verdict=missing score=0.0 depth=1 slides=[21] critical=False
  - missing: Dataset size statistics and train/val/test splits
- C11: verdict=complete score=1.0 depth=3 slides=[22] critical=False
  - missing: TartanAir results, Exact AUC numbers
- C12: verdict=partial score=0.5 depth=2 slides=[12, 22] critical=False
  - missing: Explicit 'first deep method' priority claim
- C13: verdict=partial score=0.5 depth=3 slides=[26] critical=False
  - missing: Specific numeric comparisons, Distorted-trained improvements, GT focal length qualification
- C14: verdict=complete score=1.0 depth=3 slides=[27, 28] critical=False
  - missing: Exact 13.1% AUC@1° improvement number, TartanAir explicitly named
- C15: verdict=complete score=1.0 depth=3 slides=[29] critical=False
  - missing: TartanAir named explicitly
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Entire localization experiment
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Ablation results for each design component
- C18: verdict=partial score=0.5 depth=2 slides=[22, 24] critical=False
  - missing: Comparison of relative accuracy between gravity and FoV, Latency constraint explanation
- C20: verdict=complete score=1.0 depth=2 slides=[23, 24, 25, 27, 29, 30] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[22, 12]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[26]
- C14: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[28, 27]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[29]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[21]

## Faithfulness diagnostics

- [supported] GeoCalib performs single-image camera calibration estimating focal length, lens distortion, and intrinsic parameters.
- [supported] Camera calibration involves estimating intrinsic parameters such as focal length and lens distortion from a 2D image.
- [supported] Existing calibration works under controlled conditions (photogrammetry) and uncontrolled conditions (structure-from-moti
- [unsupported] Under uncontrolled conditions, COLMAP can fail at field-of-view estimation while GeoCalib succeeds (matches true field-o
  - category: fabrication
- [supported] Roll and pitch constitute extrinsic parameters that correspond to the gravity direction.
- [supported] Single-image camera calibration estimates gravity direction and intrinsic parameters.
- [supported] Existing line-based calibration algorithms become accurate when many lines are available.
- [supported] Existing line-based calibration algorithms fail when few lines are available.
- [supported] Deep learning methods predict gravity and intrinsic parameters from an image via a black-box deep neural network.
- [supported] Deep learning approaches to calibration are more robust but less accurate than classical approaches.
- [supported] GeoCalib combines learning and geometry, being both more robust and more accurate than existing methods.
- [supported] GeoCalib uses the perspective-field representation (latitude and up-vector) introduced by Jin et al., CVPR 2023.
- [supported] The perspective field predicts latitude from the image.
- [supported] The perspective field predicts the up-vector from the image.
- [supported] GeoCalib's architecture uses a deep network to predict up-vector, latitude, and confidence from visual cues in the input
- [supported] GeoCalib renders predicted parameters (θ, g, f, k) and compares them with the predicted fields, optimizing the parameter
- [supported] During training, the rendered parameters are compared against ground truth via a loss function.
- [supported] GeoCalib learns confidences for the up-vector and latitude predictions.
- [supported] Prior research on calibration uses proprietary datasets (SUN360, 360Cities); GeoCalib introduces OpenPano built from pub
- [partial] GeoCalib was evaluated on MegaDepth (outdoor), Stanford2D3D (indoor), and LaMAR (phones), measuring field-of-view and gr
- [supported] GeoCalib estimates reliable uncertainties: predicted uncertainty correlates with true gravity error, with larger errors 
- [supported] GeoCalib supports any camera model (pinhole, distorted, etc.).
- [CRITICAL] GeoCalib can handle lens distortion, with a pixel distortion error AUC of +3, +6, +5, +9 (higher is better), despite bei
  - category: fabrication
- [supported] GeoCalib supports optional prior calibration as partial priors, leading to improved accuracy for gravity and known field
- [supported] Multi-image optimization over images from the same camera with different gravity directions improves accuracy over avera
- [supported] GeoCalib achieves more accurate and robust single-view calibration, with benefits including interpretable uncertainties,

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
