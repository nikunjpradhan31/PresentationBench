# Evaluation Report — 1349_WHtPdnV_DECKBENCH

- paper_id: 1349_WHtPdnV
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:39:34.706953Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.678 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.684 |
| EG (evidence grounding, gated) | 0.647 |
| SF (scientific faithfulness) | 0.833 |
| Critical errors | 7 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 0.625 |
| Weighted claim efficiency (w/slide) | 1.906 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.317 |
| Words / slide | 47.500 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.682 |
| CA delta (deck - prior) | 0.091 |

- required claims: 19 | evidence claims: 7 | assertions: 48
- slides: 16 (max 10)
- target w/s: 150.0 | word_count: 760.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 3, 5, 16] critical=False
- C02: verdict=partial score=0.5 depth=2 slides=[2, 5] critical=False
  - missing: poor generalization of learned approaches
- C03: verdict=complete score=1.0 depth=2 slides=[1, 3, 6, 8, 16] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C05: verdict=complete score=1.0 depth=3 slides=[6, 7, 9] critical=False
- C06: verdict=partial score=0.5 depth=3 slides=[6, 7, 13] critical=False
  - missing: no direct supervision of confidences
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[8] critical=False
  - missing: unrolling alternative for differentiability
- C09: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: train/val/test split, 16 square images per panorama
- C11: verdict=partial score=0.5 depth=3 slides=[11, 16] critical=False
  - missing: FoV error fact (3.21°), UVP slightly better at finest FoV thresholds
- C12: verdict=partial score=0.5 depth=3 slides=[11, 16] critical=False
  - missing: priority claim: first deep method
- C13: verdict=misrepresented score=0.0 depth=3 slides=[12] critical=True
  - missing: FoV/k1/recall numbers, distort-trained improvement
- C14: verdict=complete score=1.0 depth=3 slides=[9, 14] critical=False
- C15: verdict=partial score=0.5 depth=2 slides=[14] critical=False
  - missing: comparison vs averaging independent estimates, monotonic trend with number of images
- C16: verdict=partial score=0.5 depth=2 slides=[15] critical=False
  - missing: baseline without gravity, soft-constraint framing, DUC1/DUC2 detail
- C17: verdict=partial score=0.5 depth=2 slides=[13] critical=False
  - missing: OpenPano dataset ablation component
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: gravity vs FoV accuracy comparison and explanation
- C19: verdict=complete score=1.0 depth=3 slides=[6, 7, 9] critical=False
- C20: verdict=complete score=1.0 depth=1 slides=[9, 14, 15, 16] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 11, 16]
- C12: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[3, 11]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[12, 9]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 14]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[14]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[15]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[13, 10]

## Faithfulness diagnostics

- [supported] Camera calibration requires intrinsic/extrinsic parameters for 3D applications
- [partial] No multi-view cues exist in crowd-sourced or single images, limiting calibration
  - category: scope_expansion
- [supported] Classical calibration methods fail without lines, e.g., in natural scenes
- [supported] Deep networks lack geometric constraints, leading to lower calibration accuracy
- [supported] Classical approach UVP achieves 0.52° roll accuracy but fails in non-Manhattan scenes
- [supported] Deep network ParamNet achieves 2.52° roll accuracy, lower than classical methods
- [supported] GeoCalib bridges the gap by learning visual cues combined with geometric optimization
- [supported] Vertical vanishing point approximates the gravity direction
- [supported] Vanishing point methods include unconstrained (RANSAC-based) and Manhattan-world (3 orthogonal VPs) approaches
- [supported] Classical geometric methods require man-made structures and fail in natural scenes
- [supported] Direct deep learning methods regress parameters but lack geometric constraints, yielding low accuracy
- [partial] Indirect deep learning methods predict cues (lines, normals) but require large training data and remain less accurate th
  - category: omitted_qualifier
- [supported] GeoCalib predicts a Perspective Field with pixel-wise up-vector, latitude, and confidence maps using a DNN
- [supported] GeoCalib uses Levenberg-Marquardt fitting to estimate camera parameters from the predicted Perspective Field
- [supported] Up-vector represents the direction of vertical lines/upright objects via gradient of projection with gravity direction
- [supported] Latitude is defined as the angle from the horizontal plane, computed via arcsin of normalized n·g
- [supported] Confidence is learned to ignore texture-less regions such as the floor, with high confidence near vertical lines
- [supported] Gravity is parametrized on S² and focal length via log f in the Levenberg-Marquardt optimization
- [supported] Optimization initialization is trivial: gravity [0,1,0] and f = 0.7·max(W,H)
- [supported] Training is end-to-end via differentiability of the LM step using implicit derivatives
- [supported] GeoCalib supports arbitrary distortion: trained on pinhole, it can optimize radial distortion
- [supported] Radial distortion: GeoCalib-distorted achieves 28.36% pixel distortion error vs 25.92% for GeoCalib-pinhole
- [supported] Partial calibration with fixed FoV reduces gravity error by 13.1% AUC@1°
- [supported] Uncertainty estimation flags failure cases such as texture-less regions and motion blur
- [supported] Training uses OpenPano, 2.9k panoramas yielding 42k images
- [supported] Training: 49 epochs, batch size 24, 100ms/image inference
- [supported] GeoCalib predicts accurate Perspective Fields and discards low-confidence (inaccurate) regions
- [supported] Benchmark uses 4 datasets: Stanford2D3D, TartanAir, MegaDepth, LaMAR
- [supported] GeoCalib* achieves best accuracy: 0.40° roll and 83.1% AUC@1°
- [supported] GeoCalib outperforms classical (UVP) and deep (ParamNet) methods on gravity and FoV estimation
- [supported] GeoCalib matches classical accuracy without the Manhattan-world assumption
- [supported] On MegaDepth radial distortion, GeoCalib-pinhole achieves 25.92% error vs 23.89% for DeepCalib*
- [supported] GeoCalib trained on distorted data achieves best 28.36% distortion error
- [supported] GeoCalib shows zero-shot generalization to radial distortion via its optimization step
- [CRITICAL] Compared with PerspectiveNet+ParamNet architecture: improved architecture adds +1.2% AUC@1°
  - category: fabrication
- [CRITICAL] Second-order optimization adds +4.5% AUC@1°
  - category: fabrication
- [CRITICAL] End-to-end training with uncertainties adds +7.8% AUC@1°
  - category: fabrication
- [CRITICAL] SegNeXt backbone adds +2.1% AUC@1°
  - category: fabrication
- [supported] Uncertainties enable focus on well-constrained regions
- [CRITICAL] Partial calibration with fixed gravity reduces FoV error by 3.5% (MegaDepth)
  - category: fabrication
- [CRITICAL] Multi-image joint optimization of shared intrinsics improves FoV accuracy by 8.2% with 5 images
  - category: fabrication
- [supported] Multi-image optimization improves gravity estimation even without visual overlap
- [supported] On InLoc visual localization, GeoCalib gravity achieves 55.0% recall at 0.5m/10°
- [supported] On InLoc, UVP gravity achieves 52.7% recall, a less accurate prior
- [supported] Gravity uncertainty enables robust RANSAC scoring in localization
- [CRITICAL] GeoCalib is best in 8/12 metrics, more accurate than classical and deep methods
  - category: fabrication
- [supported] GeoCalib is robust to diverse scenes without a Manhattan-world assumption
- [supported] GeoCalib enables accurate single-image calibration for image editing, 3D mapping, and localization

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
- [deck] Q01: grade=1.0 grounded=True
