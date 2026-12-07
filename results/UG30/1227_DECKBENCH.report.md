# Evaluation Report — 1227_DECKBENCH

- paper_id: 1227
- profile_id: UG30
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:15:48.661584Z
- model: glm-5.3-flash | reference_hash: 83728fe35181
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.633 |
| Essential claim recall | 0.364 |
| Unweighted required coverage | 0.632 |
| EG (evidence grounding, gated) | 0.529 |
| SF (scientific faithfulness) | 0.955 |
| Critical errors | 1 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.750 |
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

- required claims: 19 | evidence claims: 6 | assertions: 33
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 595.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: expensive volumetric rendering for some generalizable surface methods, scene editing unexplored
- C03: verdict=complete score=1.0 depth=1 slides=[3, 12] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 12] critical=False
- C05: verdict=complete score=1.0 depth=2 slides=[4] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C07: verdict=partial score=0.5 depth=2 slides=[5, 6] critical=False
  - missing: density modeled as function of SDF following NeuS, NeuS rendering formulation
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: photometric+depth loss combination, beta=1, N=4 views, resolution, rays, batch size
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: baseline Chamfer values, 3-view sparse-view condition
- C10: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: mean PSNR 26.32 dB, explicit novel view rendering context
- C11: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: volumetric rendering to derive final per-pixel prediction, explicit 'same RGB blending weights' statement
- C12: verdict=complete score=1.0 depth=1 slides=[4, 8] critical=False
- C13: verdict=misrepresented score=0.0 depth=2 slides=[8] critical=True
  - missing: ScanNet 61.11 vs 41.32, Replica labeling, edge/keypoint results
- C14: verdict=complete score=1.0 depth=2 slides=[9] critical=False
- C15: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: 1-min +2.75 / 2-min +3.36 split (slide says 3-min), 22.96 PSNR without finetuning, 40.82 FPS feature-extraction caveat
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: absolute mIoU/accuracy values, zero-shot 61.11 / 69.17 figures, non-overlapping test scenes qualification
- C17: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: original-image conditioning for fidelity, reconstruction conditioning on nearby source views
- C18: verdict=complete score=1.0 depth=1 slides=[12] critical=False
- C19: verdict=missing score=0.0 depth=1 slides=[7] critical=False
  - missing: NeRF-Synthetic/NSVF-Synthetic evaluation, domain shift setting, attribution to geometry/appearance decoupling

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
- [supported] Zero-shot scene understanding is unexplored in NeRFs
- [supported] Foundation model principles can enable general-purpose NeRFs
- [supported] Omni-Recon targets three capabilities: generalizable 3D reconstruction, zero-shot multitask scene understanding, and ada
- [supported] Image-based rendering lifts 2D features to 3D via accurate geometry/appearance estimation
- [supported] Omni-Recon uses two decoupled branches: a complex transformer branch for geometry (SDF prediction) with progressive fusi
- [supported] Omni-Recon enables real-time rendering after mesh baking
- [supported] Blending weights are reusable across diverse tasks
- [supported] A CNN encoder extracts features from N source views and a 3D feature volume V of shape M×M×M×C aggregates geometry
- [supported] Sampled 3D points are projected to source views to predict blending weights {ω_i} for color composition, with color ĉ = 
- [supported] Geometry branch uses progressive feature fusion across B=2 blocks
- [supported] Geometry transformer uses cross-attention across sampled points to model occlusion effects along rays
- [supported] Appearance transformer uses subtraction attention for geometric reasoning, integrating appearance features with occlusio
- [supported] Occlusion transformer uses self-attention for explicit occlusion modeling; output is per-point SDF prediction for volume
- [supported] On the DTU dataset (15 test scenes), Omni-Recon achieves SOTA Chamfer distance (1.13 mean, best in 10/15 scenes)
- [supported] Omni-Recon achieves 0.73 PSNR improvement over ReTR and 1.74 over VolRecon on DTU
- [partial] Omni-Recon shows superior mesh quality with smooth surfaces and fewer holes on DTU
  - category: scope_expansion
- [supported] The predict-then-blend strategy repurposes blending weights to blend 2D monocular predictions (p̂ = Σ ω_i p_i) for zero-
- [supported] On Replica/ScanNet, predict-then-blend achieves 19.79% higher mIoU than render-then-predict
- [CRITICAL] On ScanNet semantic segmentation, predict-then-blend achieves 32.11 mIoU vs. 15.64 for the baseline
  - category: scope_expansion
- [supported] Predict-then-blend avoids noisy inputs from rendering errors
- [supported] The real-time rendering pipeline bakes the geometry branch into a mesh via TSDF fusion, uses the appearance branch as a 
- [supported] The pipeline achieves 71.3 FPS, a 2458× speedup over baselines
- [supported] 10-second finetuning matches ReTR quality; 3-minute finetuning achieves +3.36 PSNR over ReTR
- [supported] PET adds low-rank adapters to transformer layers, keeping the backbone frozen and tuning only adapters
- [supported] With PET on ScanNet, Omni-Recon achieves +5.20% mIoU over SRay (SOTA generalizable semantic segmentation) and +7.34% acc
- [supported] Omni-Recon adapts to new tasks with minimal parameters
- [supported] Text-guided scene editing iteratively edits source views with InstructPix2Pix, reconstructs them for 3D consistency, and
- [supported] The iterative editing pipeline resolves inconsistent edits from 2D diffusion models
- [supported] Omni-Recon achieves SOTA generalizable 3D reconstruction, zero-shot multitask scene understanding, and rapid adaptation 
- [supported] The key innovation of Omni-Recon is an image-based rendering pipeline that lifts 2D features to 3D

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
