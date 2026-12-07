# Evaluation Report — 23770_DECKBENCH

- paper_id: 23770
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:37:07.594986Z
- model: glm-5.3-flash | reference_hash: cfb12a80076e
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.803 |
| Essential claim recall | 0.600 |
| Unweighted required coverage | 0.794 |
| EG (evidence grounding, gated) | 0.294 |
| SF (scientific faithfulness) | 0.963 |
| Critical errors | 2 |
| Depth fit | 0.967 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.992 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.542 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.610 |
| Words / slide | 73.167 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.625 |
| CA delta (deck - prior) | 0.583 |

- required claims: 17 | evidence claims: 7 | assertions: 27
- slides: 12 (max 25)
- target w/s: 120.0 | word_count: 878.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[11, 3] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[3, 12] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[5, 10, 12] critical=False
- C05: verdict=complete score=1.0 depth=4 slides=[4] critical=False
- C06: verdict=complete score=1.0 depth=4 slides=[5] critical=False
  - missing: Explicit statement of 'preventing collapse' purpose, hyperparameter symbol λ_div
- C07: verdict=partial score=0.5 depth=3 slides=[5] critical=False
  - missing: Margin version of L_cons (Eq. 6) and condition of explicit preference degree y_pref
- C09: verdict=complete score=1.0 depth=4 slides=[3, 6] critical=False
- C10: verdict=complete score=1.0 depth=4 slides=[7] critical=False
  - missing: Explicit listing of all four datasets (only CoLA and SMS Spam shown as examples)
- C11: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: 7.59% relative test error reduction versus vanilla training
- C12: verdict=partial score=0.5 depth=3 slides=[8, 9, 12] critical=True
  - missing: Clear attribution of the 6.09% ECE result (extractive on Slide 8, subjective on Slide 12), DynaSent-R2 experimental conditions (7.5k task labels, 5k preference labels)
- C13: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: Lowest L1 distance to soft labels result
- C14: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: Offensive dataset result 77.81% vs 75.88%, Ablation showing each P2C component contributes
- C15: verdict=partial score=0.5 depth=2 slides=[9, 10] critical=False
  - missing: Results for generative and extractive preferences on hard samples, Additional task labels improving easy samples
- C16: verdict=complete score=1.0 depth=3 slides=[9] critical=False
  - missing: ResNet-18 from scratch baseline detail (minor)
- C19: verdict=complete score=1.0 depth=3 slides=[5, 10] critical=False
- C20: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: Specific cost figures: $1.6 per 10 subjective samples and $8.0 per 5,000 GPT-3 samples

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7, 12]
- C11: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8, 12]
- C12: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8, 9, 12]
- C13: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C14: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[5, 8]
- C15: P=1.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[9, 10]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]

## Faithfulness diagnostics

- [supported] Current NLP success relies on costly human-annotated benchmarks and new data collection is expensive with marginal accur
- [supported] The approach uses task-specific preferences between input text pairs as auxiliary signal, enabling pair-wise comparison 
- [supported] Three preference collection methods: generative via LLMs (e.g., GPT-3), extractive from existing annotation records, and
- [supported] Preference labels take values in {0, 1, 0.5} and are modeled via a preference predictor with a preference loss
- [supported] P2C uses multi-task learning with a classification head plus multiple preference heads (T=3) and diversity regularizatio
- [supported] P2C uses consistency regularization so preferred samples should have higher classification confidence.
- [supported] P2C uses informative sampling based on disagreement and inconsistency.
- [supported] Generative preferences use GPT-3 API prompts (medium cost) with N random pairs per dataset.
- [supported] Extractive preferences come from annotation records such as voting scores, with N^2 pairs possible and free.
- [supported] Subjective preferences collect 5,000 pairs via crowd workers at high cost and provide the most accurate signal.
- [supported] Generative preference yields 11.55% average relative test error reduction vs. Vanilla and outperforms GPT-3 few-shot bas
- [supported] Generative preference improves calibration (lower ECE).
- [supported] CoLA: 65.4±1.0 MCC vs. 63.7±1.0 Vanilla; SMS Spam: 97.4±0.4 bAcc vs. 96.9±0.3 Vanilla.
- [supported] Extractive preference yields 4.27% average relative error reduction vs. best baselines and outperforms all disagreement 
- [supported] Extractive preference performs best on all 6 datasets (e.g., DynaSent-R2: 73.06% vs. 71.23% Vanilla).
- [CRITICAL] Extractive preference lowers ECE (6.09% vs. 9.19% for same label count) and better aligns with annotators.
  - category: omitted_qualifier
- [CRITICAL] Subjective preference achieves best performance (71.74% Acc) with highest improvement on hard samples (Acc_hard up 6.09%
  - category: fabrication
- [supported] 5,000 generative preference labels outperform 5,000 additional task labels.
- [supported] Cross-domain validation on image classification (SUN Attribute) shows 6.66% average error reduction, showing preference 
- [supported] Classifier confidence aligns with preference (Fig 1b), calibration improves (Fig 3c), and hard sample accuracy improves 
- [supported] P2C jointly optimizes task and preference learning, with consistency regularization bridging the two tasks.
- [supported] Preference learning is dominant in RL/generation (e.g., RLHF) but under-explored for classification.
- [supported] Learning-to-rank focuses on ranking lists rather than pairwise comparisons; P2C transforms classification into preferenc
- [supported] Previous auxiliary annotation work used soft labels, filtering, and weighting; P2C uses new annotation via pairwise pref
- [supported] Core contribution: task-specific pairwise preferences as auxiliary annotation and the P2C framework for joint classifica
- [supported] Key results: 11.55% error reduction (generative), 4.27% error reduction (extractive), 6.09% ECE (subjective).
- [supported] Broader impact: new annotation paradigm for benchmarks, free value from existing datasets, cost-effective alternative to

## Comprehension QA

- [question_only] Q01: grade=0.0 grounded=False
- [question_only] Q02: grade=0.0 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [question_only] Q04: grade=0.0 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
