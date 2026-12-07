# Evaluation Report — 21016_DECKBENCH

- paper_id: 21016
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:38:51.835721Z
- model: glm-5.3-flash | reference_hash: 42496ef3bec8
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.739 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.737 |
| EG (evidence grounding, gated) | 0.536 |
| SF (scientific faithfulness) | 0.964 |
| Critical errors | 1 |
| Depth fit | 0.989 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.997 |
| Budget compliance | 0.769 |
| Weighted claim efficiency (w/slide) | 2.615 |
| Redundancy ratio (5-gram overlap) | 0.002 |
| Information density | 0.385 |
| Words / slide | 57.769 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.750 |
| CA delta (deck - prior) | 0.375 |

- required claims: 19 | evidence claims: 12 | assertions: 28
- slides: 13 (max 10)
- target w/s: 150.0 | word_count: 751.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[3] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[3, 12] critical=False
- C03: verdict=partial score=0.5 depth=2 slides=[4] critical=False
  - missing: Qualifications ignored: naive application ignores class overlap within minibatch and use of multiple prompts per class.
- C04: verdict=complete score=1.0 depth=2 slides=[4, 12, 13] critical=False
- C05: verdict=partial score=0.5 depth=2 slides=[4] critical=False
  - missing: Uniform sampling of text descriptions per label, SGD on pretraining objective, Inference identical to zero-shot prediction
- C06: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C07: verdict=partial score=0.5 depth=2 slides=[2] critical=False
  - missing: Model qualification: ViT-L/14@336px
- C08: verdict=partial score=0.5 depth=2 slides=[2, 6] critical=False
  - missing: Composition of 7 datasets (2 WILDS, 5 ImageNet shifts), LP-FT gains shown under weight ensembling rather than as stated in claim
- C09: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: WiseFT comparative gains (1.6% ID, 2.0% OOD), Best ID validation mixing coefficient; minor numeric discrepancy (1.2 vs 1.1 ID)
- C10: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: ImageNet-specific numbers 1.2% ID / 5.4% OOD; explicit 'no weight ensembling' labeling
- C11: verdict=partial score=0.5 depth=2 slides=[6, 7, 11] critical=False
  - missing: 9 out of 10 experiment settings count, No-ensembling LP-FT gain of 1.2% ID
- C12: verdict=complete score=1.0 depth=2 slides=[2, 8] critical=False
- C13: verdict=partial score=0.5 depth=1 slides=[2, 8] critical=False
  - missing: ImageNet few-shot comparisons, With-ensembling OOD gains 1.5% (4-shot) and 0.8% (16-shot)
- C14: verdict=complete score=1.0 depth=2 slides=[11, 12] critical=False
- C15: verdict=complete score=1.0 depth=2 slides=[9, 10] critical=False
- C16: verdict=partial score=0.5 depth=2 slides=[9, 10] critical=False
  - missing: FLYP-CE OOD accuracy difference of 0.6% on iWILDCam
- C17: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: iWILDCam attribution of the drops, ImageNet deterioration result
- C18: verdict=complete score=1.0 depth=1 slides=[13] critical=False
- C19: verdict=complete score=1.0 depth=2 slides=[3, 9, 10] critical=False

## Evidence diagnostics

- C06: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[2, 13]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[2, 12]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[2, 6]
- C09: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[6]
- C10: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[2, 6]
- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[6, 7, 11]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[2, 8]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 10]
- C16: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[9]
- C17: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[9]

## Faithfulness diagnostics

- [supported] FLYP outperforms baselines across 7 distribution shifts, 6 transfer tasks, and 3 few-shot benchmarks
- [supported] On WILDS-iWILDCam FLYP achieves +2.3% ID and +2.7% OOD over the ModelSoups leaderboard
- [supported] Averaged across 7 OOD datasets FLYP achieves +4.2% OOD over standard finetuning
- [supported] FLYP achieves +4.6% over standard finetuning on SST2 (32-shot)
- [supported] Standard finetuning (cross-entropy) improves ID accuracy but reduces OOD robustness
- [supported] Matching the pretraining loss during finetuning may be optimal for robustness
- [supported] FLYP finetunes using the same contrastive loss as pretraining rather than cross-entropy
- [supported] FLYP updates both image and language encoders, unlike standard finetuning
- [supported] FLYP uses no additional features beyond naive contrastive finetuning
- [supported] In standard finetuning only the image encoder is updated with cross-entropy loss and a linear head initialized from zero
- [supported] In FLYP both encoders are updated with contrastive loss using text prompts as task supervision
- [supported] FLYP dominates ID-OOD frontier curves (Figure 2)
- [supported] On ImageNet + 5 shifts with ViT-B/16, FLYP achieves +1.8% ID and +4.2% OOD vs. full finetuning
- [partial] With weight ensembling, FLYP achieves +1.2% ID and +1.3% OOD vs. LP-FT (current SOTA)
  - category: omitted_qualifier
- [supported] ViT-B/16 on ImageNet shifts: LP-FT achieves 81.8% ID and 60.5% OOD; FLYP achieves 82.6% ID and 60.2% OOD
- [supported] On iWILDCam (ViT-B/16), FLYP achieves 52.2% ID and 35.6% OOD; LP-FT achieves 49.7% ID and 34.7% OOD
- [supported] On PatchCamelyon (16-shot), FLYP achieves 74.5% and LP-FT 69.8% (+4.7%)
- [supported] On SST2 (32-shot), FLYP achieves 68.0% and LP-FT 63.6% (+4.4%)
- [supported] Correcting class collisions (masking same-class terms) makes FLYP 1.3% worse on PatchCamelyon
- [supported] Replacing the contrastive loss with cross-entropy (FLYP-CE) makes FLYP 2% worse ID on iWILDCam
- [supported] Freezing the language encoder drops FLYP's ID accuracy by 2.5% and OOD by 1.3%
- [supported] Contrastive loss (vs. cross-entropy) is critical for OOD gains
- [supported] Updating both encoders is necessary but insufficient alone
- [supported] Class collision correction hurts performance
- [supported] Using a single prompt template has no effect on results
- [CRITICAL] FLYP outperforms baselines on 5/6 transfer datasets (Table 3), gaining +2.5% on iWILDCam, +1.2% on CalTech101, and +0.2-
  - category: wrong_comparator
- [supported] FLYP outperforms all prior finetuning methods while being simpler (e.g., than ensembling 70+ models in ModelSoups)
- [supported] FLYP sets new SOTA for ID/OOD accuracy across distribution shifts, few-shot, and transfer learning

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=1.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.5 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
