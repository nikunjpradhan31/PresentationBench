# Evaluation Report — 21016_AUTHOR

- paper_id: 21016
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:51:32.937631Z
- model: glm-5.3-flash | reference_hash: 42496ef3bec8
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.446 |
| Essential claim recall | 0.125 |
| Unweighted required coverage | 0.447 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.972 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.993 |
| Budget compliance | 0.400 |
| Weighted claim efficiency (w/slide) | 0.820 |
| Redundancy ratio (5-gram overlap) | 0.104 |
| Information density | 0.201 |
| Words / slide | 30.080 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.800 |
| Visual quality | 0.800 |
| CA (comprehension answerability) | 0.458 |
| CA delta (deck - prior) | 0.083 |

- required claims: 19 | evidence claims: 12 | assertions: 20
- slides: 25 (max 10)
- target w/s: 150.0 | word_count: 752.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 11, 12] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[12, 25] critical=False
  - missing: existing methods make small modifications to standard CE training, no simple recipe for the modification, directly applying supervised methodology can be sub-optimal
- C03: verdict=partial score=0.5 depth=3 slides=[2, 14, 24] critical=False
  - missing: explicit statement that FLYP is done naively ignoring multiple prompts per class
- C04: verdict=complete score=1.0 depth=3 slides=[14, 15, 16, 18, 25] critical=False
- C05: verdict=partial score=0.5 depth=3 slides=[2, 14] critical=False
  - missing: uniform sampling of text descriptions Ptext(y), SGD update procedure, inference uses finetuned encoders like zero-shot prediction
- C06: verdict=partial score=0.5 depth=3 slides=[15, 16, 18] critical=False
  - missing: count of 7 distribution shift benchmarks, count of 6 transfer learning benchmarks, count of 3 few-shot learning benchmarks
- C07: verdict=partial score=0.5 depth=3 slides=[17] critical=False
  - missing: 2.3% ID Macro F1 gain, 2.7% OOD Macro F1 gain
- C08: verdict=partial score=0.5 depth=3 slides=[18] critical=False
  - missing: 4.2% average OOD gain over full finetuning, 1%+ gains over LP-FT both ID and OOD, specification of 7 OOD datasets (2 WILDS + 5 ImageNet shifts), CLIP ViT-B/16 condition
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: ID-OOD weight ensembling frontier curves, 1.1% ID and 1.3% OOD gain over LP-FT + weight ensembling, 1.6% ID and 2.0% OOD gain over WiseFT
- C10: verdict=partial score=0.5 depth=3 slides=[15, 16] critical=False
  - missing: 1.2% ID gain over full finetuning, 5.4% OOD gain over full finetuning, no-ensembling condition, ID gain over LP-FT with similar OOD
- C11: verdict=partial score=0.5 depth=3 slides=[18] critical=False
  - missing: 9 out of 10 experiment settings, averaged 4.24% OOD / 1.8% ID gain over full finetuning, 1.2% ID gain over LP-FT with similar OOD
- C12: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: 4.7% gain over LP-FT on PatchCamelyon 16-shot, 4.4% gain over LP-FT and 4.6% over full finetuning on SST2 32-shot, 4/16/32-shot setup
- C13: verdict=partial score=0.5 depth=2 slides=[2, 18] critical=False
  - missing: 1.5% OOD gain at 4-shot, 0.8% OOD gain at 16-shot, weight ensembling condition, OOD averaged over 5 ImageNet shifts
- C14: verdict=partial score=0.5 depth=3 slides=[18] critical=False
  - missing: 5/6 datasets outperformed, 1.2% gain on CalTech101, list of transfer datasets
- C15: verdict=partial score=0.5 depth=2 slides=[24] critical=False
  - missing: 1.3% accuracy drop for FLYP + masking on PatchCamelyon
- C16: verdict=partial score=0.5 depth=3 slides=[19, 20, 22] critical=False
  - missing: 2% ID and 0.6% OOD gap on iWILDCam, explicit FLYP-CE vs FLYP comparison numbers
- C17: verdict=missing score=0.0 depth=0 slides=[23] critical=False
  - missing: 2.5% ID and 1.3% OOD drops with frozen language encoder on iWILDCam, ImageNet deterioration result
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: recommendation to adopt FLYP as standard baseline
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: open-challenge framing of why naive matching works

## Evidence diagnostics

- C06: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[15, 16, 18]
- C07: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[17]
- C08: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[15, 16]
- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[24]
- C16: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[19, 20, 21]
- C17: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[23]

## Faithfulness diagnostics

- [supported] CLIP uses image-text contrastive pretraining where image and text encoder embeddings are matched via a contrastive simil
- [supported] Zero-shot prediction is performed by comparing an image embedding to text embeddings of prompts like "A photo of a {clas
- [supported] CLIP has surprisingly amazing zero-shot classification performance
- [supported] CLIP ViT-B-16 zero-shot achieves 68.3 ImageNet ID accuracy and 58.7 ImageNet OOD accuracy
- [supported] In practice one would like to further finetune on task-specific data
- [supported] Standard finetuning approaches finetune the image encoder plus a linear head using the cross-entropy loss
- [supported] Finetuning improves ImageNet ID accuracy to 81.4 while zero-shot is 68.3
- [supported] Standard finetuning reduces ImageNet OOD accuracy to 54.8 compared to 58.7 zero-shot
- [supported] Standard finetuning hurts robustness due to a mismatch between pretraining and finetuning objectives
- [supported] FLYP (Finetune Like You Pretrain) constructs captions from labeled data and finetunes the entire model using the same co
- [supported] FLYP outperforms other finetuning methods
- [supported] FLYP on CLIP-large achieves state-of-the-art accuracy on iWildCam, the highest ever reported accuracy on that dataset
- [supported] On iWildCam, zero-shot scores 08.7 ID / 11.0 OOD, FT 48.1/35.0, LP-FT 50.2/35.7, FLYP 52.5/37.1
- [supported] On FMoW, zero-shot scores 20.4 ID / 18.6 OOD, FT 68.5/39.2, LP-FT 68.4/40.4, FLYP 68.6/41.3
- [supported] FLYP also outperforms methods on few-shot learning and standard transfer learning datasets
- [supported] Ablation 1 finetunes both the image and language encoders using cross-entropy loss to test whether FLYP's gains are simp
- [supported] Subtle deviations from pretraining worsen accuracy; using finetuning equal to pretraining is key
- [supported] In contrastive finetuning, mini-batches can contain multiple samples from the same class, causing class collisions that 
- [supported] Removing class collisions from contrastive finetuning only hurts the accuracy
- [supported] A simple change to the finetuning procedure for CLIP can greatly improve the robustness of the finetuned model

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
