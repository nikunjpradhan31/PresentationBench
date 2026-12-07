# Evaluation Report — 20941_8wm5267_DECKBENCH

- paper_id: 20941_8wm5267
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:39:22.046347Z
- model: glm-5.3-flash | reference_hash: 5dd1a7fe1516
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.738 |
| Essential claim recall | 0.875 |
| Unweighted required coverage | 0.688 |
| EG (evidence grounding, gated) | 0.474 |
| SF (scientific faithfulness) | 0.963 |
| Critical errors | 2 |
| Depth fit | 0.985 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.996 |
| Budget compliance | 0.909 |
| Weighted claim efficiency (w/slide) | 2.682 |
| Redundancy ratio (5-gram overlap) | 0.009 |
| Information density | 0.428 |
| Words / slide | 64.273 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.667 |
| CA delta (deck - prior) | 0.167 |

- required claims: 16 | evidence claims: 9 | assertions: 41
- slides: 11 (max 10)
- target w/s: 150.0 | word_count: 707.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 4] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[2, 4] critical=False
  - missing: Mechanism explanation: random permutation of existing features, inability to generate new meaningful features
- C03: verdict=complete score=1.0 depth=1 slides=[1, 3] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 5, 6, 7] critical=False
- C05: verdict=complete score=1.0 depth=1 slides=[3, 4] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[5, 6] critical=False
  - missing: Minor: λ described as sensitivity hyperparameter, layer/query specifics not on slide
- C07: verdict=complete score=1.0 depth=2 slides=[7] critical=False
  - missing: Minor: pre-softmax detail not explicitly stated
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Attention visualization during tuning, 64.37% and 61.55% accuracies, black-background overfitted patches observation
- C09: verdict=complete score=1.0 depth=2 slides=[3, 8] critical=False
  - missing: Minor: three-run averaging not stated
- C10: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Per-PET-method improvement ranges
- C12: verdict=partial score=0.5 depth=1 slides=[8] critical=True
  - missing: 0.73-2.22% figure over 12-shot NPS, Dataset and PET-method qualifications
- C13: verdict=complete score=1.0 depth=2 slides=[8] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Datasets covered (Food, Pets, Cars), AOD-only/CFI-only configuration details
- C15: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: 4-shot and 16-shot results, Full per-shot ranges (0.80-1.72, 3.32-5.71, 1.05-2.57)
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Attention-map visualization figures, Comparison showing elimination of overfitted patches

## Evidence diagnostics

- C08: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[5, 6]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 8]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3]
- C11: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C12: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C15: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[9]
- C18: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[5, 6]

## Faithfulness diagnostics

- [supported] Foundation Vision Transformers (FViTs) require large-scale data but face challenges in few-shot tuning
- [supported] The data-hungry nature of FViTs causes overfitting with limited samples
- [supported] Existing data augmentation (e.g., RandAugment) creates out-of-manifold samples
- [supported] Fine-grained datasets (e.g., Aircraft) show a 5.55% accuracy drop with random augmentation
- [supported] Hint-Aug leverages pretrained FViTs' learned features for data augmentation
- [supported] AOD (Attentive Over-fitting Detector) identifies overfitting patches
- [supported] CFI (Confusion-based Feature Infusion) infuses easy-to-confuse features
- [supported] Hint-Aug achieves 0.04% ∼ 32.91% higher accuracy than SOTA
- [supported] Example: 2.22% higher accuracy on Pets with 50% less data
- [supported] FViTs scale ViTs using self-attention for global feature extraction
- [supported] Parameter-efficient tuning adds small modules (Adapter, LoRA, VPT) while fixing backbone weights
- [supported] Parameter-efficient tuning avoids storage overhead for new tasks
- [supported] Random data augmentation techniques fail in few-shot due to out-of-manifold samples
- [supported] Generative data augmentation methods increase memory overhead
- [supported] Hint-Aug uses a two-stage pipeline: Detect (AOD) → Augment (CFI)
- [supported] AOD uses attention-score map difference to detect overfitting (indicator I = 1 when the summed map difference exceeds λ 
- [supported] CFI infuses features using confusion matrix-guided attack
- [supported] AOD detects overfitting via comparison of the pretrained FViT attention map S^P with the tuned map S^T
- [supported] AOD selects target patch p = argmax_i ||s_i^P − s_i^T|| under overfitting, and p = argmax_i s_i under no overfitting
- [supported] CFI generates target labels from the confusion matrix with 0 for the true class and confusion-weighted values for others
- [supported] CFI's confusion matrix C_{i,j} = Σ_{X: y(X)=j} (f_i(X) − min_{i'} f_{i'}(X))
- [supported] CFI's loss is cross-entropy between softmax of predictions and softmax of target labels
- [supported] CFI shifts features toward easy-to-confuse classes to expand decision boundaries
- [supported] Benchmarks cover Food, Pets, Cars, Flowers, Aircraft datasets (1-16 shots)
- [supported] Evaluated methods: Adapter, VPT, LoRA + Hint-Aug compared to NPS (SOTA)
- [supported] Hint-Aug achieves 0.04% ∼ 32.91% higher accuracy than NPS
- [supported] With 8-shot tuning, Hint-Aug is 2.45% ∼ 4.96% higher than NPS at 12-shot
- [supported] 1-shot on Pets: 32.91% higher accuracy with VPT
- [supported] In ablation (8-shot, Adapter), AOD alone gives +1.04% ∼ 2.28%
- [supported] In ablation (8-shot, Adapter), CFI alone gives +2.10% ∼ 4.27%
- [supported] Using both enablers gives +0.35% ∼ 2.63% over a single enabler
- [supported] Proposed adversarial objective achieves 71.04% on Food (8-shot, Adapter)
- [supported] Untarget objective achieves 67.36% (3.68% lower than proposed)
- [supported] Random objective achieves 69.14% (1.90% lower than proposed)
- [CRITICAL] Full objective achieves 70.01% (1.03% lower than proposed)
  - category: fabrication
- [supported] With attack radius ε = 0.001 accuracy is 71.04%
- [CRITICAL] With ε = 0.01 (10x), accuracy is 70.01% (0.89% drop)
  - category: wrong_comparator
- [supported] With ε = 0.0001 (10x), accuracy is 70.15% (0.89% drop)
- [supported] Augmenting 1-3 patches yields stable accuracy (±0.1%)
- [supported] Augmenting >8 patches causes accuracy drops of 0.34% ∼ 1.70%
- [supported] Hint-Aug enables effective tuning in low-data scenarios with minimal overhead

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=0.5 grounded=False
- [question_only] Q06: grade=0.5 grounded=False
- [question_only] Q07: grade=0.5 grounded=False
- [question_only] Q08: grade=0.5 grounded=False
- [question_only] Q09: grade=0.5 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
