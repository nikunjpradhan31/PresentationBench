# Evaluation Report — 21074_DECKBENCH

- paper_id: 21074
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:04:51.280826Z
- model: glm-5.3-flash | reference_hash: 92dbd73cbbb4
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.653 |
| Essential claim recall | 0.556 |
| Unweighted required coverage | 0.625 |
| EG (evidence grounding, gated) | 0.375 |
| SF (scientific faithfulness) | 0.812 |
| Critical errors | 4 |
| Depth fit | 0.835 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.959 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.909 |
| Redundancy ratio (5-gram overlap) | 0.002 |
| Information density | 0.531 |
| Words / slide | 63.727 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.750 |
| CA delta (deck - prior) | 0.708 |

- required claims: 20 | evidence claims: 11 | assertions: 24
- slides: 11 (max 25)
- target w/s: 120.0 | word_count: 701.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 1] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[3, 5] critical=False
- C03: verdict=partial score=0.5 depth=2 slides=[3, 4] critical=False
  - missing: Explicit statement that outcome depends on semantic similarity between X and OS
- C04: verdict=complete score=1.0 depth=2 slides=[3, 11] critical=False
- C05: verdict=complete score=1.0 depth=2 slides=[4, 6, 11] critical=False
- C06: verdict=partial score=0.5 depth=3 slides=[6] critical=False
  - missing: Encoder pretrained on X with small epochs, Feature normalization, U disjoint from X
- C07: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: k=100 in practice, Computational overhead reduction from O(|X||U|)
- C08: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: Budget size B, Round-by-round selection/removal mechanics
- C09: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C10: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: +2.7% large-scale OS baseline, +1.3% random sampling baseline, SimCLR/ResNet50/ImageNet-1k conditions
- C11: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: p=5% budget result, Per-dataset consistency across all 11 datasets
- C12: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Quantitative Table 2 results, Confirmation that both k settings outperform random sampling
- C13: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: Per-architecture linear evaluation results, Four-dataset coverage, SimCLR condition
- C14: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: BYOL, SwAV, DINO, MAE method results, Four-dataset consistency
- C15: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: MS COCO open-set, Explicit comparison baseline of pretraining without OS
- C16: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: WebVision result, Explicit comparison to curated ImageNet-1k accuracy, No-OS baseline quantification
- C17: verdict=complete score=1.0 depth=3 slides=[9] critical=False
- C18: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Birds case (k=1 sampling French horn/trombone), Pet top-20 all cat/dog breeds
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: OpenSemi comparison, WeblySup comparison, Fine-tuning protocol, Synergy-as-initialization results
- C20: verdict=partial score=0.5 depth=2 slides=[10] critical=True
  - missing: Semantic segmentation (IoU) results, Specific kNN settings (20-NN, 200-NN), Semi-supervised label fractions (10/20/50%), Birds kNN exception

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[7, 11]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C12: P=1.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[9]
- C13: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[10]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C16: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C18: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C19: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C20: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[10]

## Faithfulness diagnostics

- [supported] Fine-grained recognition has high annotation cost requiring expert knowledge (e.g., aircraft types, bird species) with l
- [supported] Fine-grained recognition requires versatile models for multiple downstream tasks (categories, bounding boxes, pixel-wise
- [supported] OpenSSL setup leverages unlabeled open-set (OS), a large-scale unlabeled dataset (e.g., web-crawled), during pretraining
- [supported] A critical issue is distribution mismatch between OS and X; SSL on OS may underperform X (Fig 2), e.g., aircraft classif
- [supported] Coreset selection samples a subset S ⊆ OS semantically similar to X
- [supported] Oracle experiment: manual selection from ImageNet improves performance with X + OS_oracle > X + OS > X + OS_rand
- [supported] OS has no label info, so unsupervised coreset sampling is needed
- [supported] OpenSSL objective pretrains with X ∪ S, where S ⊆ OS minimizes distance to X in latent space
- [supported] Key insight: distribution mismatch means OS alone may not help
- [supported] SimCore optimizes f(S) = sum over x in X of max over u in S of w(x,u), with w(x,u) = z_x^T z_u (cosine/dot similarity)
- [supported] Practical implementation replaces X with k-means centroids and uses iterative sampling with stopping criterion f̂(S_t*) 
- [supported] Evaluation spans 11 fine-grained datasets (Aircraft, Birds, Cars, etc.) and 7 open-sets (ImageNet-1k, Places365, etc.)
- [CRITICAL] SimCore outperforms all baselines: +10.5% avg. over X pretraining and +8.8% over random sampling at 1% budget
  - category: fabrication
- [supported] Adaptive coreset size matters per dataset
- [supported] Gains are consistent across open-sets (Fig 3): ImageNet-1k best for most datasets, Places365 optimal for Indoor, iNatura
- [partial] Uncurated open-sets work too: WebFG-496 (noisy) still improves performance and ALL (combined open-sets) achieves best re
  - category: scope_expansion
- [supported] Feature distribution (Fig 5): SimCore samples OS instances near X in latent space; distribution similarity confirms samp
- [supported] Coreset visualization (Fig 6): with k=100 samples are mostly relevant classes (e.g., dog breeds for Pet); with k=1 irrel
- [partial] kNN classification achieves best results across all datasets
  - category: scope_expansion
- [CRITICAL] Semi-supervised learning shows large margins (Aircraft +15.7%)
  - category: fabrication
- [CRITICAL] Object detection improves mAP (29.6 → 37.6)
  - category: fabrication
- [CRITICAL] Multi-attribute classification improves accuracy (e.g., 70.7 → 80.1)
  - category: fabrication
- [supported] Method works with diverse architectures (ResNet, ViT, EfficientNet)
- [supported] SimCore samples a semantic coreset from OS, adapts to distribution mismatch, and gives consistent gains across 11 datase

## Comprehension QA

- [question_only] Q01: grade=0.0 grounded=False
- [question_only] Q02: grade=0.0 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
