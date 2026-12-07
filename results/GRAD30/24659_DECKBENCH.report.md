# Evaluation Report — 24659_DECKBENCH

- paper_id: 24659
- profile_id: GRAD30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:48:19.560910Z
- model: glm-5.3-flash | reference_hash: f8579d9479a7
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.654 |
| Essential claim recall | 0.571 |
| Unweighted required coverage | 0.625 |
| EG (evidence grounding, gated) | 0.893 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.318 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.500 |
| Words / slide | 60.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.708 |

- required claims: 16 | evidence claims: 12 | assertions: 27
- slides: 11 (max 25)
- target w/s: 120.0 | word_count: 660.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[3] critical=False
  - missing: Formal BHC definition, Hamming distance, center/radius
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: Explicit statement that complexity was unexplored
- C03: verdict=complete score=1.0 depth=2 slides=[2, 3] critical=False
- C04: verdict=missing score=0.0 depth=0 slides=[9, 10] critical=False
  - missing: Explicit paradigm description
- C05: verdict=missing score=0.0 depth=0 slides=[2] critical=False
  - missing: Polynomial-time solvability of real-valued case
- C06: verdict=complete score=1.0 depth=3 slides=[3, 5] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: Explicit O(|V|d) runtime
- C10: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: Membership in NP, 'exactly 4' vs '≥4'
- C11: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C13: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C14: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C15: verdict=partial score=0.5 depth=3 slides=[9] critical=False
  - missing: Clear red-blue constraint flipping description
- C16: verdict=missing score=0.0 depth=2 slides=[10] critical=False
  - missing: XP by tw for both BHC and EC-BHC
- C17: verdict=complete score=1.0 depth=3 slides=[10] critical=False
- C18: verdict=partial score=0.5 depth=3 slides=[10] critical=False
  - missing: Explicit statement covering both BHC and EC-BHC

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
- [supported] BHC is NP-hard for binary data, even with |V_R|=2 or |V_B|=2
- [supported] There are FPT algorithms for BHC parameterized by dimension d and by total vectors |V|
- [supported] Data conciseness (dcon) and explanation conciseness (econ) measures enable tractability
- [supported] 2RED-BHC and 2BLUE-BHC are NP-complete
- [supported] The NP-hardness proof reduces from the Minimum Radius problem: given V of Rest-MR, construct V⁺ with |V_R|=2, such that 
- [supported] BHC remains NP-hard even with only 2 red or 2 blue vectors
- [supported] BHC is FPT by dimension d via brute force over 2^d possible centers
- [supported] BHC is FPT by |V| (total vectors) via reduction to ILP with 2^{k+1} variables (k=|V|) solved using Lenstra's algorithm
- [supported] The parameterizations by d and |V| are too restrictive for explainability
- [supported] BHC is solvable in polynomial time when dcon ≤ 3 (Thm 6), via case analysis on minimum red distance and reduction to CSP
- [supported] BHC is NP-hard when dcon ≥ 4 (Thm 7), via reduction from NP-hard CSP(Γ₄)
- [supported] Γ₄ consists of Boolean 4-ary relations with ≤2 ones (red) and ≥3 ones (blue)
- [supported] BHC is FPT by dcon + min(|V_B|, |V_R|) (Thm 9)
- [supported] EC-BHC is in XP parameterized by econ (Obs 10), with O(d^{econ} |V|d) brute-force
- [supported] EC-BHC is W[2]-hard parameterized by econ (Thm 11), via reduction from Uniform Hitting Set with |V_R|=1
- [supported] EC-BHC is W[1]-hard parameterized by econ (Thm 12), via reduction from Multi-Colored Independent Set with |V_B|=1
- [supported] econ alone cannot achieve fixed-parameter tractability for EC-BHC
- [supported] EC-BHC is FPT by econ + dcon (Thm 13) via an O(dcon^{econ} |V|d) branching algorithm branching on coordinates in B = 1(b
- [supported] The econ + dcon branching algorithm initializes c = all-zero and branches on coordinates in B until a solution is found 
- [supported] The incidence graph G_I is a bipartite graph over vectors and coordinates with an edge when the vector has a 1 in the co
- [supported] BHC is FPT by tw + econ (Cor 16) and by tw + dcon (Cor 17)
- [supported] The treewidth-based dynamic programming on a nice tree-decomposition tracks conciseness and distance constraints with ru
- [supported] Open question: is BHC fixed-parameter tractable by treewidth alone?
- [supported] The results extend to the minimum-radius hypersphere problem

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
