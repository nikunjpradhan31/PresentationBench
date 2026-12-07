# Evaluation Report — 1349_WHtPdnV_DECKBENCH

- paper_id: 1349_WHtPdnV
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:59:19.594830Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.800 |
| Essential claim recall | 0.625 |
| Unweighted required coverage | 0.816 |
| EG (evidence grounding, gated) | 0.647 |
| SF (scientific faithfulness) | 0.872 |
| Critical errors | 6 |
| Depth fit | 0.976 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.994 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.250 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.396 |
| Words / slide | 47.500 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.682 |
| CA delta (deck - prior) | 0.091 |

- required claims: 19 | evidence claims: 7 | assertions: 39
- slides: 16 (max 25)
- target w/s: 120.0 | word_count: 760.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 3, 16] critical=False
- C02: verdict=partial score=0.5 depth=2 slides=[2, 5] critical=False
  - missing: poor generalization of learned methods
- C03: verdict=complete score=1.0 depth=3 slides=[3, 6, 8, 16] critical=False
- C04: verdict=complete score=1.0 depth=4 slides=[6] critical=False
- C05: verdict=complete score=1.0 depth=4 slides=[6, 7, 9] critical=False
- C06: verdict=complete score=1.0 depth=3 slides=[6, 7, 8] critical=False
- C07: verdict=complete score=1.0 depth=4 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=4 slides=[8] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: train/val/test split 2.6k/147/148, 16 square images per panorama
- C11: verdict=complete score=1.0 depth=3 slides=[11] critical=False
- C12: verdict=partial score=0.5 depth=3 slides=[11, 16] critical=False
  - missing: 'first deep method' claim
- C13: verdict=misrepresented score=0.0 depth=3 slides=[12] critical=True
  - missing: FoV 4.55°/4.38°, k1 errors 0.07/0.06, pixel distortion recall 37.10%/40.28%
- C14: verdict=complete score=1.0 depth=3 slides=[9, 14] critical=False
- C15: verdict=complete score=1.0 depth=3 slides=[14] critical=False
- C16: verdict=complete score=1.0 depth=3 slides=[15] critical=False
- C17: verdict=partial score=0.5 depth=3 slides=[13] critical=False
  - missing: OpenPano dataset ablation component
- C18: verdict=partial score=0.5 depth=2 slides=[11, 14] critical=False
  - missing: explicit comparison, latitude-constraint explanation
- C19: verdict=complete score=1.0 depth=3 slides=[7, 9] critical=False
- C20: verdict=complete score=1.0 depth=2 slides=[9, 14, 15, 16] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 11, 16]
- C12: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[3, 11]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[12, 9]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 14]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[14]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[15]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[13, 10]

## Faithfulness diagnostics

- [supported] GeoCalib is a method for learning single-image calibration with geometric optimization, by authors from ETH Zurich and M
- [supported] Camera calibration requires intrinsic/extrinsic parameters for 3D applications, but crowd-sourced or single images lack 
- [supported] Classical calibration methods fail without lines, e.g., in natural scenes.
- [supported] Deep networks for calibration lack geometric constraints, leading to lower accuracy.
- [supported] Classical approaches like UVP achieve high accuracy (0.52° roll) but fail in non-Manhattan scenes and catastrophically f
- [supported] Deep networks like ParamNet achieve lower accuracy (2.52° roll) than classical methods but are robust in diverse scenes.
- [supported] GeoCalib bridges the gap by learning visual cues combined with geometric optimization.
- [supported] Vanishing point detection methods are either unconstrained (RANSAC-based) or use the Manhattan-world assumption of 3 ort
- [supported] The vertical vanishing point approximately gives the gravity direction.
- [supported] Classical VP methods require man-made structures and fail in natural scenes; geometry provides accurate constraints but 
- [supported] Direct deep methods regress parameters like focal length and horizon but lack geometric constraints, yielding low accura
- [supported] Indirect deep methods predict cues (lines, normals) then regress parameters, requiring large training data and remaining
- [supported] DNNs lack geometric understanding and relearn projective geometry per task.
- [supported] GeoCalib predicts a Perspective Field with pixel-wise up-vector and latitude plus confidence maps via a DNN.
- [supported] GeoCalib optimizes camera parameters by Levenberg-Marquardt fitting of a confidence-weighted energy over up-vectors and 
- [supported] The up-vector is proportional to the projected gradient of the gravity direction: u_p ∝ -∇π(P)·g.
- [supported] The latitude is the angle from the horizontal plane, φ_p = arcsin(nᵀg/||n||₂).
- [supported] The learned confidence ignores texture-less regions like the floor and is high near vertical lines (Fig. 3).
- [supported] Gravity is parametrized on S² and focal length via log f, optimized with Levenberg-Marquardt.
- [supported] Initialization is trivial, e.g., g = [0,1,0]ᵀ and f = 0.7·max(W,H).
- [supported] Training is end-to-end via differentiability of the LM step using implicit derivatives, with a loss on parameter error p
- [CRITICAL] GeoCalib trained on pinhole can optimize a radial distortion model, yielding 28.36% pixel distortion error vs. 25.92% fo
  - category: reversed_result
- [supported] Fixing the FoV (partial calibration) reduces gravity error by 13.1% AUC@1° (Table 3).
- [supported] GeoCalib's uncertainty estimation flags failure cases such as texture-less regions and motion blur.
- [supported] Training used OpenPano, 2.9k panoramas yielding 42k images, 49 epochs, batch size 24, and 100ms/image inference.
- [supported] GeoCalib predicts accurate Perspective Fields and discards low-confidence (inaccurate, red) regions (Fig. 5).
- [supported] Evaluated on 4 datasets (Stanford2D3D, TartanAir, MegaDepth, LaMAR), GeoCalib achieves the best accuracy: 0.40° roll, 83
- [supported] GeoCalib matches classical accuracy without the Manhattan-world assumption.
- [CRITICAL] On MegaDepth radial distortion, GeoCalib-pinhole achieves 25.92% error vs. 23.89% for DeepCalib, while GeoCalib trained 
  - category: reversed_result
- [supported] GeoCalib generalizes zero-shot to radial distortion via optimization.
- [CRITICAL] Compared to PerspectiveNet+ParamNet, improved architecture gives +1.2% AUC@1°, second-order optimization +4.5%, end-to-e
  - category: fabrication
- [supported] Uncertainties enable focusing on well-constrained regions.
- [CRITICAL] Fixing FoV reduces gravity error by 13.1% AUC@1° on TartanAir; fixing gravity reduces FoV error by 3.5% on MegaDepth (Ta
  - category: fabrication
- [CRITICAL] Joint multi-image optimization of shared intrinsics improves FoV accuracy by 8.2% with 5 images (Fig. 8).
  - category: fabrication
- [supported] Multi-image optimization improves gravity estimation even with no visual overlap.
- [supported] On InLoc visual localization, GeoCalib gravity yields 55.0% recall (0.5m, 10°) vs. 52.7% for UVP gravity (Table 4).
- [supported] Gravity uncertainty enables robust RANSAC scoring for localization.
- [CRITICAL] GeoCalib is more accurate than classical and deep methods, best in 8/12 metrics, robust to diverse scenes without a Manh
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
