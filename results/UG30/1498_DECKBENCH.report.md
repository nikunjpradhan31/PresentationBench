# Evaluation Report — 1498_DECKBENCH

- paper_id: 1498
- profile_id: UG30
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:16:51.143699Z
- model: glm-5.3-flash | reference_hash: 3aa8371803d3
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.700 |
| Essential claim recall | 0.800 |
| Unweighted required coverage | 0.667 |
| EG (evidence grounding, gated) | 0.812 |
| SF (scientific faithfulness) | 0.882 |
| Critical errors | 2 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.750 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.042 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.450 |
| Words / slide | 54.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.200 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.292 |

- required claims: 15 | evidence claims: 7 | assertions: 34
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 648.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2, 4] critical=False
- C02: verdict=complete score=1.0 depth=1 slides=[2, 4] critical=False
  - missing: explicit 'open-source' qualifier
- C03: verdict=complete score=1.0 depth=2 slides=[2, 3, 6] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[7, 6] critical=False
  - missing: Perceiver Resampler mechanism
- C05: verdict=complete score=1.0 depth=2 slides=[5, 8] critical=False
- C06: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: MM-Bench 79.3 vs 64.3, TextVQA 67.8 vs 58.2, POPE 87.1 vs 85.9, Q-Bench 70.2 vs 58.7, SQA-IMG 83.5 vs 66.8, all-nine-benchmarks claim
- C07: verdict=complete score=1.0 depth=2 slides=[9, 12] critical=False
- C08: verdict=complete score=1.0 depth=2 slides=[3, 10] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[10] critical=True
  - missing: full model scores (Existence=200, Position=165, OCR=148, OCR=93.5, etc.), with-without score pairs matching Table 2
- C10: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: MME-C scores 561/369/511
- C11: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: top-2 MME-P 1638, MME-C 561/387/451
- C12: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: MME-P 1714/1520/1617, MME-C 561/348/485
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: model names, parameter counts, total ~332M
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: training datasets, learning rates, 4-bit nf4 quantization, beam search n=3
- C19: verdict=partial score=0.5 depth=1 slides=[9, 12] critical=False
  - missing: larger open-source model comparison, POPE/HallusionBench performance

## Evidence diagnostics

- C06: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 2]
- C07: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[9, 2]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10, 3]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]

## Faithfulness diagnostics

- [supported] Current LLVMs rely solely on LLM backbone capacity for visual tasks
- [supported] Current LLVMs overlook detailed scene understanding from CV models
- [supported] Current LLVMs miss real-world capabilities: object existence, positions, relations, OCR
- [partial] MoAI outperforms all LLVMs in zero-shot VL benchmarks
  - category: omitted_qualifier
- [supported] MoAI leverages external CV models: panoptic segmentation (PS), open-world detection (OWOD), scene graph generation (SGG)
- [supported] MoAI uses two novel modules: MoAI-Compressor (aligns CV outputs) and MoAI-Mixer (blends three intelligences)
- [supported] MoAI excels in scene understanding dimensions (e.g., relations, OCR)
- [supported] Instruction tuning succeeded with Flan-T5, Flan-PaLM (language) and LLaVA, ShareGPT4V (vision-language)
- [supported] Scaling up models/datasets closes gap with closed-source models
- [supported] A key oversight in LLVM progress is that CV models' detailed scene understanding was ignored
- [supported] Traditional MoE experts emerge during training, whereas MoAI's MoE uses explicitly designed experts
- [supported] MoAI's MoE has 6 cross/self-attention modules: visual-auxiliary, visual-language, visual-visual, language-auxiliary, lan
- [supported] MoAI uses CLIP-L/14 as the vision encoder
- [supported] MoAI uses InternLM2-7B as the MLM backbone
- [supported] MoAI-Compressor converts 4 CV outputs into 64 tokens; MoAI-Mixer integrates 3 intelligences
- [supported] CV outputs are verbalized: PS giving bounding boxes + object names, OWOD giving open-world detections, SGG giving object
- [supported] MoAI-Compressor condenses the four CV outputs to 64 tokens (R^{d x 64})
- [supported] MoAI-Mixer has six expert modules per layer (visual: I_AUX, I_LANG, I_SELF; language: L_AUX, L_IMG, L_SELF) combined via
- [supported] MoAI uses LoRA for computational efficiency
- [partial] MoAI-7B leads in 7 of 9 zero-shot benchmarks
  - category: wrong_comparator
- [partial] MoAI-7B achieves MME-P of 1,714 (+12.5% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [partial] MoAI-7B achieves MM-Vet of 43.7% (+8.2% vs LLaVA1.5-7B)
  - category: wrong_comparator
- [supported] MoAI surpasses closed-source models
- [supported] No model scaling or dataset curation is needed for MoAI's performance
- [supported] Removing PS/OWOD reduces object existence performance (187 to 154)
- [CRITICAL] Removing SGG reduces relations performance (161 to 120)
  - category: fabrication
- [CRITICAL] Removing OCR reduces text recognition performance (77.6 to 54.0)
  - category: fabrication
- [supported] MoAI dominates in scene understanding tasks
- [supported] In the ablation, first training step gives 1,542 MME-P, second step 1,654, and combined training 1,714 (optimal)
- [supported] Top-3 expert selection yields 1,714 MME-P while Top-1 yields 1,588 (worse)
- [supported] Gating weight performance ranking: Trained > Uniform > Random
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
