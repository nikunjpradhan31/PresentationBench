# Evaluation Report — 23566_KmYjwLG_DECKBENCH

- paper_id: 23566_KmYjwLG
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:52:59.116385Z
- model: glm-5.3-flash | reference_hash: 4d85616a73bc
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.633 |
| Essential claim recall | 0.273 |
| Unweighted required coverage | 0.632 |
| EG (evidence grounding, gated) | 0.340 |
| SF (scientific faithfulness) | 0.931 |
| Critical errors | 6 |
| Depth fit | 0.839 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.960 |
| Budget compliance | 0.833 |
| Weighted claim efficiency (w/slide) | 2.583 |
| Redundancy ratio (5-gram overlap) | 0.009 |
| Information density | 0.498 |
| Words / slide | 74.667 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.600 |
| CA (comprehension answerability) | 0.833 |
| CA delta (deck - prior) | 0.333 |

- required claims: 19 | evidence claims: 9 | assertions: 58
- slides: 12 (max 10)
- target w/s: 150.0 | word_count: 896.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
  - missing: 'widely applicable' qualifier phrased as challenge, acceptable simplification
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: totally free d_k mechanism, Metz et al. 2020/2022 citations
- C03: verdict=complete score=1.0 depth=2 slides=[3, 12] critical=False
- C04: verdict=complete score=1.0 depth=3 slides=[4] critical=False
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: D_C(Z) definition, Jacobian bound ||Jd(z)||_F ≤ C
- C06: verdict=complete score=1.0 depth=2 slides=[5, 6] critical=False
  - missing: explicit note that FP1 relaxes d_k(x*,0)=0
- C07: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: d_k ∈ D_C(R^{2n}) hypothesis
- C08: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: FP3/GC3 assumptions, P_k symmetric positive definite
- C09: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: Theorem 4 / (FP4)/(GC4), accelerator term A_k, y_{k+1} update with b_{2,k}, T=1
- C10: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: A_k = diag(a_k), efficiency/enable efficient proximal operators rationale
- C11: verdict=complete score=1.0 depth=2 slides=[9] critical=False
  - missing: sigmoid/softplus positivity post-processing, h_0 sampled from Gaussian
- C13: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: learned biases small (≤10 iterations) but not exactly zero
- C14: verdict=complete score=1.0 depth=2 slides=[10] critical=False
  - missing: 'to reduce computational overhead' motivation
- C15: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: optimality tolerance 10^-2 detail
- C16: verdict=partial score=0.5 depth=2 slides=[11, 12] critical=False
  - missing: ℓ1 logistic regression setting, 10 iterations, 100x vs FISTA specifically, generic L2O baselines fail in-distribution
- C17: verdict=partial score=0.5 depth=1 slides=[11, 12] critical=False
  - missing: OOD logistic regression experiment, 100 iterations, >10x vs FISTA on logistic
- C18: verdict=complete score=1.0 depth=2 slides=[12] critical=False
  - missing: extending update rules to adopt more input information
- C19: verdict=partial score=0.5 depth=1 slides=[12] critical=False
  - missing: explicit grounded-vs-learned framing
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: CIFAR-10 longer-horizon experiment, stability comparison, late-iteration struggles

## Evidence diagnostics

- C07: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[6]
- C08: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[7]
- C09: P=0.0 R=1.0 A=1.0 I=0.0 -> e=0.00 slides=[8]
- C13: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[10]
- C14: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[10]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C16: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[11, 12]
- C17: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[11]
- C20: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[12]

## Faithfulness diagnostics

- [supported] Learning to Optimize (L2O) learns optimization algorithms from data
- [supported] Generic L2O parameterizes the update rule as a black-box network
- [supported] Generic L2O faces overfitting and poor generalization to out-of-distribution problems
- [supported] The work derives mathematical conditions for successful update rules
- [supported] The work proposes a math-inspired L2O model with structured update rule
- [supported] The proposed model achieves superior empirical performance on out-of-distribution problems
- [supported] One contribution is mathematical conditions for good update rules
- [supported] One contribution is a derived math-inspired update rule structure
- [supported] One contribution is superior generalization performance
- [supported] Problem setup: min_{x in R^n} F(x) = f(x) + r(x)
- [supported] f belongs to F_L(R^n): smooth convex with L-Lipschitz gradient
- [supported] r belongs to F(R^n): convex, possibly non-smooth
- [supported] F(R^n) is the set of proper, closed, convex functions r: R^n -> R
- [supported] F_L(R^n) is the set of convex differentiable functions f: R^n -> R with ||∇f(x) - ∇f(y)|| <= L||x-y||
- [supported] Asymptotic fixed point condition: if x_k is a minimizer, the next iterate should be fixed
- [supported] Formal condition: for any x_* in argmin f(x), lim_{k->infty} d_k(x_*, 0) = 0
- [supported] The fixed point condition is an extension of Fixed Point Encoding in optimization
- [CRITICAL] The fixed point condition ensures convergence to the optimal solution
  - category: unsupported_causality
