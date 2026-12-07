# Evaluation Report — 21016_DECKBENCH

- paper_id: 21016
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:39:17.683459Z
- model: glm-5.3-flash | reference_hash: 42496ef3bec8
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.717 |
| Essential claim recall | 0.750 |
| Unweighted required coverage | 0.684 |
| EG (evidence grounding, gated) | 0.536 |
| SF (scientific faithfulness) | 0.964 |
| Critical errors | 1 |
| Depth fit | 0.909 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.977 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.538 |
| Redundancy ratio (5-gram overlap) | 0.002 |
| Information density | 0.481 |
| Words / slide | 57.769 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.750 |
| CA delta (deck - prior) | 0.375 |

- required claims: 19 | evidence claims: 12 | assertions: 28
- slides: 13 (max 25)
- target w/s: 120.0 | word_count: 751.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[3, 12] critical=False
  - missing: Explicit statement that no simple recipe exists for modifying supervised training
- C03: verdict=partial score=0.5 depth=2 slides=[4, 5] critical=False
  - missing: Naive treatment of class collisions, Multiple prompts per class handling
- C04: verdict=complete score=1.0 depth=2 slides=[12, 13] critical=False
- C05: verdict=partial score=0.5 depth=2 slides=[4, 5] critical=False
  - missing: Uniform sampling Ty from Ptext(y), Inference procedure description
- C06: verdict=complete score=1.0 depth=3 slides=[2] critical=False
  - missing: Explicit 'for CLIP image-text models' qualifier (deck title implies it)
- C07: verdict=complete score=1.0 depth=3 slides=[2, 13] critical=False
  - missing: ViT-L/14@336px model qualifier
- C08: verdict=complete score=1.0 depth=3 slides=[2, 6] critical=False
  - missing: Breakdown of 7 OOD datasets (2 WILDS, 5 ImageNet shifts)
- C09: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: WiseFT comparison numbers (1.6% ID, 2.0% OOD), Exact 1.1% ID gain vs LP-FT, Mixing coefficient selection detail
- C10: verdict=partial score=0.5 depth=2 slides=[2, 6, 7] critical=False
  - missing: Correct 5.4% OOD figure, Explicit no-ensembling condition on the 1.2% ID figure
- C11: verdict=partial score=0.5 depth=2 slides=[6, 7] critical=False
  - missing: 9/10 settings result, Averaged-over-datasets aggregation and no-ensembling condition
- C12: verdict=partial score=0.5 depth=3 slides=[2, 8] critical=False
  - missing: 3.8% gain on PatchCamelyon, 4-shot results, Explicit binary-classification framing
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: ImageNet few-shot results, 1.5% (4-shot) and 0.8% (16-shot) OOD gains vs LP-FT with weight ensembling
- C14: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: Clarification that the baselines compared are the most competitive ones, not only LP-FT
- C15: verdict=complete score=1.0 depth=3 slides=[9, 10] critical=False
  - missing: Explicit 2-class task detail (minor)
- C16: verdict=partial score=0.5 depth=2 slides=[9, 10] critical=False
  - missing: 0.6% OOD disadvantage of FLYP-CE vs FLYP on iWILDCam
- C17: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Dataset attribution for the 2.5%/1.3% drops, ImageNet frozen-language-encoder result
- C18: verdict=complete score=1.0 depth=2 slides=[13] critical=False
- C19: verdict=partial score=0.5 depth=1 slides=[3, 9] critical=False
  - missing: Explicit framing of the mechanism as an open/unresolved question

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
