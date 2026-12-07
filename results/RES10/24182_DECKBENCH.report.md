# Evaluation Report — 24182_DECKBENCH

- paper_id: 24182
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T23:26:19.437412Z
- model: glm-5.3-flash | reference_hash: f53debc356df
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.633 |
| Essential claim recall | 0.571 |
| Unweighted required coverage | 0.605 |
| EG (evidence grounding, gated) | 0.688 |
| SF (scientific faithfulness) | 0.907 |
| Critical errors | 3 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 0.714 |
| Weighted claim efficiency (w/slide) | 2.036 |
| Redundancy ratio (5-gram overlap) | 0.001 |
| Information density | 0.431 |
| Words / slide | 64.714 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.600 |
| Visual quality | 0.800 |
| CA (comprehension answerability) | 0.667 |
| CA delta (deck - prior) | 0.333 |

- required claims: 19 | evidence claims: 7 | assertions: 27
- slides: 14 (max 10)
- target w/s: 150.0 | word_count: 906.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[1, 2, 3] critical=False
- C02: verdict=partial score=0.5 depth=2 slides=[2, 5] critical=False
  - missing: Inspiration from static image methods
- C03: verdict=complete score=1.0 depth=2 slides=[6, 8, 10] critical=False
- C04: verdict=partial score=0.5 depth=2 slides=[2] critical=False
  - missing: Tuning W/sigma_max does not resolve the problem
- C05: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[6, 11] critical=False
  - missing: Explicit 'weighted sum over time steps' description
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[2] critical=False
  - missing: Explicit link of locality assumption to computer vision
- C10: verdict=partial score=0.5 depth=3 slides=[7, 8] critical=False
  - missing: Number of time series (1000)
- C11: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: AUP=0.885 and std devs, AUP lower than Lime/DeepLift/IG qualifier
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Entire lambda hyperparameter ablation
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Preservation vs deletion comparison entirely
- C14: verdict=partial score=0.5 depth=3 slides=[9, 10, 11] critical=False
  - missing: 20% masking proportion
- C15: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: Accuracy values, Zeros-replacement metric values, 5-fold averaging
- C16: verdict=partial score=0.5 depth=3 slides=[11] critical=True
  - missing: Bi-GRU zeros-replacement CE=0.109, Clear support that unidirectional beats bidirectional
- C17: verdict=partial score=0.5 depth=2 slides=[12] critical=False
  - missing: Large inter-patient variability in feature importance
- C18: verdict=complete score=1.0 depth=2 slides=[12] critical=False
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Comparison to decision tree / average vs instance-wise interpretability
- C20: verdict=complete score=1.0 depth=2 slides=[14] critical=False

## Evidence diagnostics

- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[6]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9, 10]
- C16: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[11]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[12]
- C18: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[12]

## Faithfulness diagnostics

- [supported] Fixed perturbations (Gaussian blur/average) fail for temporal data because they change the input significantly even for 
- [supported] Current methods like DynaMask use fixed temporal perturbations limited to local patterns and unsuitable for long-term de
- [supported] Existing explanation methods span local approximation (Lime, SHAP), gradient-based (Integrated Gradients, GradientShap),
- [supported] Few existing methods handle multivariate time series explanations properly
- [supported] Fong & Vedaldi (2017) introduced trainable masks with deletion and preservation games fixed over blur-reference perturba
- [supported] DynaMask (Crabbe & Van Der Schaar) adapted trainable masks to time series using temporal moving-average and Gaussian blu
- [supported] The proposed method replaces the fixed replacement mean with a neural network: Φ(x,m)=m×x+(1-m)×NN(x)
- [supported] The mask and NN are trained jointly with L1 regularization on both the mask and NN output plus the prediction-consistenc
- [supported] The NN is chosen as a bidirectional GRU, which generalizes the temporal mean μ_{t,i}
- [supported] The key innovation is that perturbations adapt to data patterns
- [supported] The synthetic HMM setup uses a 2-state HMM with 200 time steps, 3 Gaussian features, labels based on features 2 and 3 de
- [supported] In the HMM setup, ground truth is that feature 2 or 3 drives prediction
- [supported] On the HMM dataset, the proposed method achieves the highest AUR (0.781), highest Information (1536), and lowest Entropy
- [supported] MIMIC-III experiments use 48 hours of ICU vital signs to predict in-hospital mortality with a 1-layer GRU (hidden size 2
- [supported] On MIMIC-III, the proposed method achieves the highest Cross-Entropy (0.118), highest Comprehensiveness (0.0153), and lo
- [CRITICAL] On MIMIC-III, the proposed method outperforms DynaMask by 5-10x in key metrics
  - category: fabrication
- [supported] The method works with both average and zero replacement
- [supported] In the perturbation model ablation, Bi-GRU achieves Comp = 0.0153 and CE = 0.118, versus GRU with Comp = 0.0176 and CE =
- [supported] The simple zero-mask Φ(x,m)=m×x performs surprisingly well and outperforms DynaMask, which replaces masked values with p
- [supported] Unidirectional GRU yields more stable results in practice
- [supported] The most important features identified are anion gap, bicarbonate level, platelet count, systolic blood pressure, and re
- [supported] Later measurements are more critical for prediction; masking the last 12 hours produces 100% false negatives (Figs 6-7)
- [supported] The identified important features match prior literature on bicarbonate, platelets, and blood pressure; respiratory rate
- [CRITICAL] Learnable perturbations are 2-3x better than fixed perturbation methods and better at identifying true salient features
  - category: fabrication
- [supported] The method requires no tuning of hyperparameters like a in DynaMask and works on synthetic and real-world data
- [supported] Perturbation-based methods cannot specify explanation direction, requiring integration with gradient-based methods
- [CRITICAL] Future work includes directional explanations, healthcare model debugging, and other perturbation generators (CNNs, Tran
  - category: fabrication

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=0.5 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.5 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.5 grounded=False
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
