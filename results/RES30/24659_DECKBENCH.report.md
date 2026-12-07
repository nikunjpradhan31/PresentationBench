# Evaluation Report — 24659_DECKBENCH

- paper_id: 24659
- profile_id: RES30
- git_sha: a4f2c81 | timestamp: 2026-12-06T16:37:26.750155Z
- model: glm-5.3-flash | reference_hash: f8579d9479a7
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.775 |
| Essential claim recall | 0.571 |
| Unweighted required coverage | 0.765 |
| EG (evidence grounding, gated) | 0.893 |
| SF (scientific faithfulness) | 0.929 |
| Critical errors | 1 |
| Depth fit | 0.980 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.995 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.818 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.500 |
| Words / slide | 60.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.708 |

- required claims: 17 | evidence claims: 12 | assertions: 28
- slides: 11 (max 25)
- target w/s: 120.0 | word_count: 660.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 3, 5] critical=False
  - missing: formal problem definition: binary center c, radius r, Hamming distance, explicit blue-inside / red-outside condition
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: contrast with extensive study of hyperplane separation and real-valued variants
- C03: verdict=partial score=0.5 depth=2 slides=[2, 3] critical=False
  - missing: fine-grained parameterized complexity framing, yielding stronger lower bounds
- C04: verdict=complete score=1.0 depth=4 slides=[3, 7, 8, 10] critical=False
- C05: verdict=partial score=0.5 depth=2 slides=[2] critical=False
  - missing: explicit statement that real-valued hypersphere classification is solvable in polynomial time (∈P)
- C06: verdict=complete score=1.0 depth=3 slides=[3, 5] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[3, 6] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[7] critical=False
  - missing: explicit runtime O(|V|d)
- C10: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C11: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C13: verdict=complete score=1.0 depth=4 slides=[8] critical=False
- C14: verdict=complete score=1.0 depth=4 slides=[8] critical=False
- C15: verdict=complete score=1.0 depth=4 slides=[9] critical=False
- C16: verdict=missing score=0.0 depth=0 slides=[10] critical=False
  - missing: XP membership for BHC and EC-BHC parameterized by tw(G_I)
- C17: verdict=complete score=1.0 depth=3 slides=[10, 11] critical=False
- C18: verdict=complete score=1.0 depth=3 slides=[10, 11] critical=False
- C19: verdict=partial score=0.5 depth=2 slides=[10, 11] critical=False
  - missing: statement that all other bounds are tight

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

- [supported] BHC is NP-hard for binary data, even with |V_R|=2 or |V_B|=2
- [supported] BHC admits FPT algorithms parameterized by dimension d and by total number of vectors |V|
- [CRITICAL] There exist FPT algorithms for BHC parameterized by dcon (data conciseness) and by econ (explanation conciseness)
  - category: reversed_result
- [supported] A comprehensive complexity landscape for BHC is given in Table 1
- [supported] Hypersphere classification provides interpretable explanations for ML decisions
- [supported] Hypersphere classification is more challenging for binary data than real-valued data
- [supported] This is the first complexity-theoretic study of hypersphere classification for binary data
- [supported] 2RED-BHC and 2BLUE-BHC are NP-complete
- [supported] NP-hardness of 2RED-BHC/2BLUE-BHC is proven via reduction from the Minimum Radius (Rest-MR) problem, constructing V+ wit
- [supported] Even with 2 red/blue vectors, BHC remains NP-hard
- [supported] BHC is FPT by dimension d (trivially, since there are 2^d possible centers)
- [supported] BHC is FPT by |V| via reduction to an ILP with 2^{k+1} variables (k=|V|) solved using Lenstra's algorithm
- [supported] The parameterizations by dimension d and |V| are too restrictive for explainability
- [supported] BHC is polynomial-time solvable when dcon ≤ 3 (Thm 6), via case analysis on minimum red distance and reduction to CSP wi
- [supported] BHC is NP-hard when dcon ≥ 4 (Thm 7), via reduction from NP-hard CSP(Γ4), where Γ4 consists of Boolean 4-ary relations w
- [supported] BHC is FPT by dcon + min(|V_B|, |V_R|) (Thm 9)
- [supported] EC-BHC is in XP by econ (Obs 10), with O(d^{econ}|V|d) brute force
- [supported] EC-BHC is W[2]-hard parameterized by econ (Thm 11), via reduction from Uniform Hitting Set with |V_R|=1
- [supported] EC-BHC is W[1]-hard parameterized by econ (Thm 12), via reduction from Multi-Colored Independent Set with |V_B|=1
- [supported] econ alone cannot achieve fixed-parameter tractability for BHC
- [supported] EC-BHC is FPT by econ + dcon (Thm 13), with an O(dcon^{econ}|V|d) branching algorithm that branches on coordinates in B 
- [unsupported] The econ+dcon branching algorithm is the most practical tractability result
  - category: unsupported_causality
- [supported] The incidence graph G_I is a bipartite graph with vectors and coordinates, with an edge if a vector has 1 in a coordinat
- [supported] BHC is FPT by tw + econ (Cor 16) and by tw + dcon (Cor 17)
- [supported] The treewidth-based dynamic programming on a nice tree-decomposition has runtime (2 min{econ_min, dcon})^{2w+2} · (|V|+d
- [supported] Conciseness measures (econ, dcon) are key to tractability of hypersphere classification
- [supported] Results extend to the minimum-radius hypersphere problem
- [supported] Open question: Is BHC fixed-parameter tractable by treewidth alone?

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
