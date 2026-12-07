# Evaluation Report — 20978_DECKBENCH

- paper_id: 20978
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:02:12.594017Z
- model: glm-5.3-flash | reference_hash: 8d7a3eb38c80
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.653 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.625 |
| EG (evidence grounding, gated) | 0.727 |
| SF (scientific faithfulness) | 0.826 |
| Critical errors | 7 |
| Depth fit | 0.917 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.979 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.136 |
| Redundancy ratio (5-gram overlap) | 0.003 |
| Information density | 0.673 |
| Words / slide | 80.727 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.500 |
| CA (comprehension answerability) | 0.667 |
| CA delta (deck - prior) | 0.667 |

- required claims: 16 | evidence claims: 5 | assertions: 23
- slides: 11 (max 25)
- target w/s: 120.0 | word_count: 888.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 3, 10] critical=False
  - missing: Alternate term 'open-vocabulary' not mentioned on slides (minor per depth requirement)
- C02: verdict=complete score=1.0 depth=2 slides=[2] critical=False
  - missing: Named CL-based examples (MaskCLIP, GroupViT, ViL-Seg) not tied to this claim on Slide 2, though MaskCLIP/GroupViT appear elsewhere
- C03: verdict=complete score=1.0 depth=3 slides=[3, 1, 10] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[10, 6] critical=False
  - missing: Dense CRF prohibition not explicitly stated
- C05: verdict=partial score=0.5 depth=3 slides=[4] critical=False
  - missing: Frozen text encoder explicitly, Learnable scalar projection described as such, Initialization-freezing note
- C06: verdict=partial score=0.5 depth=3 slides=[5] critical=False
  - missing: Final weighted-sum loss equation, λ hyperparameters
- C07: verdict=partial score=0.5 depth=3 slides=[5] critical=False
  - missing: Gumbel-Max binarization, Multiplying image with binarized mask / re-encoding detail
- C08: verdict=partial score=0.5 depth=3 slides=[5, 9] critical=False
  - missing: No re-encoding efficiency claim, Full-image mask collapse specifics, Prior origin from MaskCLIP/CC3M
- C09: verdict=partial score=0.5 depth=3 slides=[5] critical=False
  - missing: Smooth-region assumption/motivation, Observation source from image-text datasets
- C10: verdict=misrepresented score=0.0 depth=3 slides=[6, 7, 10] critical=True
  - missing: Per-dataset margins 2.4–7.5, GroupViT (RedCaps) specification, Margin range evidence
- C11: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C13: verdict=complete score=1.0 depth=3 slides=[9] critical=False
  - missing: Short learning schedule details (batch 512, 40k iterations) not shown
- C14: verdict=partial score=0.5 depth=3 slides=[9] critical=True
  - missing: 61.1 conventional CL loss baseline, Absolute per-component mIoU values, Both-levels combination row
- C15: verdict=complete score=1.0 depth=3 slides=[9] critical=False
  - missing: λ_area=0.0 framing not explicit
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All hyperparameters and architectural details of the claim
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Subjectivity acknowledgment, Appendix C reference

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6, 7, 10]
- C11: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[7]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C14: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[9]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]

## Faithfulness diagnostics

- [supported] Existing open-world segmentation methods learn image-text alignment during training and suffer from train-test discrepan
- [supported] TCL (Text-grounded Contrastive Learning) directly learns region-text alignment from image-text pairs by generating segme
- [supported] TCL re-formulates contrastive loss to depend on segmentation quality, enabling end-to-end training of grounder and align
- [supported] TCL framework consists of a CLIP text encoder E_t, a frozen CLIP image encoder E_v, and a trainable grounding decoder D_
- [supported] The text-grounded mask is computed as M = sigmoid(w · T^T V^s + b) from text embedding T, dense image features V^d, and 
- [supported] TCL uses an image-level loss (InfoNCE on text-grounded image-text pairs with masked image embeddings) and a feature-leve
- [supported] The area TCL loss L_area = ||p+ − E[M̄+]||_1 + ||p− − E[M̄−]||_1 with p+ = 0.4 (average text-described area) and p− = 0.
- [supported] TCL is evaluated on 8 datasets (VOC, Context, Cityscapes, ADE20K, etc.)
- [CRITICAL] TCL achieves the best average mIoU of 37.2% vs 29.4% for GroupViT, with the largest margins of +10.2% on VOC and +15.3% 
  - category: fabrication
- [supported] No dataset-specific tricks or dense annotations are required for the evaluation
- [CRITICAL] Zero-shot segmentation: with background class TCL reaches 55.0% (VOC), 30.0% (Context), 31.0% (Object); without backgrou
  - category: omitted_qualifier
- [CRITICAL] TCL outperforms the best baseline (GroupViT) by +10.2% average mIoU across all datasets and eliminates need for heuristi
  - category: wrong_comparator
- [supported] Region-text alignment directly improves segmentation quality
- [supported] Without the decoder D_g, CLIP features produce noisy, coarse masks; with the TCL-trained D_g, masks are precise and fine
- [CRITICAL] TCL handles free-form texts and outperforms GroupViT (grouping errors) and MaskCLIP (background errors) on real-world ex
  - category: method_misrepresentation
- [supported] Ablation: MaskCLIP baseline 53.2% VOC20; adding decoder without TCL gives 52.3% (no improvement); adding TCL loss gives 
- [CRITICAL] Ablation of TCL loss components: image-level +22.3%, feature-level +25.1%; removing area loss causes −10.3% and collapse
  - category: fabrication
- [supported] TCL framework is essential for region-text alignment
- [supported] TCL directly learns region-text alignment without dense annotations and eliminates train-test discrepancy
- [supported] TCL is evaluated on 8 semantic segmentation datasets with fair comparison and no class-name tricks or dataset-specific t
- [CRITICAL] TCL achieves state-of-the-art results, +10.2% average mIoU over the best baseline and consistent SOTA across all dataset
  - category: wrong_comparator
- [CRITICAL] TCL achieves SOTA zero-shot segmentation on 8 datasets; future work is extension to video segmentation and 3D scenes; co
  - category: fabrication
- [supported] Open-world segmentation requires region-text alignment, which TCL solves via text-grounded mask generation and region-te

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
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
