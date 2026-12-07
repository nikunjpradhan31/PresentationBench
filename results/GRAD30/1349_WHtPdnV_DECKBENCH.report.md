# Evaluation Report — 1349_WHtPdnV_DECKBENCH

- paper_id: 1349_WHtPdnV
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:44:43.938460Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.727 |
| Essential claim recall | 0.625 |
| Unweighted required coverage | 0.722 |
| EG (evidence grounding, gated) | 0.647 |
| SF (scientific faithfulness) | 0.875 |
| Critical errors | 7 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.000 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.396 |
| Words / slide | 47.500 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.682 |
| CA delta (deck - prior) | 0.091 |

- required claims: 18 | evidence claims: 7 | assertions: 44
- slides: 16 (max 25)
- target w/s: 120.0 | word_count: 760.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 3] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[2, 4, 5] critical=False
- C03: verdict=complete score=1.0 depth=3 slides=[3, 6, 8, 16] critical=False
- C04: verdict=complete score=1.0 depth=4 slides=[6] critical=False
- C05: verdict=complete score=1.0 depth=4 slides=[6, 7, 9] critical=False
- C06: verdict=partial score=0.5 depth=3 slides=[6, 7] critical=False
  - missing: confidence supervision mechanism (implicit learning, not direct)
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: train/val/test split, 16 images sampled per panorama
- C11: verdict=partial score=0.5 depth=3 slides=[11] critical=False
  - missing: AUC-at-threshold comparison table, exception at finest FoV threshold for UVP
- C12: verdict=partial score=0.5 depth=3 slides=[11, 16] critical=False
  - missing: priority claim ('first deep method'), full comparison evidence
- C13: verdict=misrepresented score=0.0 depth=0 slides=[12, 9] critical=True
  - missing: FoV error numbers, k1 error, pixel distortion recall, improvement from distorted training
- C14: verdict=complete score=1.0 depth=3 slides=[9, 14] critical=False
- C15: verdict=complete score=1.0 depth=3 slides=[14] critical=False
- C16: verdict=partial score=0.5 depth=2 slides=[15] critical=False
  - missing: baseline recall without gravity, DUC1/DUC2 breakdown
- C17: verdict=partial score=0.5 depth=3 slides=[13] critical=False
  - missing: OpenPano dataset ablation, in-domain vs cross-domain detail
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: gravity vs FoV accuracy comparison, latitude constraint explanation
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

- [supported] Camera calibration requires intrinsic/extrinsic parameters for 3D applications.
- [CRITICAL] No multi-view cues exist in crowd-sourced or single images, a critical limitation for calibration.
  - category: scope_expansion
- [supported] Classical calibration methods fail without lines, e.g. in natural scenes.
- [supported] Deep networks lack geometric constraints, leading to lower calibration accuracy.
- [supported] The classical approach UVP achieves 0.52° roll accuracy but fails in non-Manhattan scenes and fails catastrophically wit
- [supported] ParamNet has lower accuracy (2.52° roll) than classical methods but works robustly in diverse scenes.
- [supported] GeoCalib bridges the gap by learning visual cues and performing geometric optimization.
- [supported] Vanishing point detection can be unconstrained (RANSAC-based) or use the Manhattan-world assumption of 3 orthogonal VPs.
- [supported] The vertical vanishing point approximates the gravity direction.
- [supported] Vanishing point methods require man-made structures and fail in natural scenes.
- [supported] Direct deep methods regress focal length and horizon but lack geometric constraints, limiting accuracy.
- [supported] Indirect deep methods predict cues like lines and normals then regress parameters, requiring large training data and rem
- [supported] DNNs lack geometric understanding and must relearn projective geometry per task.
- [supported] GeoCalib's DNN predicts a Perspective Field: pixel-wise up-vectors and latitudes with confidence maps.
- [supported] GeoCalib optimizes camera parameters via Levenberg-Marquardt fitting with a confidence-weighted energy over up-vectors a
- [supported] The up-vector is proportional to the negative gradient of the projection function dotted with gravity.
- [supported] Latitude equals arcsin of the normalized dot product of the normal and gravity direction.
- [supported] The learned confidence ignores texture-less regions such as floors and is high near vertical lines.
- [supported] Levenberg-Marquardt is used for non-linear least squares with gravity parametrized on S² and focal length via log f.
- [supported] Optimization initialization is trivial, e.g. gravity [0,1,0] and f = 0.7·max(W,H).
- [supported] Training is end-to-end using LM differentiability via implicit derivatives, with a robust loss on parameters plus confid
- [supported] GeoCalib trained on pinhole data can optimize radial distortion, achieving 28.36% pixel distortion error vs 25.92% for G
- [supported] Partial calibration (fixing FoV) reduces gravity error by 13.1% AUC@1°.
- [supported] Uncertainty estimation flags failure cases such as texture-less regions and motion blur.
- [supported] Training used the OpenPano dataset: 2.9k panoramas yielding 42k images.
- [supported] Training ran 49 epochs with batch size 24 and inference takes 100ms per image.
- [supported] GeoCalib predicts accurate Perspective Fields and discards low-confidence (inaccurate) regions.
- [supported] Benchmarks span four datasets: Stanford2D3D, TartanAir, MegaDepth, and LaMAR.
- [supported] GeoCalib* achieves the best accuracy of 0.40° roll and 83.1% AUC@1°, outperforming UVP and ParamNet.
- [supported] GeoCalib matches classical accuracy without the Manhattan-world assumption.
- [supported] On MegaDepth radial distortion, GeoCalib-pinhole achieves 25.92% error vs 23.89% for DeepCalib*.
- [supported] GeoCalib trained on distorted data achieves the best 28.36% distortion error.
- [supported] GeoCalib generalizes zero-shot to radial distortion via its optimization module.
- [CRITICAL] Relative to PerspectiveNet+ParamNet, improved architecture adds +1.2% AUC@1°.
  - category: fabrication
- [CRITICAL] Second-order optimization adds +4.5% AUC@1°.
  - category: fabrication
- [CRITICAL] End-to-end training with uncertainties adds +7.8% AUC@1°.
  - category: fabrication
- [CRITICAL] SegNeXt backbone adds +2.1% AUC@1°.
  - category: fabrication
- [supported] Uncertainties enable focusing on well-constrained regions.
- [supported] Fixing FoV reduces gravity error by 13.1% AUC@1° on TartanAir; fixing gravity reduces FoV error by 3.5% on MegaDepth.
- [CRITICAL] Jointly optimizing shared intrinsics across 5 images improves FoV accuracy by 8.2% and improves gravity estimation even 
  - category: fabrication
- [supported] On InLoc visual localization, GeoCalib gravity gives 55.0% recall (0.5m, 10°) vs 52.7% for UVP gravity.
- [supported] Gravity uncertainty enables robust RANSAC scoring in localization.
- [CRITICAL] GeoCalib is best in 8/12 metrics, more accurate than classical and deep methods, robust without Manhattan-world assumpti
  - category: fabrication
- [supported] GeoCalib enables accurate single-image calibration for image editing, 3D mapping, and localization.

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
