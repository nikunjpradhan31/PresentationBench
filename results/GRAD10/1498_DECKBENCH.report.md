# Evaluation Report — 1498_DECKBENCH

- paper_id: 1498
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:19:35.518152Z
- model: glm-5.3-flash | reference_hash: 3aa8371803d3
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.717 |
| Essential claim recall | 0.800 |
| Unweighted required coverage | 0.687 |
| EG (evidence grounding, gated) | 0.812 |
| SF (scientific faithfulness) | 0.917 |
| Critical errors | 4 |
| Depth fit | 0.984 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.996 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.092 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.360 |
| Words / slide | 54.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.292 |

- required claims: 15 | evidence claims: 7 | assertions: 36
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 648.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[2] critical=False
  - missing: 'open-source' qualifier not explicitly stated on slide, but the substance (LLM capacity reliance instead of CV knowledge) is conveyed
- C03: verdict=complete score=1.0 depth=2 slides=[3, 6] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[7, 6] critical=False
- C05: verdict=complete score=1.0 depth=3 slides=[5, 8] critical=False
- C06: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: SOTA on full nine benchmarks claim softened to 7/9 on slide, baseline numbers for MM-Bench, TextVQA, POPE, Q-Bench, SQA-IMG not visible
- C07: verdict=complete score=1.0 depth=2 slides=[9, 12, 2] critical=False
- C08: verdict=complete score=1.0 depth=2 slides=[3, 10] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: correct Table 2 numbers (Position 165/145, with-all 200, SGG/OCR MME scores) not visible; slide numbers differ from claim
- C10: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: MME-C scores for combined and single-step training not visible
- C11: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: top-2 MME-P 1638, all MME-C numbers
- C12: verdict=partial score=0.3 depth=1 slides=[11] critical=False
  - missing: all numeric ablation values 1714/1520/1617 and 561/348/485
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: model names and parameter counts for all four external CV models, total ~332M parameters
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: training dataset, learning rates per step, quantization and inference configuration
- C19: verdict=complete score=1.0 depth=1 slides=[9, 12] critical=False

## Evidence diagnostics

- C06: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 2]
- C07: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[9, 2]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10, 3]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]

## Faithfulness diagnostics

- [supported] MoAI is a mixture-of-all-intelligence model for large language and vision models from KAIST (October 2024) by Byung-Kwan
- [CRITICAL] Current LLVMs rely solely on LLM backbone capacity for visual tasks
  - category: omitted_qualifier
- [supported] Current LLVMs overlook detailed scene understanding from CV models
- [supported] Current LLVMs miss real-world capabilities: object existence, positions, relations, and OCR
- [supported] MoAI outperforms all LLVMs in zero-shot VL benchmarks
- [supported] MoAI leverages external CV models: panoptic segmentation, open-world detection, scene graph generation, and OCR
- [supported] MoAI introduces two novel modules: MoAI-Compressor (aligns CV outputs) and MoAI-Mixer (blends three intelligences)
- [supported] MoAI excels in scene understanding dimensions such as relations and OCR
- [supported] Instruction tuning succeeded in models like Flan-T5, Flan-PaLM (language) and LLaVA, ShareGPT4V (vision-language)
- [supported] Scaling up models and datasets closes the gap with closed-source models
- [supported] A key oversight in prior work is that CV models' detailed scene understanding was ignored
- [supported] Traditional MoE experts emerge during training, whereas MoAI's MoE experts are explicitly designed
- [supported] MoAI's MoE uses 6 cross/self-attention modules: visual-auxiliary, visual-language, visual-visual, language-auxiliary, la
- [supported] MoAI uses CLIP-L/14 as vision encoder and InternLM2-7B as MLM backbone
- [supported] MoAI-Compressor condenses 4 CV outputs into 64 tokens and MoAI-Mixer integrates 3 intelligences
- [supported] CV outputs are verbalized to natural language and tokenized: PS (bounding boxes + object names), OWOD (open-world detect
- [supported] MoAI-Compressor produces a combined representation A from [A_PS, A_OWOD, A_SGG, A_OTCR] and A_input
- [supported] MoAI-Compressor condenses CV outputs to 64 tokens (R^{d x 64})
- [supported] MoAI-Mixer has six expert modules per layer (visual: I_AUX, I_LANG, I_SELF; language: L_AUX, L_IMG, L_SELF)
- [supported] MoAI-Mixer uses gating networks combining expert features via weights (e.g., I-hat = w_AUX*I_AUX + w_LANG*I_LANG + w_SEL
- [supported] MoAI-Mixer uses LoRA for computational efficiency
- [CRITICAL] MoAI-7B leads in 7 of 9 zero-shot benchmarks
  - category: fabrication
- [CRITICAL] MoAI-7B achieves MME-P of 1,714 (+12.5% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [CRITICAL] MoAI-7B achieves MM-Vet of 43.7% (+8.2% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [supported] MoAI surpasses closed-source models
- [supported] No model scaling or dataset curation was needed for MoAI's results
- [supported] PS/OWOD is essential for object existence (POPE score drops 187 to 154 without them)
- [supported] SGG is vital for relations (score drops 161 to 120 without it)
- [supported] OCR is required for text recognition (score drops 77.6 to 54.0 without it)
- [supported] MoAI dominates in scene understanding tasks
- [supported] Ablation: first training step achieves 1,542 MME-P, second 1,654, combined 1,714 (optimal)
- [supported] Ablation: top-3 expert selection achieves 1,714 MME-P vs top-1 with 1,588 MME-P (worse)
- [supported] Trained gating weights outperform uniform and random gating weights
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
