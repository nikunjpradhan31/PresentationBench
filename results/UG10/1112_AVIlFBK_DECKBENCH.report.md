# Evaluation Report — 1112_AVIlFBK_DECKBENCH

- paper_id: 1112_AVIlFBK
- profile_id: UG10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:12:35.254496Z
- model: glm-5.3-flash | reference_hash: de8e382ae491
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.750 |
| Essential claim recall | 0.750 |
| Unweighted required coverage | 0.722 |
| EG (evidence grounding, gated) | 0.833 |
| SF (scientific faithfulness) | 0.919 |
| Critical errors | 3 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.750 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.750 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.453 |
| Words / slide | 67.917 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.900 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 18 | evidence claims: 7 | assertions: 37
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 815.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 3] critical=False
  - missing: Explicit statement that MLLM potential for IQA is largely unexplored
- C02: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: Specific annotation and evaluation limitations of description-based benchmarks
- C03: verdict=complete score=1.0 depth=1 slides=[3, 5, 6] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 7] critical=False
- C05: verdict=partial score=0.5 depth=1 slides=[5] critical=False
  - missing: Third 'comparable' option, Thurstone Case V model, MAP estimation
- C07: verdict=complete score=1.0 depth=1 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: Parameter values λ=0.01, ε=1, N=15/K=10 FR, N=150 NR, Equal-weight fusion of two expert models
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Entire MLLM/HVS similarity argument
- C11: verdict=complete score=1.0 depth=1 slides=[7] critical=False
  - missing: Exact characterization as a shift toward zero in the empirical distribution of standard deviations
- C12: verdict=complete score=1.0 depth=2 slides=[4, 9] critical=False
  - missing: Specific failure modes (irrelevant text, disregarding second image by LLaVA-v1.6/mPLUG-Owl2)
- C13: verdict=complete score=1.0 depth=1 slides=[9] critical=False
- C14: verdict=partial score=0.5 depth=1 slides=[6, 9] critical=False
  - missing: GPT-4V poor performance with multiple-stimulus prompting, Human quality score in contextual image has minimal impact
- C15: verdict=partial score=0.5 depth=1 slides=[6, 9] critical=False
  - missing: Consistency across all three protocols and nearly all attributes, Mechanism (decomposition into sub-tasks, broader physical/geometrical/semantic information)
- C16: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: Aug-KADID result, TQD GPT-4V 0.786 vs DISTS 0.911
- C17: verdict=complete score=1.0 depth=1 slides=[10] critical=False
  - missing: PLCC values (0.843, 0.817, 0.752)
- C18: verdict=complete score=1.0 depth=1 slides=[9, 12] critical=False
  - missing: Explicit statement that prior comparisons did not give GPT-4V its optimal prompting system
- C19: verdict=complete score=1.0 depth=1 slides=[11] critical=False
- C20: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: No instruction tuning of MLLMs for IQA explored

## Evidence diagnostics

- C11: P=0.0 R=1.0 A=1.0 I=0.0 -> e=0.00 slides=[7]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 9]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 9]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6, 9]
- C15: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[6, 9, 11]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 8, 10]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8, 10]

## Faithfulness diagnostics

- [supported] MLLMs are motivated for IQA by accuracy, robustness, flexibility, and interpretability advantages
- [supported] The study systematically explores 9 prompting systems (3 psychophysics × 3 NLP strategies)
- [supported] The study proposes a difficult sample selection method using expert IQA models as proxies
- [supported] A key takeaway is that GPT-4V best matches human perception but struggles with fine-grained discrimination
- [supported] FR-IQA models like SSIM and LPIPS rely on image alignment
- [supported] NR-IQA models like NIQE and MANIQA have limited generalization
- [supported] Prior MLLM IQA work focused on weakly-annotated datasets (DepictQA, Q-Bench)
- [supported] Open-source MLLMs (LLaVA, MiniGPT-4) show limited IQA performance
- [supported] Single-stimulus prompting compares test image to reference (FR) or scores directly from test image alone (NR)
- [supported] Double-stimulus prompting uses pairwise comparison (2AFC) producing a preference matrix aggregated into a ranking, relia
- [supported] Multiple-stimulus prompting performs simultaneous ranking of L images via listwise pairwise comparisons, efficient for g
- [supported] Standard NLP prompting is a direct query without examples
- [supported] Chain-of-thought prompting breaks IQA into sub-tasks (structure, texture, color)
- [supported] In-context (few-shot) prompting gives limited gains for open-source MLLMs
- [supported] Difficult sample selection identifies samples causing MLLM errors with high diversity/consistency via an optimization ob
- [supported] Variance normalization shifts sample uncertainty toward human consistency
- [supported] Experiments use FR-KADID (structural), TQD (geometric), SPCD (color), SPAQ (authentic distortions), AGIQA3K (AI artifact
- [supported] Tested MLLMs are open-source LLaVA-v1.6, mPLUG-Owl2, InternLM-XC2-VL and closed-source GPT-4V
- [supported] Spearman's Rank Correlation Coefficient (SRCC) is the key evaluation metric
- [supported] Single-stimulus prompting is optimal for open-source MLLMs due to limited multi-image analysis (e.g., LLaVA-v1.6-S SRCC 
- [CRITICAL] Double-stimulus CoT prompting is optimal for GPT-4V, achieving SRCC 0.830 on FR-KADID
  - category: wrong_comparator
- [partial] In-context prompting hurts GPT-4V performance
  - category: omitted_qualifier
- [supported] There is no one-size-fits-all prompting system across MLLMs
- [CRITICAL] GPT-4V ≈ FSIM on structural distortions (SRCC 0.704 vs. 0.669)
  - category: wrong_comparator
- [CRITICAL] All models struggle with color differences (SPCD: SRCC <0.15)
  - category: scope_expansion
- [supported] GPT-4V outperforms MUSIQ/LIQE on SPAQ (SRCC 0.845 vs. 0.769)
- [supported] Q-Instruct (fine-tuned) excels on AGIQA3K (SRCC 0.853)
- [supported] FR-KADID comparison shows GPT-4V 0.669 vs. DISTS 0.647 SRCC
- [supported] Prompt engineering is not optimized, with opportunity for automatic tuning
- [supported] The sampler requires human-rated datasets, not scalable to unlabeled data
- [supported] Textual responses are unquantified (no correctness/consistency metrics)
- [supported] Fine-tuning risks catastrophic forgetting of visual reasoning
- [supported] Chain-of-thought enables IQA as a higher-level task
- [supported] Different MLLMs require tailored prompting systems (re-evaluating recent claims)
- [supported] GPT-4V is state-of-the-art but weak in fine-grained discrimination
- [supported] Difficult sample selection is essential for meaningful MLLM evaluation
- [supported] Future work is active continual learning for IQA-specific adaptation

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
