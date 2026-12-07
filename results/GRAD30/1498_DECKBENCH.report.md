# Evaluation Report — 1498_DECKBENCH

- paper_id: 1498
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:45:13.523029Z
- model: glm-5.3-flash | reference_hash: 3aa8371803d3
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.729 |
| Essential claim recall | 0.800 |
| Unweighted required coverage | 0.700 |
| EG (evidence grounding, gated) | 0.812 |
| SF (scientific faithfulness) | 0.833 |
| Critical errors | 1 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.125 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.450 |
| Words / slide | 54.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.292 |

- required claims: 15 | evidence claims: 7 | assertions: 31
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 648.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 4] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[2, 4] critical=False
  - missing: 'open-source' specificity
- C03: verdict=complete score=1.0 depth=2 slides=[3] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[7, 6] critical=False
- C05: verdict=complete score=1.0 depth=4 slides=[5, 8] critical=False
- C06: verdict=partial score=0.5 depth=3 slides=[9] critical=False
  - missing: MM-Bench, TextVQA, POPE, Q-Bench, SQA-IMG scores and baselines
- C07: verdict=complete score=1.0 depth=3 slides=[9, 12] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[3, 10] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: Exact Table 2 numbers (Existence 200/187, Position 165/145, OCR 148/120)
- C10: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: MME-C scores 561/369/511
- C11: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: Top-2 MME-P 1638; MME-C comparison
- C12: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: Concrete gating-weight ablation numbers
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All model names and parameter counts
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Training dataset, learning rates, nf4 quantization, beam search n=3
- C19: verdict=complete score=1.0 depth=2 slides=[9, 12] critical=False
  - missing: POPE/HallusionBench hallucination mention (secondary)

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
  - category: omitted_qualifier
- [supported] Current LLVMs overlook detailed scene understanding from CV models
- [supported] Current LLVMs lack real-world capabilities: object existence, positions, relations, OCR
- [supported] MoAI leverages external CV models: panoptic segmentation, open-world detection, scene graph generation, and OCR
- [supported] MoAI introduces two novel modules: MoAI-Compressor (aligns CV outputs) and MoAI-Mixer (blends three intelligences)
- [supported] MoAI excels in scene understanding dimensions such as relations and OCR
- [external_context] Instruction tuning succeeded with Flan-T5 and Flan-PaLM for language and LLaVA and ShareGPT4V for vision-language
- [supported] Scaling up models and datasets closes the gap with closed-source models
- [supported] A key oversight in prior LLVMs is ignoring CV models' detailed scene understanding
- [supported] Traditional MoE has experts that emerge during training
- [supported] MoAI's MoE uses explicitly designed experts with 6 cross/self-attention modules (visual-auxiliary, visual-language, visu
- [supported] MoAI uses CLIP-L/14 as vision encoder and InternLM2-7B as MLM backbone
- [supported] MoAI-Compressor condenses 4 CV outputs into 64 tokens and MoAI-Mixer integrates 3 intelligences
- [supported] CV outputs are verbalized into natural language and tokenized: PS as bounding boxes + object names, OWOD as open-world d
- [supported] MoAI-Compressor condenses auxiliary information to 64 tokens (R^{d×64})
- [supported] MoAI-Mixer uses six expert modules per layer: visual features I_AUX, I_LANG, I_SELF and language features L_AUX, L_IMG, 
- [partial] MoAI uses LoRA for computational efficiency
  - category: method_misrepresentation
- [CRITICAL] MoAI-7B leads in 7 of 9 zero-shot benchmarks
  - category: scope_expansion
- [partial] MoAI-7B achieves MME-P of 1,714 (+12.5% vs LLaVA1.5-7B) and MM-Vet of 43.7% (+8.2% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [partial] MoAI surpasses closed-source models
  - category: omitted_qualifier
- [supported] No model scaling or dataset curation is needed for MoAI's performance
- [partial] PS/OWOD is essential for object existence (187 → 154 without)
- [partial] SGG is vital for relations (161 → 120 without)
- [partial] OCR is required for text recognition (77.6 → 54.0 without)
- [supported] MoAI dominates in scene understanding tasks
- [supported] Two-step training yields optimal results: first step 1,542 MME-P, second step 1,654 MME-P, combined 1,714 MME-P
- [supported] Top-3 expert selection (1,714 MME-P) outperforms Top-1 (1,588 MME-P)
- [supported] Trained gating weights outperform uniform, which outperform random
- [supported] MoAI achieves superior visual perception via external CV model integration, three-intelligence blending, and explicit Mo
- [supported] MoAI surpasses closed-source LLVMs without scaling and enables robust real-world scene understanding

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
