# Evaluation Report — 1041_DECKBENCH

- paper_id: 1041
- profile_id: UG10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:37:27.439541Z
- model: glm-5.3-flash | reference_hash: 4a7d9f1c2378
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.536 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.529 |
| EG (evidence grounding, gated) | 0.156 |
| SF (scientific faithfulness) | 0.900 |
| Critical errors | 3 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.250 |
| Audience adaptation | 0.812 |
| Budget compliance | 0.909 |
| Weighted claim efficiency (w/slide) | 2.045 |
| Redundancy ratio (5-gram overlap) | 0.017 |
| Information density | 0.361 |
| Words / slide | 54.182 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.042 |

- required claims: 17 | evidence claims: 6 | assertions: 30
- slides: 11 (max 10)
- target w/s: 150.0 | word_count: 596.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[2, 4] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[3, 4, 11] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 5] critical=False
  - missing: Explicit note that naive cross-attention on fixed grids loses fine detail
- C05: verdict=complete score=1.0 depth=2 slides=[3, 5] critical=False
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Sparse level, Grid level (UNO), k-NN interpolation connection
- C07: verdict=complete score=1.0 depth=2 slides=[5, 9] critical=False
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Assumption 1, Feldman-Hájek condition, covariance-space condition
- C09: verdict=missing score=0.0 depth=0 slides=[6] critical=False
  - missing: CLIP FID 8.38, ∞-Diff baseline 9.44, attribute control result
- C10: verdict=misrepresented score=0.0 depth=0 slides=[7] critical=True
  - missing: CLIP FID 2.63 vs 2.75, Crop FID 14.76 vs 11.30, no Crop FID shown at 4096
- C11: verdict=misrepresented score=0.0 depth=0 slides=[8, 7] critical=True
  - missing: CLIP FID 2.63→3.81, Crop FID 14.76→16.28
- C12: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: CLIP FID 3.74, SDXL 6.64, Graikos 7.43, SDXL Crop FID 6.98
- C13: verdict=missing score=0.0 depth=0 slides=[7] critical=False
  - missing: Graikos CLIP 6.86, Crop FID 48.65 vs 11.50/43.76, local detail comparison
- C16: verdict=partial score=0.5 depth=1 slides=[8, 7, 11] critical=True
  - missing: Patch-based 860M params, Patch-based batch 100/45hr at 1024, Patch-based batch 4/300hr at 4096
- C17: verdict=complete score=1.0 depth=1 slides=[8, 10] critical=False
  - missing: Explicit statement that SDXL/Graikos use pretrained models
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theorem 1, denoising objective form, A, e, λ_t
- C20: verdict=complete score=1.0 depth=1 slides=[2, 4] critical=False

## Evidence diagnostics

- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[6]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[7]
- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8]
- C12: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[8]
- C13: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[7]
- C16: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8, 11]

## Faithfulness diagnostics

- [supported] Current diffusion models are limited to fixed training resolutions
- [supported] Existing models cannot exceed 1024x1024 without fidelity loss (e.g., SDXL)
- [supported] Patch-based methods fail to capture long-range spatial relationships due to heavy reliance on local information
- [supported] No existing model enables controllable generation at 4096x4096
- [supported] Computational demands scale quadratically with resolution
- [supported] ∞-Brush is the first conditional diffusion model in function space
- [supported] ∞-Brush generates images at arbitrary resolutions up to 4096x4096
- [supported] Key innovation is a cross-attention neural operator enabling conditioning in infinite-dimensional space
- [supported] Training uses only 0.4% pixel subsets per image (65,536 pixels instead of 16 million for 4096x4096)
- [supported] Finite-dimensional models (SDXL, Matryoshka) are constrained to fixed resolution with quadratic computational cost
- [supported] Patch-based methods (MultiDiffusion, Graikos et al.) capture local details but lose global structure and lack conditioni
- [supported] Infinite-dimensional models (∞-Diff) enable arbitrary resolution but no conditional control
- [supported] Cross-attention operator replaces vanilla attention in function space with complexity O((N+ΣN_l)d²) vs O(N²d)
- [supported] Forward diffusion: Q(u_t|u_0) = N(u_t; √ᾱ_t A u_0, (1-ᾱ_t) A C A^T)
- [supported] Experiments use CelebA-HQ (1024x1024, 30k images with hair color conditioning), TCGA-BRCA (4096x4096, 57k histopathology
- [supported] Evaluation uses CLIP FID for global structure quality and Crop FID for local detail fidelity
- [supported] Baselines are SDXL, Graikos et al. (patch-based), and ∞-Diff
- [CRITICAL] On TCGA-BRCA 4096x4096, ∞-Brush achieves CLIP FID 3.81 vs 7.43 for patch-based methods
  - category: fabrication
- [supported] On NAIP 1024x1024, ∞-Brush achieves CLIP FID 6.32 vs 10.90 for SDXL
- [supported] SDXL is infeasible at 4096x4096 as it requires full-resolution training impossible on standard hardware
- [CRITICAL] Ablating the cross-attention operator increases CLIP FID by 1.5 and Crop FID by 5.2
  - category: fabrication
- [supported] On A100 GPU, ∞-Brush uses 450M params, batch size 20, 12 hr/epoch vs SDXL's 3.5B params, batch size 4, 140 hr/epoch
- [supported] ∞-Brush's Crop FID is higher than patch-based methods (17.87 vs 15.51) due to single global embedding vs 16 local condit
- [supported] ∞-Brush achieves consistent scalability across resolutions
- [supported] Fine details are slightly worse than patch-based methods
- [supported] ∞-Brush has a smaller parameter count (450M vs 860M for [10])
- [CRITICAL] : ∞-Brush enables 4096x4096 synthesis with 10x lower memory
  - category: unsupported_causality
- [supported] ∞-Brush's cross-attention operator has linear complexity vs quadratic for vanilla attention
- [supported] ∞-Brush maintains global structure while preserving details
- [supported] ∞-Brush training costs 12 hr/epoch vs 140 hr for SDXL at 1024x1024, with constant cost across resolutions

## Comprehension QA

- [question_only] Q01: grade=1.0 grounded=False
- [question_only] Q02: grade=1.0 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=1.0 grounded=False
- [question_only] Q06: grade=0.5 grounded=False
- [question_only] Q07: grade=0.5 grounded=False
- [question_only] Q08: grade=0.5 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
