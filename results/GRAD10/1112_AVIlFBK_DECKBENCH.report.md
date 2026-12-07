# Evaluation Report — 1112_AVIlFBK_DECKBENCH

- paper_id: 1112_AVIlFBK
- profile_id: GRAD10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:37:48.616191Z
- model: glm-5.3-flash | reference_hash: de8e382ae491
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.682 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.667 |
| EG (evidence grounding, gated) | 0.833 |
| SF (scientific faithfulness) | 0.913 |
| Critical errors | 3 |
| Depth fit | 0.989 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.997 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.500 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.453 |
| Words / slide | 67.917 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.900 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 18 | evidence claims: 7 | assertions: 46
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 815.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 3, 4] critical=False
  - missing: Explicit statement that MLLM potential for IQA is largely unexplored
- C02: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: The four specific limitations in instruction, screening, aggregation, and evaluation against reference descriptions
- C03: verdict=complete score=1.0 depth=1 slides=[3, 5, 6] critical=False
- C04: verdict=complete score=1.0 depth=1 slides=[3, 7] critical=False
- C05: verdict=partial score=0.5 depth=1 slides=[5] critical=False
  - missing: Third 'comparable' judgment option, Maximum a posteriori estimation under Thurstone Case V
- C07: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: N=15/K=10 (FR) and N=150 (NR) values, λ=0.01 and ε=1 values, Equal-weight linear fusion of two top expert models
- C10: verdict=partial score=0.5 depth=1 slides=[1, 2, 5] critical=False
  - missing: The stated MLLM-HVS similarities and the argument that they justify psychophysics-based prompting
- C11: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Empirical distribution evidence showing shift toward zero under same sample diversity
- C12: verdict=partial score=0.5 depth=2 slides=[4, 9] critical=False
  - missing: Quantitative evidence of FR failure regardless of prompting system, Irrelevant text generation, LLaVA-v1.6/mPLUG-Owl2 disregarding second image
- C13: verdict=complete score=1.0 depth=2 slides=[9] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Poor GPT-4V performance with multiple-stimulus prompting, Minimal impact of human quality score in contextual image
- C15: verdict=partial score=0.5 depth=2 slides=[9, 3] critical=False
  - missing: Consistency across all three protocols and nearly all attributes, Explanation about breaking task into subtasks and integrating broader information
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: TQD difficult results: GPT-4V 0.786 vs DISTS 0.911, Explicit GPT-4V SPCD SRCC 0.122
- C17: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: LIQE baseline 0.781 and PLCC values, Q-Instruct comparison against LLaVA-v1.6 specifically
- C18: verdict=complete score=1.0 depth=1 slides=[9, 12] critical=False
- C19: verdict=complete score=1.0 depth=1 slides=[11] critical=False
- C20: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: Instruction tuning not explored as a stated limitation

## Evidence diagnostics

- C11: P=0.0 R=1.0 A=1.0 I=0.0 -> e=0.00 slides=[7]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 9]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 9]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6, 9]
- C15: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[6, 9, 11]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 8, 10]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 10]

## Faithfulness diagnostics

- [supported] Strong visual encoders enable cross-validation across vision tasks
- [supported] Sequential processing resists imperceptible perturbations (geometric transforms, texture resampling)
- [supported] Text-conditioned IQA enables assessment of semantic regions and fine-grained attributes (color, exposure)
- [supported] Descriptive outputs are preferred over numerical scores for human-like assessment (interpretability)
- [supported] The study systematically explores 9 prompting systems (3 psychophysics × 3 NLP strategies)
- [supported] A difficult sample selection method is proposed using expert IQA models as proxies
- [partial] Evaluation covers 4 visual attributes: structural/textural distortions, geometry, color
  - category: omitted_qualifier
- [supported] GPT-4V best matches human perception but struggles with fine-grained discrimination
- [supported] FR-IQA models such as SSIM and LPIPS rely on image alignment
- [supported] NR-IQA models such as NIQE and MANIQA have limited generalization
- [supported] Prior MLLM IQA work focused on weakly-annotated datasets (DepictQA, Q-Bench)
- [supported] Open-source MLLMs (LLaVA, MiniGPT-4) show limited IQA performance
- [supported] Single-stimulus FR prompting compares test image to reference for a quality score in [0,100]; NR prompts direct quality 
- [supported] Double-stimulus prompting uses pairwise comparison (2AFC) → preference matrix → ranking aggregation
- [supported] Double-stimulus 2AFC is reliable but has O(M²) complexity
- [supported] Multiple-stimulus prompting simultaneously ranks L images via listwise pairwise comparisons and is efficient for gatheri
- [supported] Standard prompting directly queries without examples (e.g., "Assign quality score [0,100]")
- [supported] Chain-of-thought prompting breaks IQA into sub-tasks (structure, texture, color)
- [supported] In-context prompting uses few-shot exemplars
- [supported] In-context prompting yields limited gains for open-source MLLMs
- [supported] Difficult sample selection's goal is to identify samples causing MLLM errors with high diversity/consistency
- [supported] The difficult sample selection is formulated as an optimization problem maximizing variance-normalized error plus a dive
- [supported] Variance normalization shifts sample uncertainty toward human consistency
- [partial] FR datasets used: FR-KADID (structural), TQD (geometric), SPCD (color)
  - category: omitted_qualifier
- [partial] NR datasets used: SPAQ (authentic distortions), AGIQA3K (AI artifacts)
  - category: omitted_qualifier
- [supported] MLLMs tested: open-source LLaVA-v1.6, mPLUG-Owl2, InternLM-XC2-VL; closed-source GPT-4V
- [supported] Key evaluation metric is Spearman's Rank Correlation Coefficient (SRCC)
- [supported] Single-stimulus prompting is optimal for open-source MLLMs due to limited multi-image analysis; e.g., LLaVA-v1.6-S achie
- [CRITICAL] Double-stimulus CoT is optimal for GPT-4V, achieving SRCC 0.830 on FR-KADID
  - category: wrong_comparator
- [supported] In-context prompting hurts GPT-4V performance
- [supported] No "one-size-fits-all" prompting system exists across MLLMs
- [CRITICAL] GPT-4V performs comparably to FSIM on structural distortions (SRCC 0.704 vs. 0.669)
  - category: wrong_comparator
- [CRITICAL] All models struggle with color differences (SPCD: SRCC <0.15)
  - category: scope_expansion
- [supported] GPT-4V outperforms MUSIQ/LIQE on SPAQ (SRCC 0.845 vs. 0.769)
- [supported] Q-Instruct (fine-tuned) excels on AGIQA3K (SRCC 0.853)
- [supported] Table 2: FR-KADID SRCC comparison GPT-4V 0.669 vs. DISTS 0.647
- [supported] Table 3: SPAQ SRCC GPT-4V 0.845 vs. MUSIQ 0.769
- [supported] Prompt engineering is not optimized, offering opportunity for automatic tuning
- [supported] The sampler requires human-rated datasets and is not scalable to unlabeled data
- [supported] Textual responses are unquantified (no correctness/consistency metrics)
- [supported] Fine-tuning risks catastrophic forgetting of visual reasoning
- [supported] Chain-of-thought enables IQA as a higher-level task
- [supported] Different MLLMs require tailored prompting systems (re-evaluating recent claims)
- [supported] GPT-4V is state-of-the-art but weak in fine-grained discrimination
- [supported] Difficult sample selection is essential for meaningful MLLM evaluation
- [supported] Future work: active continual learning for IQA-specific adaptation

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
