# Evaluation Report — 1112_AVIlFBK_DECKBENCH

- paper_id: 1112_AVIlFBK
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:23:23.681280Z
- model: glm-5.3-flash | reference_hash: de8e382ae491
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.659 |
| Essential claim recall | 0.500 |
| Unweighted required coverage | 0.639 |
| EG (evidence grounding, gated) | 0.833 |
| SF (scientific faithfulness) | 0.930 |
| Critical errors | 5 |
| Depth fit | 0.946 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.987 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.417 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.453 |
| Words / slide | 67.917 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.900 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 18 | evidence claims: 7 | assertions: 43
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 815.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 4] critical=False
  - missing: Explicit statement that MLLM potential for IQA remains largely unexplored
- C02: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: Limitations in instructing human subjects, Outlier description screening, Aggregation of inconsistent descriptions, Comparison against reference descriptions
- C03: verdict=complete score=1.0 depth=2 slides=[3, 5, 6] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 7] critical=False
  - missing: Explicit mention of uncertainty term (only implicit via variance normalization)
- C05: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: Third option for comparable quality, MAP estimation, Thurstone Case V model
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: FR N=15, K=10, NR N=150, lambda=0.01, epsilon=1 values, Equal-weight linear fusion of two top-performing expert models
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: MLLM/HVS similarity argument, Justification for psychophysical procedures as prompting strategies
- C11: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: Empirical distribution figure/evidence of std shift toward zero, Qualification 'under the same level of sample diversity'
- C12: verdict=partial score=0.5 depth=2 slides=[4, 8, 9] critical=False
  - missing: Irrelevant text generation and ignoring the second image by LLaVA-v1.6/mPLUG-Owl2, 'On uniformly sampled images' qualification, Explicit 'regardless of prompting system' scope
- C13: verdict=complete score=1.0 depth=3 slides=[9] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Poor GPT-4V performance under multiple-stimulus prompting, Minimal impact of including human quality score in contextual image
- C15: verdict=partial score=0.5 depth=2 slides=[6, 9] critical=False
  - missing: Consistency across all three protocols, 'Nearly all visual attributes' scope, Mechanistic explanation
- C16: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: DISTS SRCC 0.911 on TQD, Aug-KADID result, 'On difficult samples selected by attacking expert IQA models' qualification
- C17: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: LIQE SRCC 0.781, PLCC values (0.843, 0.817, 0.752), Explicit 'difficult NR data' qualification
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

- [CRITICAL] The paper is a comprehensive study of multimodal large language models for image quality assessment by Tianhe Wu, Kede M
  - category: fabrication
- [supported] Strong visual encoders in MLLMs enable cross-validation across vision tasks, motivating their use for IQA accuracy.
- [supported] Sequential processing in MLLMs resists imperceptible perturbations such as geometric transforms and texture resampling.
- [supported] MLLMs offer flexibility via text-conditioned IQA for semantic regions and fine-grained attributes like color and exposur
- [supported] Descriptive MLLM outputs are more interpretable for human-like assessment than numerical scores.
- [supported] The study systematically explores 9 prompting systems (3 psychophysics × 3 NLP strategies).
- [supported] The study proposes a difficult sample selection method using expert IQA models as proxies.
- [supported] The study evaluates across 4 visual attributes (structural/textural distortions, geometry, color).
- [supported] GPT-4V best matches human perception but struggles with fine-grained discrimination.
- [supported] FR-IQA models such as SSIM and LPIPS rely on image alignment.
- [supported] NR-IQA models such as NIQE and MANIQA have limited generalization.
- [supported] Prior MLLM IQA work focused on weakly-annotated datasets (DepictQA, Q-Bench).
- [supported] Open-source MLLMs (LLaVA, MiniGPT-4) show limited IQA performance.
- [supported] Single-stimulus prompting comprises FR (compare test image to reference, quality score in [0,100]) and NR (direct qualit
- [supported] Double-stimulus prompting uses pairwise comparison (2AFC) producing a preference matrix and ranking aggregation, reliabl
- [supported] Multiple-stimulus prompting simultaneously ranks L images via listwise pairwise comparisons, efficient for gathering par
- [supported] Standard NLP prompting gives a direct query without examples (e.g., assign quality score [0,100]).
- [supported] Chain-of-thought prompting breaks IQA into sub-tasks such as structure, texture, and color.
- [supported] In-context prompting uses few-shot exemplars and yields limited gains for open-source MLLMs.
- [supported] The difficult sample selection goal is to identify samples causing MLLM errors with high diversity and consistency via a
- [supported] Variance normalization in the sampler shifts sample uncertainty toward human consistency.
- [supported] FR datasets used: FR-KADID (structural), TQD (geometric), SPCD (color).
- [supported] NR datasets used: SPAQ (authentic distortions), AGIQA3K (AI artifacts).
- [supported] MLLMs tested include open-source LLaVA-v1.6, mPLUG-Owl2, InternLM-XC2-VL and closed-source GPT-4V.
- [supported] The key evaluation metric is Spearman's Rank Correlation Coefficient (SRCC).
- [supported] Single-stimulus prompting is optimal for open-source MLLMs with limited multi-image analysis; e.g., LLaVA-v1.6-S achieve
- [CRITICAL] Double-stimulus CoT prompting is optimal for GPT-4V, achieving SRCC 0.830 on FR-KADID.
  - category: fabrication
- [CRITICAL] In-context prompting hurts GPT-4V performance.
  - category: omitted_qualifier
- [supported] No one-size-fits-all prompting system exists across MLLMs.
- [CRITICAL] On structural distortions, GPT-4V performs comparably to FSIM (SRCC 0.704 vs. 0.669).
  - category: wrong_comparator
- [CRITICAL] All models struggle with color differences on SPCD (SRCC <0.15).
  - category: wrong_comparator
- [supported] GPT-4V outperforms MUSIQ/LIQE on SPAQ (SRCC 0.845 vs. 0.769).
- [supported] Fine-tuned Q-Instruct excels on AGIQA3K (SRCC 0.853).
- [supported] Table 2 shows GPT-4V SRCC 0.669 vs. DISTS 0.647 on FR-KADID; Table 3 shows GPT-4V 0.845 vs. MUSIQ 0.769 on SPAQ.
- [supported] Prompt engineering was not optimized, offering an opportunity for automatic tuning.
- [supported] The sampler requires human-rated datasets and is not scalable to unlabeled data.
- [supported] Textual responses are unquantified, with no correctness/consistency metrics.
- [supported] Fine-tuning risks catastrophic forgetting of visual reasoning.
- [supported] Chain-of-thought enables IQA as a higher-level task.
- [supported] Different MLLMs require tailored prompting systems, requiring re-evaluation of recent claims.
- [supported] GPT-4V is state-of-the-art but weak in fine-grained discrimination.
- [supported] Difficult sample selection is essential for meaningful MLLM evaluation.
- [supported] Future work involves active continual learning for IQA-specific adaptation.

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
