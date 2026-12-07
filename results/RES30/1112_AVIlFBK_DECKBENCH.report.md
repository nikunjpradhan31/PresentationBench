# Evaluation Report — 1112_AVIlFBK_DECKBENCH

- paper_id: 1112_AVIlFBK
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:35:15.878106Z
- model: glm-5.3-flash | reference_hash: de8e382ae491
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.682 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.667 |
| EG (evidence grounding, gated) | 0.833 |
| SF (scientific faithfulness) | 0.943 |
| Critical errors | 2 |
| Depth fit | 0.863 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.966 |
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

- required claims: 18 | evidence claims: 7 | assertions: 44
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 815.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 4] critical=False
  - missing: Explicit statement that MLLM IQA potential remains largely unexplored
- C02: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: Dataset-annotation and evaluation-pipeline limitations in detail
- C03: verdict=complete score=1.0 depth=2 slides=[3, 5, 6] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 7] critical=False
- C05: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: Thurstone Case V model, MAP estimation, third option for comparable quality
- C07: verdict=complete score=1.0 depth=4 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: N=15/K=10 (FR), N=150 (NR), λ=0.01, ε=1, equal-weight linear fusion of two expert models
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All enumerated MLLM-HVS similarities and the justification argument
- C11: verdict=complete score=1.0 depth=3 slides=[7] critical=False
  - missing: Distribution of standard deviations shifting toward zero (minor detail)
- C12: verdict=partial score=0.5 depth=2 slides=[4, 9] critical=False
  - missing: Specific failure behaviors on multi-image analysis
- C13: verdict=complete score=1.0 depth=3 slides=[9, 12] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: GPT-4V under-performance with multiple-stimulus prompting, minimal impact of human score in contextual image
- C15: verdict=partial score=0.5 depth=2 slides=[9, 11] critical=False
  - missing: Consistent improvement across all three psychophysical protocols and nearly all attributes
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: TQD DISTS comparison (0.786 vs 0.911), Aug-KADID resilience
- C17: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: LIQE 0.781 baseline, PLCC values, explicit Q-Instruct vs LLaVA-v1.6 comparison
- C18: verdict=complete score=1.0 depth=1 slides=[9, 12] critical=False
- C19: verdict=complete score=1.0 depth=1 slides=[11] critical=False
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

- [supported] MLLMs offer accuracy for IQA via strong visual encoders enabling cross-validation across vision tasks.
- [supported] MLLMs' sequential processing resists imperceptible perturbations such as geometric transforms and texture resampling.
- [supported] MLLMs enable text-conditioned IQA for semantic regions and fine-grained attributes like color and exposure.
- [supported] Descriptive MLLM outputs are preferable to numerical scores for human-like IQA assessment.
- [supported] The study systematically explores 9 prompting systems made of 3 psychophysics methods x 3 NLP strategies.
- [supported] The study proposes a difficult sample selection method using expert IQA models as proxies.
- [supported] The study evaluates across 4 visual attributes: structural/textural distortions, geometry, and color.
- [supported] GPT-4V best matches human perception but struggles with fine-grained discrimination.
- [supported] FR-IQA models such as SSIM and LPIPS rely on image alignment.
- [supported] NR-IQA models such as NIQE and MANIQA have limited generalization.
- [supported] Prior MLLM IQA work (DepictQA, Q-Bench) focused on weakly-annotated datasets.
- [supported] Open-source MLLMs (LLaVA, MiniGPT-4) show limited IQA performance.
- [supported] Single-stimulus FR prompting compares the test image to a reference to produce a quality score in [0,100].
- [supported] Single-stimulus NR prompting requests a quality score from the test image alone.
- [supported] Double-stimulus prompting uses 2AFC pairwise comparison, a preference matrix, and ranking aggregation, and is reliable b
- [supported] Multiple-stimulus prompting simultaneously ranks L images via listwise pairwise comparisons and is efficient for gatheri
- [supported] Standard NLP prompting queries directly without examples, e.g., assigning a quality score in [0,100].
- [supported] Chain-of-thought prompting breaks IQA into sub-tasks (structure, texture, color).
- [supported] In-context prompting uses few-shot exemplars (e.g., 'First image: score 50 -> predict second image') and gives limited g
- [supported] The difficult sample selection goal is to identify samples causing MLLM errors with high diversity and consistency.
- [supported] The difficult sample selection is formulated as an optimization problem with variance normalization and a diversity term
- [supported] Variance normalization shifts sample uncertainty toward human consistency.
- [partial] FR datasets used are FR-KADID (structural), TQD (geometric), and SPCD (color); NR datasets are SPAQ (authentic distortio
  - category: omitted_qualifier
- [supported] MLLMs tested include open-source LLaVA-v1.6, mPLUG-Owl2, InternLM-XC2-VL and closed-source GPT-4V.
- [supported] Spearman's Rank Correlation Coefficient (SRCC) is the key evaluation metric.
- [supported] Single-stimulus prompting is optimal for open-source MLLMs due to limited multi-image analysis (e.g., LLaVA-v1.6-S SRCC 
- [CRITICAL] Double-stimulus CoT prompting is optimal for GPT-4V, achieving SRCC 0.830 on FR-KADID.
  - category: wrong_comparator
- [supported] In-context prompting hurts GPT-4V performance.
- [supported] No one-size-fits-all prompting system exists across MLLMs.
- [supported] GPT-4V matches FSIM on structural distortions in the difficult-sample FR scenario (SRCC 0.704 vs. 0.669).
- [CRITICAL] All models struggle with color differences (SPCD SRCC < 0.15).
  - category: scope_expansion
- [supported] GPT-4V outperforms MUSIQ/LIQE on SPAQ (SRCC 0.845 vs. 0.769).
- [supported] Fine-tuned Q-Instruct excels on AGIQA3K with SRCC 0.853.
- [supported] On FR-KADID, GPT-4V achieves SRCC 0.669 vs. DISTS at 0.647 (Table 2).
- [supported] On SPAQ, GPT-4V achieves SRCC 0.845 vs. MUSIQ at 0.769 (Table 3).
- [supported] Prompt engineering has not been optimized, presenting an opportunity for automatic tuning.
- [supported] The sampler requires human-rated datasets and is not scalable to unlabeled data.
- [supported] Textual responses are unquantified, lacking correctness/consistency metrics.
- [supported] Fine-tuning MLLMs risks catastrophic forgetting of visual reasoning.
- [supported] Chain-of-thought enables IQA as a higher-level task.
- [supported] Different MLLMs require tailored prompting systems, necessitating re-evaluation of recent claims.
- [supported] GPT-4V is state-of-the-art but weak in fine-grained discrimination.
- [supported] Difficult sample selection is essential for meaningful MLLM evaluation.
- [supported] Future work is proposed on active continual learning for IQA-specific adaptation.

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
