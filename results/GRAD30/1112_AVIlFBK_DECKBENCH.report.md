# Evaluation Report — 1112_AVIlFBK_DECKBENCH

- paper_id: 1112_AVIlFBK
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:43:24.022593Z
- model: glm-5.3-flash | reference_hash: de8e382ae491
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.682 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.667 |
| EG (evidence grounding, gated) | 0.833 |
| SF (scientific faithfulness) | 0.927 |
| Critical errors | 2 |
| Depth fit | 0.926 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.982 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.500 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.566 |
| Words / slide | 67.917 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.900 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 18 | evidence claims: 7 | assertions: 41
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 815.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 3] critical=False
  - missing: Explicit statement of largely unexplored potential
- C02: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: Specific annotation and evaluation limitations listed in the claim
- C03: verdict=complete score=1.0 depth=2 slides=[3, 5, 6] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 7] critical=False
  - missing: Explicit mention of diversity and uncertainty considerations appears partly (diversity/consistency on Slide 7)
- C05: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: Third comparable-quality option, Thurstone Case V, MAP estimation
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: N=15, K=10 (FR), N=150 (NR), λ=0.01, ε=1, Equal-weight fusion of two top-performing expert models
- C10: verdict=partial score=0.5 depth=2 slides=[2] critical=False
  - missing: Explicit MLLM–HVS similarity framing, Justification for using psychophysical procedures as prompting strategies
- C11: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Visual/quantitative evidence of the standard-deviation distribution shift, Same sample diversity qualification
- C12: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Irrelevant text generation, Specific failure of LLaVA/mPLUG-Owl2 disregarding second image, Explicit 'regardless of prompting system' coverage
- C13: verdict=complete score=1.0 depth=3 slides=[9] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Poor GPT-4V multiple-stimulus performance, Minimal impact of human score in contextual image
- C15: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Consistency across all three protocols, Nearly all visual attributes, Mechanistic rationale (sub-task decomposition, broader information)
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: TQD SRCC 0.786 vs DISTS 0.911, Aug-KADID resilience, GPT-4V SPCD SRCC 0.122
- C17: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: PLCC figures (0.843 vs 0.817/0.752), Direct Q-Instruct vs LLaVA-v1.6 comparison
- C18: verdict=complete score=1.0 depth=1 slides=[12] critical=False
- C19: verdict=complete score=1.0 depth=2 slides=[11] critical=False
- C20: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: Instruction tuning of MLLMs for IQA not explored

## Evidence diagnostics

- C11: P=0.0 R=1.0 A=1.0 I=0.0 -> e=0.00 slides=[7]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 9]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 9]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6, 9]
- C15: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[6, 9, 11]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 8, 10]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 10]

## Faithfulness diagnostics

- [supported] Strong visual encoders in MLLMs enable cross-validation across vision tasks for IQA accuracy
- [supported] Sequential processing in MLLMs resists imperceptible perturbations such as geometric transforms and texture resampling
- [supported] MLLMs offer flexibility for text-conditioned IQA covering semantic regions and fine-grained attributes like color and ex
- [supported] Descriptive MLLM outputs are better than numerical scores for human-like assessment (interpretability)
- [supported] The study explores 9 prompting systems (3 psychophysics methods × 3 NLP strategies)
- [supported] The study proposes a difficult sample selection method using expert IQA models as proxies
- [supported] Evaluation covers 4 visual attributes: structural/textural distortions, geometry, and color
- [supported] GPT-4V best matches human perception but struggles with fine-grained discrimination
- [supported] FR-IQA models like SSIM and LPIPS rely on image alignment
- [supported] NR-IQA models like NIQE and MANIQA have limited generalization
- [supported] Prior MLLM IQA work focused on weakly-annotated datasets (DepictQA, Q-Bench)
- [supported] Open-source MLLMs (LLaVA, MiniGPT-4) show limited IQA performance
- [supported] Single-stimulus FR prompting compares test image to reference for a quality score in [0,100]; NR prompts a direct score 
- [supported] Double-stimulus prompting uses pairwise comparison (2AFC) producing a preference matrix aggregated into rankings, reliab
- [supported] Multiple-stimulus prompting simultaneously ranks L images via listwise pairwise comparisons and is efficient for gatheri
- [supported] Standard NLP prompting is a direct query without examples
- [supported] Chain-of-thought prompting breaks IQA into sub-tasks (structure, texture, color)
- [supported] In-context prompting uses few-shot exemplars but gives limited gains for open-source MLLMs
- [supported] Difficult sample selection aims to identify samples causing MLLM errors with high diversity/consistency via an optimizat
- [supported] Variance normalization shifts sample uncertainty toward human consistency in the sample selection optimization
- [CRITICAL] FR datasets used: FR-KADID (structural), TQD (geometric), SPCD (color); NR datasets: SPAQ (authentic distortions), AGIQA
  - category: omitted_qualifier
- [supported] MLLMs tested: open-source LLaVA-v1.6, mPLUG-Owl2, InternLM-XC2-VL, and closed-source GPT-4V
- [supported] Spearman's Rank Correlation Coefficient (SRCC) is the key evaluation metric
- [supported] Single-stimulus prompting is optimal for open-source MLLMs due to limited multi-image analysis (e.g., LLaVA-v1.6-S: SRCC
- [CRITICAL] Double-stimulus CoT prompting is optimal for GPT-4V, achieving SRCC 0.830 on FR-KADID
  - category: wrong_comparator
- [partial] In-context prompting hurts GPT-4V performance
- [supported] No one-size-fits-all prompting system exists across MLLMs
- [supported] GPT-4V performs comparably to FSIM on structural distortions (SRCC 0.704 vs. 0.669)
- [partial] All models struggle with color differences (SPCD: SRCC <0.15)
- [supported] GPT-4V outperforms MUSIQ/LIQE on SPAQ (SRCC 0.845 vs. 0.769)
- [supported] Q-Instruct (fine-tuned) excels on AGIQA3K with SRCC 0.853
- [supported] On FR-KADID, GPT-4V achieves SRCC 0.669 vs. DISTS 0.647
- [supported] Prompt engineering was not optimized, offering opportunities for automatic tuning
- [supported] The sampler requires human-rated datasets and is not scalable to unlabeled data
- [supported] Textual MLLM responses are unquantified, lacking correctness/consistency metrics
- [supported] Fine-tuning risks catastrophic forgetting of visual reasoning
- [supported] Chain-of-thought enables IQA as a higher-level task
- [supported] Different MLLMs require tailored prompting systems, necessitating re-evaluation of recent claims
- [supported] GPT-4V is state-of-the-art for IQA but weak in fine-grained discrimination
- [partial] Difficult sample selection is essential for meaningful MLLM evaluation
- [supported] Future work will pursue active continual learning for IQA-specific adaptation

## Comprehension QA

- [question_only] Q01: grade=0.0 grounded=False
- [question_only] Q02: grade=0.0 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [deck] Q01: grade=0.0 grounded=True
- [deck] Q02: grade=0.5 grounded=True
- [deck] Q03: grade=0.5 grounded=True
- [source_paper] Q01: grade=1.0 grounded=False
- [source_paper] Q02: grade=1.0 grounded=False
- [source_paper] Q03: grade=1.0 grounded=False
