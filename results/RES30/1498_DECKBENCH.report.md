# Evaluation Report — 1498_DECKBENCH

- paper_id: 1498
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:35:44.044574Z
- model: glm-5.3-flash | reference_hash: 3aa8371803d3
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.770 |
| Essential claim recall | 1.000 |
| Unweighted required coverage | 0.706 |
| EG (evidence grounding, gated) | 0.812 |
| SF (scientific faithfulness) | 0.838 |
| Critical errors | 4 |
| Depth fit | 0.926 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.982 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.375 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.450 |
| Words / slide | 54.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.292 |

- required claims: 17 | evidence claims: 7 | assertions: 38
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 648.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 4] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C03: verdict=complete score=1.0 depth=3 slides=[3, 6] critical=False
- C04: verdict=complete score=1.0 depth=4 slides=[6, 7] critical=False
  - missing: Perceiver Resampler mechanism not named on slides, but the 64-token compression result is clearly stated
- C05: verdict=complete score=1.0 depth=4 slides=[5, 8] critical=False
- C06: verdict=complete score=1.0 depth=3 slides=[9] critical=False
  - missing: Other benchmark numbers (MM-Bench, TextVQA, POPE, etc.) not shown, but headline evidence requirement met
- C07: verdict=complete score=1.0 depth=3 slides=[9, 12] critical=False
  - missing: Exact closed-source comparison values not shown, consistent with the claim's own qualification
- C08: verdict=complete score=1.0 depth=3 slides=[3, 10] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[10] critical=True
  - missing: Correct Table 2 ablation values
- C10: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: MME-C values for each training step
- C11: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: Top-2 result (1638) and MME-C values (561/387/451)
- C12: verdict=complete score=1.0 depth=2 slides=[11] critical=False
  - missing: Exact values (1714/1520/1617, 561/348/485) not shown
- C13: verdict=partial score=0.5 depth=1 slides=[2, 12] critical=False
  - missing: Cognitive function framing and citation of cognitive science/ML studies
- C14: verdict=partial score=0.5 depth=2 slides=[3, 6, 7] critical=False
  - missing: Model names and parameter counts
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Entire training/inference configuration
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Limitations and future work discussion
- C19: verdict=partial score=0.5 depth=2 slides=[9, 12] critical=False
  - missing: Hallucination benchmark results

## Evidence diagnostics

- C06: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 2]
- C07: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[9, 2]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10, 3]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]

## Faithfulness diagnostics

- [external_context] MoAI is a mixture-of-all-intelligence model for large language and vision models by KAIST, dated October 2024
- [partial] Current LLVMs rely solely on LLM backbone capacity for visual tasks
  - category: omitted_qualifier
- [supported] Current LLVMs overlook detailed scene understanding from CV models
- [supported] Current LLVMs are missing real-world capabilities: object existence, positions, relations, OCR
- [partial] MoAI outperforms all LLVMs in zero-shot VL benchmarks (Fig. 1)
  - category: omitted_qualifier
- [supported] MoAI leverages external CV models: panoptic segmentation (PS), open-world detection (OWOD), scene graph generation (SGG)
- [supported] MoAI introduces two novel modules: MoAI-Compressor (aligns CV outputs) and MoAI-Mixer (blends three intelligences)
- [supported] MoAI excels in scene understanding dimensions (e.g., relations, OCR) (Fig. 2)
- [supported] Instruction tuning has succeeded with Flan-T5, Flan-PaLM (language) and LLaVA, ShareGPT4V (vision-language)
- [supported] Scaling up models and datasets closes the gap with closed-source models
- [supported] A key oversight in LLVM progress is that CV models' detailed scene understanding is ignored
- [supported] Traditional MoE experts emerge during training, whereas MoAI's MoE uses explicitly designed experts
- [supported] MoAI's MoE uses 6 cross/self-attention modules for visual-auxiliary, visual-language, visual-visual, language-auxiliary,
- [supported] MoAI uses a CLIP-L/14 vision encoder
- [supported] MoAI uses InternLM2-7B as its MLM backbone
- [supported] MoAI-Compressor condenses 4 CV outputs to 64 tokens
- [supported] MoAI-Mixer integrates 3 intelligences
- [supported] MoAI converts CV outputs to natural language then tokens: PS gives bounding boxes + object names, OWOD gives open-world 
- [supported] MoAI-Compressor produces an auxiliary representation combining PS, OWOD, SGG, OCR, and input features
- [supported] MoAI compresses CV outputs to 64 tokens of dimension d x 64
- [supported] MoAI-Mixer has six expert modules per layer: visual features I_AUX, I_LANG, I_SELF and language features L_AUX, L_IMG, L
- [supported] MoAI-Mixer combines visual features via gating networks as a weighted sum of I_AUX, I_LANG, I_SELF
- [supported] MoAI uses LoRA for computational efficiency
- [CRITICAL] MoAI-7B leads in 7/9 zero-shot benchmarks (Table 1)
  - category: wrong_comparator
- [partial] MoAI-7B achieves MME-P of 1,714 (+12.5% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [partial] MoAI-7B achieves MM-Vet of 43.7% (+8.2% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [supported] MoAI surpasses closed-source models (Fig. 1)
- [supported] No model scaling or dataset curation is needed for MoAI's performance
- [CRITICAL] PS/OWOD are essential for object existence (score drops 187 to 154 without them)
  - category: reversed_result
- [CRITICAL] SGG is vital for relations (score drops 161 to 120 without it)
  - category: reversed_result
- [CRITICAL] OCR is required for text recognition (score drops 77.6 to 54.0 without it)
  - category: reversed_result
- [supported] MoAI dominates in scene understanding tasks (Fig. 2)
- [supported] Ablation: first training step yields 1,542 MME-P, second step 1,654 MME-P, combined 1,714 MME-P (optimal)
- [supported] Ablation: Top-3 experts give 1,714 MME-P, Top-1 gives 1,588 MME-P (worse)
- [supported] Ablation: trained gating weights outperform uniform, which outperform random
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
