# Evaluation Report — 1227_DECKBENCH

- paper_id: 1227
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:19:02.709351Z
- model: glm-5.3-flash | reference_hash: 83728fe35181
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.694 |
| Essential claim recall | 0.364 |
| Unweighted required coverage | 0.711 |
| EG (evidence grounding, gated) | 0.529 |
| SF (scientific faithfulness) | 0.948 |
| Critical errors | 2 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.833 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.331 |
| Words / slide | 49.583 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.800 |
| CA (comprehension answerability) | 0.600 |
| CA delta (deck - prior) | 0.600 |

- required claims: 19 | evidence claims: 6 | assertions: 29
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 595.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2] critical=False
  - missing: tedious training/trial-and-error framing only implied
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: generalizable surface reconstruction requiring volumetric rendering, editing unexplored
- C03: verdict=complete score=1.0 depth=1 slides=[3, 12] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3] critical=False
  - missing: 'extending 2D tasks to 3D in generalizable manner' only implicit
- C05: verdict=complete score=1.0 depth=2 slides=[4] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[6] critical=False
  - missing: explicit K sampled points along a ray not stated
- C07: verdict=partial score=0.5 depth=2 slides=[5, 6] critical=False
  - missing: NeuS density formulation
- C08: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: Lrgb/Ldepth objective, beta=1, N=4 views, 640x512, 1024 rays, batch size 2, DTU training details
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: 3 input views, ReTR 1.17, VolRecon 1.38
- C10: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: mean PSNR 26.32, ReTR 25.59, VolRecon 24.58, explicit novel-view rendering context
- C11: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: volumetric rendering of point properties into final prediction
- C12: verdict=complete score=1.0 depth=1 slides=[4, 8] critical=False
  - missing: appearance-similarity reasoning not shown
- C13: verdict=misrepresented score=0.0 depth=2 slides=[8] critical=True
  - missing: Replica/ScanNet attribution corrected, 61.11 vs 41.32, edge and keypoint detection results
- C14: verdict=complete score=1.0 depth=2 slides=[9] critical=False
  - missing: differentiable rendering only implicit
- C15: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: PSNR 22.96 no-finetune, 1-minute +2.75 result, 40.82 FPS throughput qualification
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: absolute mIoU/accuracy values, zero-shot 61.11 mIoU and 69.17 avg acc
- C17: verdict=complete score=1.0 depth=2 slides=[11] critical=False
  - missing: conditioning on nearby views detail only implicit
- C18: verdict=complete score=1.0 depth=1 slides=[12] critical=False
  - missing: 'underestimated by prior studies' framing not shown
- C19: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: NeRF-Synthetic/NSVF evaluation, full-view setting, baseline comparison on synthetic scenes, decoupling attribution

## Evidence diagnostics

- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C13: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[9]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C19: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Current NeRF pipelines require per-task training for diverse 3D applications.
- [supported] Per-scene optimization prevents generalization in NeRFs.
- [supported] Generalizable NeRFs lack real-time rendering capability.
- [supported] Zero-shot scene understanding is unexplored in NeRFs.
- [supported] General-purpose NeRFs require three capabilities: generalizable 3D reconstruction, zero-shot multitask scene understandi
- [supported] Image-based rendering lifts 2D features to 3D via accurate geometry/appearance estimation.
- [supported] Omni-Recon uses a complex transformer branch for geometry estimation (SDF prediction) with progressive fusion of geometr
- [supported] Omni-Recon uses a lightweight branch to predict appearance blending weights.
- [supported] Blending weights are reusable across diverse tasks, enabling real-time rendering after mesh baking.
- [supported] A CNN encoder extracts features from N source views and a 3D feature volume of shape M×M×M×C aggregates geometry.
- [supported] Sampled 3D points are projected to source views to predict blending weights for color composition via a weighted sum of 
- [supported] The geometry branch uses progressive feature fusion across B=2 blocks with a geometry transformer using cross-attention 
- [supported] An appearance transformer uses subtraction attention to integrate appearance features with occlusion awareness.
- [supported] An occlusion transformer uses self-attention for explicit occlusion modeling, outputting per-point SDF predictions for v
- [supported] On the DTU dataset (15 test scenes), Omni-Recon achieves SOTA Chamfer distance of 1.13 mean, best in 10/15 scenes.
- [supported] Omni-Recon achieves superior mesh quality with smooth surfaces and fewer holes.
- [supported] Omni-Recon achieves a 0.73 PSNR improvement over ReTR and 1.74 over VolRecon.
- [supported] A predict-then-blend strategy repurposes blending weights to blend 2D monocular predictions for scene properties.
- [CRITICAL] On Replica/ScanNet, predict-then-blend achieves 19.79% higher mIoU than render-then-predict.
  - category: scope_expansion
- [CRITICAL] On ScanNet semantic segmentation, predict-then-blend achieves 32.11 mIoU versus 15.64 for the baseline.
  - category: wrong_comparator
- [supported] Predict-then-blend avoids noisy inputs from rendering errors.
- [supported] The real-time rendering pipeline bakes the geometry branch into a mesh via TSDF fusion, uses the appearance branch as a 
- [supported] The real-time rendering pipeline achieves 71.3 FPS, a 2458× speedup over baselines.
- [supported] 10-second finetuning matches ReTR quality; 3-minute finetuning achieves +3.36 PSNR over ReTR.
- [supported] Parameter-efficient tuning adds low-rank adapters to transformer layers while keeping the backbone frozen.
- [supported] With PET on ScanNet, Omni-Recon achieves +5.20% mIoU over SRay (SOTA generalizable semantic segmentation) and +7.34% acc
- [supported] Omni-Recon adapts to new tasks with minimal parameters.
- [supported] Text-guided scene editing iteratively edits source views with InstructPix2Pix and reconstructs them to ensure 3D consist
- [supported] The iterative editing pipeline resolves inconsistent edits from 2D diffusion models.

## Comprehension QA

- [question_only] Q01: grade=0.0 grounded=False
- [question_only] Q02: grade=0.0 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [deck] Q01: grade=1.0 grounded=True
- [deck] Q02: grade=0.5 grounded=True
