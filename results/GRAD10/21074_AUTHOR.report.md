# Evaluation Report — 21074_AUTHOR

- paper_id: 21074
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:40:36.251892Z
- model: glm-5.3-flash | reference_hash: 92dbd73cbbb4
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.439 |
| Essential claim recall | 0.333 |
| Unweighted required coverage | 0.425 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.897 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 0.957 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.963 |
| Budget compliance | 0.435 |
| Weighted claim efficiency (w/slide) | 0.935 |
| Redundancy ratio (5-gram overlap) | 0.208 |
| Information density | 0.157 |
| Words / slide | 23.522 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 0.900 |
| CA (comprehension answerability) | 0.458 |
| CA delta (deck - prior) | 0.417 |

- required claims: 20 | evidence claims: 11 | assertions: 20
- slides: 23 (max 10)
- target w/s: 150.0 | word_count: 541.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 3] critical=False
  - missing: reliance on expert knowledge for annotation
- C02: verdict=complete score=1.0 depth=1 slides=[5] critical=False
- C03: verdict=complete score=1.0 depth=1 slides=[5, 13] critical=False
- C04: verdict=complete score=1.0 depth=1 slides=[4, 6] critical=False
- C05: verdict=partial score=0.5 depth=1 slides=[4, 5, 7] critical=False
  - missing: explicit semantic-similarity selection criterion
- C06: verdict=missing score=0.0 depth=1 slides=[9, 10, 11] critical=False
  - missing: exact objective f(S), inner-product similarity on normalized features, encoder pretrained on X with small epochs, disjointness of U and X
- C07: verdict=missing score=0.0 depth=1 slides=[19] critical=False
  - missing: k-means on target dataset, k=100, computational complexity O(|X||U|)
- C08: verdict=partial score=0.5 depth=1 slides=[12] critical=False
  - missing: round-wise objective maximization over U_t, budget size B
- C09: verdict=partial score=0.5 depth=1 slides=[15] critical=False
  - missing: similarity-ratio formula, threshold 0.95
- C10: verdict=missing score=0.0 depth=1 slides=[15] critical=True
  - missing: +10.5% average gain, comparison gains for OS and 1% random, experimental conditions
- C11: verdict=missing score=0.0 depth=1 slides=[14] critical=True
  - missing: budgets 1% and 5%, per-dataset or aggregate accuracy evidence, ImageNet-1k as open-set
- C12: verdict=missing score=0.0 depth=1 slides=[19] critical=True
  - missing: accuracy comparison k=1 vs k=100, Table 2 evidence
- C13: verdict=partial score=0.5 depth=1 slides=[16] critical=False
  - missing: specific architecture names, dataset names, quantitative evidence
- C14: verdict=partial score=0.5 depth=1 slides=[16] critical=False
  - missing: specific SSL method names, quantitative evidence, dataset list
- C15: verdict=partial score=0.5 depth=1 slides=[17] critical=False
  - missing: specific open-set names, relevance-dependent magnitude qualification, quantitative evidence
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: uncurated open-sets (ALL, WebVision, WebFG-496), comparability with ImageNet-1k, quantitative evidence
- C17: verdict=partial score=0.5 depth=1 slides=[18] critical=False
  - missing: latent-space embedding proximity, distribution-similarity conclusion
- C18: verdict=partial score=0.5 depth=1 slides=[19] critical=False
  - missing: Pet/Birds class-level details, irrelevant samples under k=1
- C19: verdict=partial score=0.5 depth=1 slides=[21, 22] critical=False
  - missing: named baselines, WebFG-496 open-set, dataset names, quantitative evidence
- C20: verdict=partial score=0.5 depth=1 slides=[2, 20] critical=False
  - missing: specific task settings and metrics, exceptions such as Birds kNN, quantitative evidence

## Evidence diagnostics

- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[13, 14, 15]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[14, 15]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[19]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[16]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[16]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[17]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[21]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C18: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[18, 19]
- C19: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[21, 22]
- C20: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[20]

## Faithfulness diagnostics

- [supported] Self-Supervised Learning (SSL) is a promising approach for fine-grained tasks such as object detection, semantic segment
- [supported] An Open-Set can be assumed to build a versatile model for fine-grained datasets.
- [supported] The paper proposes a novel and simple coreset sampling algorithm, SimCore.
- [supported] Addressing the distribution mismatch between the fine-grained dataset and open-set is a critical issue.
- [supported] SSL on the open-set (OS) does not always outperform SSL on the target dataset (X).
- [supported] Selecting relevant class samples (OS_relevant) shows significant performance gains.
- [supported] A realistic OpenSSL task is proposed, where sampling the coreset is important for SSL performance.
- [supported] SimCore finds a subset S that maximizes Eq. 2.
- [supported] SimCore samples a coreset iteratively.
- [supported] Across 11 fine-grained datasets, using an open-set does not always improve linear evaluation performance.
- [supported] SimCore with certain sampling ratios showed performance gains in linear evaluation.
- [supported] With a stopping criterion, SimCore automatically samples an enough amount of coreset.
- [supported] SimCore is robust to various architectures and SSL methods.
- [supported] With curated open-sets, SimCore can sample relevant coresets.
- [supported] Selected samples of Places365 (top) and iNaturalist coreset (bottom) were visualized.
- [supported] SimCore with larger k centroids can sample samples of similar classes.
- [supported] SimCore outperforms baselines on various downstream tasks.
- [supported] The OpenSSL framework is compared to two different frameworks that utilize unlabeled or noisy-labeled open-sets.
- [supported] When the SimCore model is simply fine-tuned on each target, it outperforms the other frameworks.
- [supported] SimCore can synergize with both frameworks, serving as an effective initialization.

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
