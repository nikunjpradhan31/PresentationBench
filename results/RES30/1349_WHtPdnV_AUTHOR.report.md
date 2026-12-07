# Evaluation Report — 1349_WHtPdnV_AUTHOR

- paper_id: 1349_WHtPdnV
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:58:32.841125Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.533 |
| Essential claim recall | 0.375 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 0.833 |
| Critical errors | 1 |
| Depth fit | 0.800 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.950 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 0.800 |
| Redundancy ratio (5-gram overlap) | 0.327 |
| Information density | 0.158 |
| Words / slide | 18.967 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.545 |
| CA delta (deck - prior) | -0.045 |

- required claims: 19 | evidence claims: 7 | assertions: 24
- slides: 30 (max 25)
- target w/s: 120.0 | word_count: 569.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=2 slides=[8, 9, 10, 11, 12] critical=False
  - missing: application examples (image editing, 3D mapping)
- C02: verdict=partial score=0.5 depth=1 slides=[10, 11] critical=False
  - missing: explicit causal link: missing 3D-geometric constraints causes inaccuracy and poor generalization
- C03: verdict=complete score=1.0 depth=2 slides=[12, 15, 18, 19] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[15, 18] critical=False
- C05: verdict=complete score=1.0 depth=3 slides=[13, 14, 15, 25, 26] critical=False
- C06: verdict=partial score=0.5 depth=2 slides=[17, 20] critical=False
  - missing: no direct supervision of confidences / implicit learning
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: weighted squared-residual objective, confidences as weights
- C08: verdict=partial score=0.5 depth=2 slides=[19] critical=False
  - missing: explicit statement of differentiable optimization, unrolling/implicit derivatives
- C09: verdict=missing score=0.0 depth=0 slides=[21] critical=False
  - missing: all quantitative dataset statistics
- C11: verdict=partial score=0.5 depth=2 slides=[22] critical=False
  - missing: TartanAir results, specific AUC metrics/median errors, UVP exception caveat
- C12: verdict=partial score=0.5 depth=2 slides=[8, 9, 11, 12, 22] critical=False
  - missing: 'first' deep method to consistently match classical accuracy, no-scene-assumption framing
- C13: verdict=partial score=0.5 depth=2 slides=[26] critical=False
  - missing: numeric FoV/k1/recall errors, distortion-trained variant improvements, GT-focal-length qualification
- C14: verdict=partial score=0.5 depth=2 slides=[27, 28] critical=False
  - missing: 13.1% AUC@1° improvement figure, TartanAir-specific results
- C15: verdict=complete score=1.0 depth=3 slides=[29] critical=False
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire localization experiment
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: ablation evidence for each component
- C18: verdict=missing score=0.0 depth=0 slides=[22] critical=False
  - missing: explicit gravity-vs-FoV comparison statement and latitude-constraint explanation
- C19: verdict=partial score=0.5 depth=2 slides=[13, 14, 25] critical=False
  - missing: observability/sufficiency assumption statement, up-vector derivation as directional derivative
- C20: verdict=complete score=1.0 depth=2 slides=[23, 24, 25, 27, 28, 29, 30] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[22, 12]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[26]
- C14: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[28, 27]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[29]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[21]

## Faithfulness diagnostics

- [supported] GeoCalib performs single-image camera calibration by learning with geometric optimization.
- [supported] Camera intrinsic parameters include focal length and lens distortion.
- [supported] Existing classical calibration algorithms are accurate when many lines are available.
- [supported] Existing classical calibration algorithms fail when only few lines are available.
- [supported] Deep learning approaches to calibration are more robust but less accurate than classical methods.
- [supported] GeoCalib combines learning and geometry, and is both more robust and more accurate than existing approaches.
- [supported] GeoCalib builds on the perspective-field representation of Jin et al. (CVPR 2023), using latitude and up-vector cues.
- [supported] GeoCalib uses a deep network to predict up-vector, latitude, and confidence maps from visual cues in the input image.
- [supported] Predicted gravity and intrinsic parameters (θ, g, f, k) are rendered, compared, and optimized with an LM solver.
- [supported] GeoCalib is trained with a loss against ground truth via the LM optimization.
- [supported] GeoCalib predicts learned confidences for the up-vector and latitude fields.
- [partial] Previous calibration research used proprietary datasets (SUN360, 360Cities), while the new OpenPano dataset comes from p
  - category: omitted_qualifier
- [partial] GeoCalib was evaluated on MegaDepth (outdoor), Stanford2D3D (indoor), and LaMAR (phones), comparing field-of-view and gr
  - category: omitted_qualifier
- [supported] GeoCalib estimates reliable uncertainties that correlate with true gravity error.
- [supported] GeoCalib supports any camera model, including pinhole and distorted models.
- [CRITICAL] GeoCalib can handle lens distortion, with pixel distortion error AUCs of +3, +6, +5, +9 even though it was trained only 
  - category: fabrication
- [supported] GeoCalib supports optional prior calibration (partial priors) for gravity and field of view.
- [supported] Leveraging partial priors (known gravity or known FoV) improves gravity and field-of-view accuracy across MegaDepth, Sta
- [supported] Joint multi-image optimization over multiple images of the same camera but different gravity directions improves gravity
- [supported] GeoCalib provides more accurate and robust single-view calibration, with benefits including interpretable uncertainties,
- [unsupported] COLMAP fails while GeoCalib succeeds in estimating field-of-view on uncontrolled-condition images.
- [contradicted] Intrinsic calibration maps a 2D image to a 3D object reconstruction.
  - category: method_misrepresentation
- [supported] Extrinsic calibration estimates roll and pitch, i.e., the gravity direction.
- [supported] Single-image camera calibration estimates gravity and intrinsic parameters.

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
