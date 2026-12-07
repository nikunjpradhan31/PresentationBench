# Evaluation Report — 1498_DECKBENCH

- paper_id: 1498
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:50:50.418103Z
- model: glm-5.3-flash | reference_hash: 3aa8371803d3
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.676 |
| Essential claim recall | 0.800 |
| Unweighted required coverage | 0.618 |
| EG (evidence grounding, gated) | 0.812 |
| SF (scientific faithfulness) | 0.846 |
| Critical errors | 4 |
| Depth fit | 0.969 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.992 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.083 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.360 |
| Words / slide | 54.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.292 |

- required claims: 17 | evidence claims: 7 | assertions: 41
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 648.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 4] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[2] critical=False
  - missing: open-source qualifier not explicit, but core meaning is present
- C03: verdict=complete score=1.0 depth=3 slides=[3] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[7, 6] critical=False
  - missing: Perceiver Resampler mechanism not named on slides
- C05: verdict=complete score=1.0 depth=3 slides=[5, 8] critical=False
- C06: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: MM-Bench 79.3/64.3, TextVQA 67.8/58.2, POPE 87.1/85.9, Q-Bench 70.2/58.7, SQA-IMG 83.5/66.8, confirmation of all nine benchmarks
- C07: verdict=complete score=1.0 depth=3 slides=[9, 12] critical=False
  - missing: specific benchmark numbers from Fig. 1(b)
- C08: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: matching ablation numbers from Table 2
- C10: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: MME-C numbers
- C11: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: top-2 result, MME-C numbers
- C12: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: all numeric gating-weight ablation values
- C13: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: explicit statement of the assumption/framing, cognitive-science motivation
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: model names, parameter counts, total 332M
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all training/inference configuration details
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all limitation content
- C19: verdict=partial score=0.5 depth=1 slides=[9, 12] critical=False
  - missing: POPE and HallusionBench results, Fig. 7 discussion

## Evidence diagnostics

- C06: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 2]
- C07: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[9, 2]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10, 3]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]

## Faithfulness diagnostics

- [partial] MoAI outperforms all LLVMs in zero-shot VL benchmarks
  - category: scope_expansion
- [partial] Current LLVMs rely solely on LLM backbone capacity for visual tasks
- [supported] Current LLVMs overlook detailed scene understanding from CV models
- [supported] Current LLVMs miss real-world capabilities: object existence, positions, relations, OCR
- [supported] MoAI leverages external CV models: panoptic segmentation, open-world detection, scene graph generation, and OCR
- [supported] MoAI uses two novel modules: MoAI-Compressor (aligns CV outputs) and MoAI-Mixer (blends three intelligences)
- [supported] MoAI excels in scene understanding dimensions (e.g., relations, OCR)
- [external_context] Instruction tuning has succeeded in language models (Flan-T5, Flan-PaLM) and vision-language models (LLaVA, ShareGPT4V)
- [external_context] Scaling up models and datasets closes the gap with closed-source models
- [supported] Key oversight in LLVMs is that CV models' detailed scene understanding is ignored
- [supported] Traditional MoE experts emerge during training, whereas MoAI's MoE experts are explicitly designed
- [supported] MoAI's MoE uses 6 cross/self-attention modules: visual-auxiliary, visual-language, visual-visual, language-auxiliary, la
- [supported] MoAI uses CLIP-L/14 asvision encoder
- [supported] MoAI uses InternLM2-7B as MLM backbone
- [supported] MoAI-Compressor condenses 4 CV outputs into 64 tokens
- [supported] MoAI-Mixer integrates 3 intelligences
- [supported] PS outputs are verbalized as bounding boxes and object names
- [supported] OWOD outputs are verbalized as open-world detections
- [supported] SGG outputs are verbalized as object relationships
- [supported] OCR outputs are verbalized as text descriptions
- [supported] MoAI-Compressor condenses CV outputs to 64 tokens of dimension R^{d×64}
- [supported] MoAI-Mixer has six expert modules per layer (visual features I_AUX, I_LANG, I_SELF; language features L_AUX, L_IMG, L_SE
- [supported] MoAI-Mixer uses gating networks to blend expert features
- [supported] MoAI uses LoRA for computational efficiency
- [CRITICAL] MoAI-7B leads in 7 of 9 zero-shot benchmarks
  - category: reversed_result
- [partial] MoAI-7B achieves 1,714 on MME-P (+12.5% vs LLaVA1.5-7B)
- [partial] MoAI-7B achieves 43.7% on MM-Vet (+8.2% vs LLaVA1.5-7B)
- [supported] MoAI surpasses closed-source models
- [supported] No model scaling or dataset curation was needed (takeaway)
- [CRITICAL] PS/OWOD is essential for object existence (score 187 → 154 without it)
  - category: wrong_comparator
- [CRITICAL] SGG is vital for relations (score 161 → 120 without it)
  - category: wrong_comparator
- [CRITICAL] OCR is required for text recognition (score 77.6 → 54.0 without it)
  - category: wrong_comparator
- [supported] MoAI dominates in scene understanding tasks
- [supported] First training step alone yields 1,542 MME-P
- [supported] Second training step alone yields 1,654 MME-P
- [supported] Combined training steps yield 1,714 MME-P, the optimal result
- [supported] Top-3 expert selection achieves 1,714 MME-P, while Top-1 yields 1,588 MME-P (worse)
- [supported] Trained gating weights outperform uniform, which outperform random gating weights
- [supported] MoAI achieves superior visual perception via external CV model integration, three-intelligence blending (visual, auxilia
- [supported] MoAI surpasses closed-source LLVMs without scaling
- [supported] MoAI enables robust real-world scene understanding

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=0.5 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.5 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
