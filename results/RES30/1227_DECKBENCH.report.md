# Evaluation Report — 1227_DECKBENCH

- paper_id: 1227
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:35:27.791253Z
- model: glm-5.3-flash | reference_hash: 83728fe35181
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.633 |
| Essential claim recall | 0.364 |
| Unweighted required coverage | 0.632 |
| EG (evidence grounding, gated) | 0.529 |
| SF (scientific faithfulness) | 0.973 |
| Critical errors | 1 |
| Depth fit | 0.804 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.951 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.583 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.413 |
| Words / slide | 49.583 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.800 |
| CA (comprehension answerability) | 0.600 |
| CA delta (deck - prior) | 0.600 |

- required claims: 19 | evidence claims: 6 | assertions: 37
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 595.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: volumetric rendering expense of generalizable surface reconstruction, scene editing unexplored
- C03: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3] critical=False
  - missing: explicit 'generalizable manner' phrasing
- C05: verdict=complete score=1.0 depth=2 slides=[4] critical=False
- C06: verdict=complete score=1.0 depth=4 slides=[6] critical=False
- C07: verdict=partial score=0.5 depth=3 slides=[5, 6] critical=False
  - missing: NeuS density formulation, NeuS volumetric rendering
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: losses and objective, beta=1, all training hyperparameters
- C09: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: baseline Chamfer values 1.17 and 1.38
- C10: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: absolute PSNR values 26.32/25.59/24.58
- C11: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: volumetric rendering for final prediction, explicit reuse of same RGB blending weights, pretrained monocular models generating predictions per source view
- C12: verdict=partial score=0.5 depth=2 slides=[4, 8] critical=False
  - missing: hypothesis rationale linking appearance similarity to shared scene properties
- C13: verdict=misrepresented score=0.0 depth=2 slides=[8] critical=True
  - missing: ScanNet 61.11 vs 41.32, Replica label for 32.11 vs 15.64, edge/keypoint detection errors
- C14: verdict=complete score=1.0 depth=3 slides=[9] critical=False
  - missing: explicit 'differentiable rendering' phrasing
- C15: verdict=partial score=0.5 depth=2 slides=[9] critical=True
  - missing: 22.96 PSNR without finetuning, 1-minute +2.75 result, baseline FPS values, feature extraction latency qualification
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: absolute mIoU/Acc values, zero-shot baseline numbers
- C17: verdict=complete score=1.0 depth=3 slides=[11] critical=False
  - missing: conditioning on nearby source views, original image guidance for fidelity
- C18: verdict=complete score=1.0 depth=2 slides=[12] critical=False
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: NeRF-Synthetic/NSVF-Synthetic results, full-view setting, mesh quality comparison vs baselines

## Evidence diagnostics

- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C13: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[9]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C19: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Current NeRF pipelines require per-task training for diverse 3D applications
- [supported] Per-scene optimization prevents generalization
- [supported] Generalizable NeRFs lack real-time rendering capability
- [supported] Zero-shot scene understanding is unexplored
- [supported] Foundation model principles can enable general-purpose NeRFs
- [supported] General-purpose NeRFs need generalizable 3D reconstruction, zero-shot multitask scene understanding, and adaptability to
- [supported] Image-based rendering lifts 2D features to 3D via accurate geometry/appearance estimation
- [supported] Omni-Recon has two decoupled branches: a complex transformer branch for geometry estimation (SDF prediction) with progre
- [supported] Omni-Recon enables real-time rendering after mesh baking
- [supported] Blending weights are reusable across diverse tasks
- [supported] A CNN encoder extracts features from N source views and a 3D feature volume V of size M×M×M×C aggregates geometry
- [supported] Sampled 3D points are projected to source views and blending weights are predicted for color composition
- [supported] Color is composed as a weighted sum of source view colors
- [supported] Progressive feature fusion occurs across B=2 blocks
- [supported] A geometry transformer with cross-attention across sampled points models occlusion effects along rays
- [supported] An appearance transformer uses subtraction attention for geometric reasoning and integrates appearance features with occ
- [supported] An occlusion transformer uses self-attention for explicit occlusion modeling
- [supported] The geometry branch outputs per-point SDF prediction for volumetric rendering
- [supported] On DTU (15 test scenes), Omni-Recon achieves SOTA Chamfer distance of 1.13 mean and is best in 10/15 scenes
- [supported] Omni-Recon achieves superior mesh quality with smooth surfaces and fewer holes
- [supported] Omni-Recon achieves 0.73 PSNR improvement over ReTR and 1.74 over VolRecon
- [supported] The predict-then-blend strategy repurposes blending weights to blend 2D monocular predictions for scene properties
- [supported] On Replica/ScanNet, predict-then-blend achieves 19.79% higher mIoU than render-then-predict
- [CRITICAL] Omni-Recon achieves 32.11 mIoU (vs. 15.64 baseline) on ScanNet semantic segmentation
  - category: scope_expansion
- [supported] Predict-then-blend avoids noisy inputs from rendering errors
- [supported] The real-time rendering pipeline bakes the geometry branch into a mesh via TSDF fusion, uses the appearance branch as a 
- [supported] Omni-Recon achieves 71.3 FPS rendering, a 2458× speedup over baselines
- [supported] 10-second finetuning matches ReTR quality; 3-minute finetuning achieves +3.36 PSNR over ReTR
- [supported] Omni-Recon provides instant reconstruction plus real-time rendering
- [supported] Parameter-efficient tuning adds low-rank adapters to transformer layers while keeping the backbone frozen
- [supported] On ScanNet, PET achieves +5.20% mIoU over SRay (SOTA generalizable semantic segmentation) and +7.34% accuracy improvemen
- [supported] Omni-Recon with PET handles hard cases (visualized in Fig. 4)
- [supported] Omni-Recon adapts to new tasks with minimal parameters
- [supported] Text-guided editing iteratively edits source views with InstructPix2Pix, reconstructs them for 3D consistency, and repea
- [supported] The iterative editing pipeline resolves inconsistent edits from 2D diffusion models
- [supported] Omni-Recon achieves SOTA generalizable 3D reconstruction, zero-shot multitask scene understanding, and rapid adaptation 
- [supported] The image-based rendering pipeline lifting 2D features to 3D unlocks broad applicability of image-based rendering in 3D 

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
