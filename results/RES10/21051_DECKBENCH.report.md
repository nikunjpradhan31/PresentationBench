# Evaluation Report — 21051_DECKBENCH

- paper_id: 21051
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:39:48.094815Z
- model: glm-5.3-flash | reference_hash: d8d424a4b11b
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.432 |
| Essential claim recall | 0.091 |
| Unweighted required coverage | 0.382 |
| EG (evidence grounding, gated) | 0.400 |
| SF (scientific faithfulness) | 0.891 |
| Critical errors | 0 |
| Depth fit | 0.836 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.959 |
| Budget compliance | 0.909 |
| Weighted claim efficiency (w/slide) | 1.727 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.374 |
| Words / slide | 56.091 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.542 |
| CA delta (deck - prior) | 0.292 |

- required claims: 17 | evidence claims: 6 | assertions: 23
- slides: 11 (max 10)
- target w/s: 150.0 | word_count: 617.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 4] critical=False
  - missing: The 'most' (not all) qualifier is slightly stronger on the slide ('existing HMR methods'), but this is a harmless compression at depth 2.
- C02: verdict=partial score=0.5 depth=2 slides=[2, 3] critical=False
  - missing: Explicit 'no prior studies' / first-to-propose novelty claim with the knowledge qualifier.
- C03: verdict=partial score=0.5 depth=2 slides=[3] critical=False
  - missing: The stated assumption that arbitrary-view training improves canonical-direction performance.
- C04: verdict=partial score=0.5 depth=2 slides=[3, 7] critical=False
  - missing: Geometric guidance branch., Explicit 'novel' framing of the components.
- C05: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: zfg dimension = 2048., Encoder truncation before global average pooling.
- C06: verdict=partial score=0.5 depth=2 slides=[6, 7] critical=False
  - missing: Depthwise-convolution aggregation layer., Test-time fixation of viewing direction (canonical, elevation 0).
- C07: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Conditioning on 3D-label availability., Sampling distribution U[0, 2π]., Shape parameters not rotated., Specifics (3D joints, silhouette, global orientation).
- C08: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Only global orientation of pose is modified by the rotation amount.
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Entire geometric guidance branch description.
- C10: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: Elevation fixed to 0°., Azimuth-only camera pose control., Reason: ambiguity occurs in horizontal direction.
- C11: verdict=partial score=0.5 depth=2 slides=[8, 9] critical=True
  - missing: PVE = 96.4 mm appears as 87.1 on slide 9 (conflicting value)., 'Trained without 3DPW' qualification., Per-metric improvements over PARE (1.1 / 2.5 / 3.3 mm).
- C12: verdict=partial score=0.5 depth=2 slides=[9] critical=True
  - missing: MPJPE 74.3 and PA-MPJPE 45.4 for the with-3DPW configuration., Explicit statement that this row is the 3DPW-trained variant.
- C13: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Same-training-datasets qualification for fair comparison.
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Qualitative unseen-view mesh/silhouette results at 0/90/180/270°.
- C15: verdict=misrepresented score=0.0 depth=2 slides=[11] critical=True
  - missing: ESV=0.0844 (Lreg), 0.0774 (Lreg+Limag)., Correct final ESV value consistent with the slide (0.0361 vs 0.0561 discrepancy).
- C16: verdict=missing score=0.0 depth=0 slides=[10] critical=False
  - missing: All ablation metric values., Full model with D(·) row., Baseline equivalence in architecture/parameters.
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Future-work statement on volume density modeling for occlusion robustness.

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 9]
- C12: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[9]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C14: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[3, 7]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[11]
- C16: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[10]

## Faithfulness diagnostics

- [supported] Humans infer 3D pose and shape robustly from a single image
- [supported] Existing HMR methods only consider the image's viewing direction and lack spatial prior knowledge about human appearance
- [supported] Existing HMR methods suffer from inherent ambiguity (depth, occlusion)
- [supported] ImpHMR implicitly imagines the human in 3D space via Neural Feature Fields and leverages consistency with pose/shape fro
- [supported] Feature fields are generated by a CNN-based image encoder and volume-rendered into feature maps for arbitrary viewing di
- [supported] Optimization-based HMR fits parametric models (e.g. SMPL) to minimize projection errors and is sensitive to initializati
- [supported] Regression-based approaches directly regress SMPL parameters from RGB images and are the current state-of-the-art but st
- [supported] Neural Feature Fields map 3D point x and ray direction r to a feature vector f and volume density σ
- [supported] Neural Feature Fields are more expressive for human appearance across views and provide better spatial prior knowledge t
- [supported] A ResNet-50 CNN encoder processes the input image with foreground attention to extract human-related features
- [supported] An MLP conditioned on a latent vector expresses the human in 3D space, and volume rendering via sampled points and numer
- [supported] Canonical view regression loss supervises inference from the canonical viewing direction by regressing 2D/3D keypoints a
- [supported] Arbitrary view imagination loss requires predictions from arbitrary directions to equal rotated ground-truth, disentangl
- [supported] Appearance consistency loss is self-supervised, enforcing consistent SMPL parameters from different directions using onl
- [partial] ImpHMR was evaluated on 3DPW, LSP, COCO, and 3DPW-OCC using MPJPE, PA-MPJPE, PVE
  - category: omitted_qualifier
- [partial] ImpHMR outperforms SOTA methods across all metrics, with 8.1% improvement in PA-MPJPE over HMR-EFT, 4.8% improvement in 
  - category: wrong_comparator
- [partial] On 3DPW, ImpHMR achieves 81.8 MPJPE, 49.8 PA-MPJPE, 87.1 PVE, best across all metrics
  - category: fabrication
- [supported] On 3DPW-OCC, ImpHMR outperforms occlusion-specific methods by a large margin with 86.5 MPJPE, 54.4 PA-MPJPE, 104.7 PVE
- [supported] Adding the Arbitrary View Imagination Loss improves performance and the Appearance Consistency Loss further enhances res
- [supported] Depth-wise convolution with foreground attention yields the best results, outperforming GAP and Convolution aggregation 
- [partial] Neural Feature Fields (implicit) outperform voxel-based (explicit) representations for human mesh recovery
  - category: omitted_qualifier
- [supported] Entanglement between Shape and Viewing Direction (ESV) measures the degree of shape variation across viewing directions,
- [partial] ImpHMR (Lreg+Limag+Lcons) achieves the lowest ESV of 0.0361, confirming successful disentanglement of body shape and vie
  - category: wrong_comparator

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.5 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.5 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
