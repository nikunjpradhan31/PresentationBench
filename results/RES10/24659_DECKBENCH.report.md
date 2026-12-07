# Evaluation Report — 24659_DECKBENCH

- paper_id: 24659
- profile_id: RES10
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:55:22.340213Z
- model: glm-5.3-flash | reference_hash: f8579d9479a7
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.713 |
| Essential claim recall | 0.571 |
| Unweighted required coverage | 0.706 |
| EG (evidence grounding, gated) | 0.893 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 0.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.750 |
| Budget compliance | 0.909 |
| Weighted claim efficiency (w/slide) | 2.591 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.400 |
| Words / slide | 60.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.708 |

- required claims: 17 | evidence claims: 12 | assertions: 32
- slides: 11 (max 10)
- target w/s: 150.0 | word_count: 660.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=1 slides=[] critical=False
  - missing: Definition of BHC, center/radius, Hamming distance on {0,1}^d, decision semantics
- C02: verdict=partial score=0.5 depth=2 slides=[2, 3] critical=False
  - missing: Prior extensive study of hyperplane separation / real-valued variants, 'surprisingly unexplored' framing
- C03: verdict=partial score=0.5 depth=2 slides=[2, 3] critical=False
  - missing: Fine-grained parameterized complexity framing, stronger lower bounds
- C04: verdict=complete score=1.0 depth=3 slides=[3, 10] critical=False
- C05: verdict=missing score=0.0 depth=1 slides=[2] critical=True
  - missing: Polynomial-time solvability of real-valued hypersphere classification
- C06: verdict=complete score=1.0 depth=4 slides=[3, 5] critical=False
- C08: verdict=complete score=1.0 depth=4 slides=[3, 6] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: Explicit runtime bound O(|V|d)
- C10: verdict=complete score=1.0 depth=4 slides=[7] critical=False
- C11: verdict=complete score=1.0 depth=3 slides=[3, 7] critical=False
- C13: verdict=complete score=1.0 depth=4 slides=[8] critical=False
- C14: verdict=complete score=1.0 depth=4 slides=[8] critical=False
- C15: verdict=complete score=1.0 depth=4 slides=[9] critical=False
- C16: verdict=missing score=0.0 depth=2 slides=[10] critical=False
  - missing: XP membership for BHC and EC-BHC by tw alone, It being a corollary of the DP algorithm
- C17: verdict=complete score=1.0 depth=4 slides=[10, 11] critical=False
- C18: verdict=complete score=1.0 depth=4 slides=[10, 11] critical=False
- C19: verdict=partial score=0.5 depth=2 slides=[10, 11] critical=False
  - missing: W[1]-hard alternative in the open dichotomy, 'all bounds are tight except this case' claim

## Evidence diagnostics

- C05: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[2]
- C06: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 5]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 6]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[3, 7]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 8]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[3, 8]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]
- C18: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[10]

## Faithfulness diagnostics

- [supported] Hypersphere classification provides interpretable explanations for ML decisions
- [supported] Hypersphere classification is more challenging for binary data than real-valued data
- [supported] This is the first complexity-theoretic study of hypersphere classification for binary data
- [supported] BHC is NP-hard for binary data (even with |V_R|=2 or |V_B|=2)
- [supported] FPT algorithms exist parameterized by dimension d
- [supported] FPT algorithms exist parameterized by total vectors |V|
- [supported] Conciseness measures dcon and econ enable tractability
- [supported] A comprehensive complexity landscape is given in Table 1
- [supported] 2RED-BHC and 2BLUE-BHC are NP-complete
- [supported] NP-hardness is proven via reduction from the Minimum Radius problem (Rest-MR)
- [supported] The reduction constructs V⁺ with |V_R|=2, and V is a Yes-instance iff V⁺ is a Yes-instance
- [supported] BHC remains NP-hard even with only 2 red/blue vectors
- [supported] BHC is FPT by dimension d trivially via 2^d possible centers
- [supported] BHC is FPT by |V|: reduce to ILP with 2^{k+1} variables (k=|V|) solved by Lenstra's algorithm
- [supported] Parameterization by dimension d or |V| is too restrictive for explainability
- [supported] BHC is polynomial-time solvable when dcon ≤ 3 (Thm 6): case analysis on minimum red distance and reduction to CSP with m
- [supported] BHC is NP-hard when dcon ≥ 4 (Thm 7), via reduction from NP-hard CSP(Γ₄), where Γ₄: Boolean 4-ary relations with ≤2 ones
- [supported] BHC is FPT by dcon + min(|V_B|, |V_R|) (Thm 9)
- [supported] EC-BHC is in XP by econ (Obs 10), with O(d^{econ} |V|d) brute-force
- [supported] EC-BHC is W[2]-hard by econ (Thm 11), via reduction from Uniform Hitting Set with |V_R|=1
- [supported] EC-BHC is W[1]-hard by econ (Thm 12), via reduction from Multi-Colored Independent Set with |V_B|=1
- [supported] econ alone cannot achieve fixed-parameter tractability
- [supported] EC-BHC is FPT by econ + dcon (Thm 13) via an O(dcon^{econ} |V|d) branching algorithm
- [supported] The Thm 13 algorithm branches on coordinates in B = 1(b) \ (1(r) ∪ 1(c)), with |B| ≤ dcon per branch, initializing c to 
- [supported] The incidence graph G_I is a bipartite graph of vectors and coordinates with an edge if the vector has 1 in the coordina
- [supported] BHC is FPT by tw + econ (Cor 16)
- [supported] BHC is FPT by tw + dcon (Cor 17)
- [supported] The treewidth-based dynamic programming on a nice tree-decomposition has runtime (2 min{econ_min, dcon})^{2w+2} · (|V|+d
- [supported] Open question: is BHC fixed-parameter tractable by treewidth alone?
- [supported] The results provide a comprehensive complexity map for hypersphere classification
- [supported] Conciseness measures (econ, dcon) are key to tractability
- [supported] Results extend to the minimum-radius hypersphere problem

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
- [question_only] Q10: grade=0.0 grounded=False
- [question_only] Q11: grade=0.0 grounded=False
- [question_only] Q12: grade=0.0 grounded=False
