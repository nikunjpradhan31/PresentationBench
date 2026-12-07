# Evaluation Report — 21074_DECKBENCH

- paper_id: 21074
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:46:40.910174Z
- model: glm-5.3-flash | reference_hash: 92dbd73cbbb4
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.663 |
| Essential claim recall | 0.667 |
| Unweighted required coverage | 0.625 |
| EG (evidence grounding, gated) | 0.375 |
| SF (scientific faithfulness) | 0.812 |
| Critical errors | 4 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.955 |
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

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[3, 5] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3] critical=False
  - missing: 'Novel' framing not explicitly stated, but problem definition is fully conveyed
- C05: verdict=complete score=1.0 depth=2 slides=[4, 6, 9] critical=False
- C06: verdict=partial score=0.5 depth=3 slides=[6] critical=False
  - missing: Pretraining encoder on X with small epochs, Feature normalization detail, Explicit disjointness of OS and X
- C07: verdict=partial score=0.5 depth=2 slides=[6, 9] critical=False
  - missing: Computational complexity O(|X||U|) and scalability motivation
- C08: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: Round-by-round procedure, Budget size B, Addition to I and removal from U_t
- C09: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C10: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: +2.7% OS pretraining figure, +1.3% random sampling figure, SimCLR ResNet50 / ImageNet-1k / linear evaluation protocol conditions
- C11: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: p=5% budget results, Per-dataset comparison across all 11 datasets
- C12: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Table 2 quantitative results, Both k=1 and k=100 outperform random sampling
- C13: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: Per-architecture per-dataset linear evaluation results, ResNeXt50 / ResNet101 / EfficientNet-B0 specifics
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: BYOL/SwAV/DINO/MAE experiments, SSL-method-agnostic results
- C15: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: MS COCO open-set results, Specific target datasets (Pet, Birds, Action, Indoor)
- C16: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: WebVision results, Comparability to curated ImageNet-1k, Six target datasets
- C17: verdict=complete score=1.0 depth=2 slides=[9] critical=False
- C18: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Birds: only bird species in top-20, French horn/trombone k=1 examples
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: OpenSemi/WeblySup comparisons, SimCore-as-initialization synergy results, WebFG-496 fine-tuning setting
- C20: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: Semantic segmentation (IoU) results, Specific kNN settings (20-NN, 200-NN), Exceptions such as Birds kNN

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