- [supported] Global convergence: the sequence {x_k} should converge to a minimizer of F(x)
- [supported] Formal condition: for any sequence {x_k} generated by the update rule, lim_{k->infty} x_k = x_* for some x_* in argmin F
- [supported] Theorem 1: Under (FP1) and (GC1), d_k(x_k, ∇f(x_k)) = P_k ∇f(x_k) + b_k
- [supported] Theorem 1: P_k is bounded and b_k -> 0 as k -> infty
- [supported] Implication of Theorem 1: the update rule is not completely free
- [supported] Smooth case structured update rule: x_{k+1} = x_k - P_k ∇f(x_k) - b_k
- [supported] Non-smooth case structured update rule: x_{k+1} = prox_{r,P_k}(x_k - b_k)
- [supported] Composite case structured update rule: x_{k+1} = prox_{r,P_k}(x_k - P_k ∇f(x_k) - b_k)
- [supported] Theorem 2: for the non-smooth case with symmetric positive definite P_k
- [supported] Theorem 3: for the composite case, x_{k+1} = prox_{r,P_k}(x_k - P_k ∇f(x_k) - b_k)
- [CRITICAL] The math-inspired L2O model uses the structured composite update rule x_{k+1} = prox_{r,P_k}(x_k - P_k ∇f(x_k) - b_k)
  - category: method_misrepresentation
- [supported] Diagonal matrices are used for efficiency: P_{1,k} = diag(p_k)
- [supported] Simplified update: x̂_k = x_k - p_k ⊙ ∇f(x_k)
- [supported] Simplified update: ŷ_k = y_k - p_k ⊙ ∇f(y_k)
- [supported] Simplified update: x_{k+1} = prox_{r,p_k}((1-b_k) ⊙ x̂_k + b_k ⊙ ŷ_k - b_{1,k})
- [supported] Benefits include reduced degree of freedom and better generalization
- [supported] Parameters p_k, a_k, b_k, b_{1,k}, b_{2,k} are produced by an MLP from LSTM output o_k
- [supported] LSTM parameterization: o_k, h_k = LSTM(x_k, ∇f(x_k), h_{k-1}; φ_LSTM)
- [supported] p_k, a_k, b_k, b_{1,k}, b_{2,k} = MLP(o_k; φ_MLP)
- [supported] Training loss minimizes (1/|F|) Σ_{F in F} [(1/K) Σ_{k=1}^K F(y_k)] over φ_LSTM and φ_MLP
- [supported] Compared to generic L2O, the model uses a similar coordinate-wise LSTM parameterization
- [supported] The constrained update rule improves generalization
- [supported] Ablation study uses the LASSO problem min_x (1/2)||Ax - b||^2 + λ||x||_1
- [supported] Ablation settings include PBA12 (all learnable), PBA1, PBA2, PBA, PA, P
- [supported] Fixing b_{1,k} = b_{2,k} = 0 is better than learning them
- [supported] Parameterizing b_k shows minimal benefits
- [supported] Simplified scheme: PA (only p_k, a_k learnable; b_{1,k}=b_{2,k}=0; b_k=1)
- [supported] Takeaway: theoretical findings validate the parameterization choices
- [supported] In-distribution setting trains and tests on synthetic data; out-of-distribution trains on synthetic and tests on real da
- [supported] Baselines compared: ISTA, FISTA, Adam, Ada-LISTA, L2O-DM, L2O-RNNprop, AdamHD
- [CRITICAL] In-distribution, L2O-PA converges faster than all competitors
  - category: scope_expansion
- [CRITICAL] Out-of-distribution, L2O-PA converges to machine precision while others fail
  - category: scope_expansion
- [CRITICAL] Figure 4: LASSO OOD results show L2O-PA outperforms competitors by more than 10x
  - category: fabrication
- [supported] Mathematical structures improve L2O generalization
- [supported] The theoretically grounded structure is a key advantage
- [supported] The model achieves better generalization to out-of-distribution problems
- [CRITICAL] The model achieves 10-100x faster convergence than competitors
  - category: scope_expansion
- [supported] Future work: relax the convexity assumption
- [supported] Future work: extend to longer horizons
- [supported] Future work: explore non-diagonal preconditioners

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.5 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=0.5 grounded=False
- [question_only] Q06: grade=0.5 grounded=False
- [question_only] Q07: grade=0.5 grounded=False
- [question_only] Q08: grade=0.5 grounded=False
- [question_only] Q09: grade=0.5 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
