# Evaluation Report — 1349_WHtPdnV_DECKBENCH

- paper_id: 1349_WHtPdnV
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:38:55.590460Z
- model: glm-5.3-flash | reference_hash: 27497237f640
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.705 |
| Essential claim recall | 0.625 |
| Unweighted required coverage | 0.694 |
| EG (evidence grounding, gated) | 0.647 |
| SF (scientific faithfulness) | 0.922 |
| Critical errors | 2 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 0.625 |
| Weighted claim efficiency (w/slide) | 1.938 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.317 |
| Words / slide | 47.500 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.682 |
| CA delta (deck - prior) | 0.091 |

- required claims: 18 | evidence claims: 7 | assertions: 45
- slides: 16 (max 10)
- target w/s: 150.0 | word_count: 760.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 3, 16] critical=False
- C02: verdict=partial score=0.5 depth=2 slides=[2, 5] critical=False
  - missing: poor generalization of learned approaches
- C03: verdict=complete score=1.0 depth=1 slides=[3, 6, 8, 16] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C05: verdict=complete score=1.0 depth=3 slides=[6, 7, 9] critical=False
- C06: verdict=partial score=0.5 depth=2 slides=[6, 7] critical=False
  - missing: implicit / not directly supervised learning, role in helping optimization converge
- C07: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=2 slides=[8] critical=False
- C09: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: train/val/test split, 16 images per panorama sampling detail
- C11: verdict=complete score=1.0 depth=3 slides=[3, 11, 16] critical=False
  - missing: explicit exception for finest FoV thresholds on TartanAir/Stanford2D3D (only implied by 8/12)
- C12: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: 'first deep method' novelty claim
- C13: verdict=misrepresented score=0.0 depth=2 slides=[9, 12] critical=True
  - missing: FoV error 4.55°/4.38°, k1 error 0.07/0.06, recall numbers 37.10/40.28, GT focal length qualification
- C14: verdict=complete score=1.0 depth=3 slides=[9, 14] critical=False
- C15: verdict=partial score=0.5 depth=2 slides=[14] critical=False
  - missing: averaging baseline, monotonic increase with number of images
- C16: verdict=partial score=0.5 depth=2 slides=[15] critical=False
  - missing: no-gravity baseline result, soft-prior framing, DUC1/DUC2 scenes
- C17: verdict=partial score=0.5 depth=2 slides=[13] critical=False
  - missing: OpenPano dataset ablation component, in-domain vs cross-domain distinction
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: FoV less accurate than gravity, latitude constraint explanation
- C20: verdict=complete score=1.0 depth=1 slides=[9, 14, 16] critical=False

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
- [supported] Single or crowd-sourced images lack multi-view calibration cues
- [supported] Classical calibration methods fail without lines, e.g., in natural scenes
- [supported] Deep networks lack geometric constraints, leading to lower calibration accuracy
- [partial] UVP achieves 0.52° roll accuracy but fails in non-Manhattan scenes and catastrophically fails without lines
  - category: omitted_qualifier
- [supported] ParamNet achieves 2.52° roll error, less accurate than classical but robust in diverse scenes
- [supported] GeoCalib bridges the gap by learning visual cues combined with geometric optimization
- [supported] Classical VP methods include unconstrained RANSAC-based and Manhattan-world (3 orthogonal VPs) approaches
- [supported] The vertical vanishing point approximates the gravity direction
- [supported] Classical geometric methods require man-made structures and fail in natural scenes
- [supported] Direct deep methods regress parameters like focal length and horizon and lack geometric constraints, giving low accuracy
- [supported] Indirect deep methods predict cues (lines, normals) then regress parameters, requiring large training data and remaining
- [supported] Deep networks lack geometric understanding and relearn projective geometry per task
- [supported] GeoCalib predicts a Perspective Field: pixel-wise up-vectors, latitudes, and confidence maps
- [supported] GeoCalib fits camera parameters with Levenberg-Marquardt minimizing a confidence-weighted energy over up-vectors and sin
- [supported] The up-vector is proportional to the gradient of the projection onto gravity: u_p ∝ -∇π(P)·g
- [supported] Latitude is the angle from the horizontal plane, φ_p = arcsin(nᵀg/||n||₂)
- [supported] Learned confidence ignores texture-less regions such as the floor, with high confidence near vertical lines (Fig. 3)
- [supported] Gravity is parametrized on S² and focal length via log f in the LM optimization
- [supported] LM update uses δ = -(H + λ diag(H))⁻¹ Jᵀ W r
- [supported] Initialization is trivial: g = [0,1,0]ᵀ and f = 0.7 max(W,H)
- [supported] Training is end-to-end via differentiability of LM using implicit derivatives, with a loss on parameter and up-vector er
- [supported] GeoCalib trained on pinhole can optimize radial distortion, achieving 28.36% pixel distortion error vs 25.92% for GeoCal
- [supported] Fixing the FoV (partial calibration) reduces gravity error by 13.1% AUC@1° (Table 3)
- [supported] GeoCalib's uncertainty estimates flag failure cases such as texture-less regions and motion blur
- [supported] Training used OpenPano, 2.9k panoramas yielding 42k images
- [supported] Training ran 49 epochs with batch size 24; inference takes 100 ms per image
- [supported] GeoCalib predicts accurate Perspective Fields and discards low-confidence (red/inaccurate) regions (Fig. 5)
- [supported] Benchmarks were run on Stanford2D3D, TartanAir, MegaDepth, and LaMAR
- [supported] GeoCalib* achieves best accuracy: 0.40° roll and 83.1% AUC@1°, outperforming UVP and ParamNet
- [supported] GeoCalib matches classical accuracy without a Manhattan-world assumption
- [supported] On MegaDepth radial distortion, GeoCalib-pinhole achieves 25.92% error vs 23.89% for DeepCalib*
- [supported] GeoCalib* (trained on distorted data) achieves best 28.36% distortion error
- [supported] GeoCalib generalizes zero-shot to radial distortion via optimization
- [partial] Compared to PerspectiveNet+ParamNet: improved architecture gives +1.2% AUC@1°, second-order optimization +4.5%, end-to-e
  - category: unsupported_causality
- [supported] Uncertainties enable focus on well-constrained regions
- [CRITICAL] Fixing gravity reduces FoV error by 3.5% on MegaDepth (Table 3)
  - category: unsupported_causality
- [partial] Joint multi-image optimization of shared intrinsics improves FoV accuracy by 8.2% with 5 images (Fig. 8)
  - category: unsupported_causality
- [supported] Multi-image optimization improves gravity estimation even without visual overlap
- [supported] On InLoc, GeoCalib gravity yields 55.0% recall (0.5m, 10°) vs 52.7% for UVP gravity in gravity-aided pose estimation (Ta
- [supported] Gravity uncertainty enables robust RANSAC scoring in visual localization
- [CRITICAL] GeoCalib is best in 8/12 metrics among classical and deep methods
  - category: unsupported_causality
- [supported] GeoCalib is robust to diverse scenes without a Manhattan-world assumption
- [supported] GeoCalib supports arbitrary distortion, partial calibration, and uncertainty estimation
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
