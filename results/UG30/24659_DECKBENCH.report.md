# Evaluation Report — 24659_DECKBENCH

- paper_id: 24659
- profile_id: UG30
- git_sha: a4f2c81 | timestamp: 2026-12-05T22:36:50.417925Z
- model: glm-5.3-flash | reference_hash: f8579d9479a7
- reference_status: verified | reviewer: verification_agent/a4f2c81

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.782 |
| Essential claim recall | 0.714 |
| Unweighted required coverage | 0.781 |
| EG (evidence grounding, gated) | 0.893 |
| SF (scientific faithfulness) | 0.981 |
| Critical errors | 0 |
| Depth fit | 0.972 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.000 |
| Audience adaptation | 0.743 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.773 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.500 |
| Words / slide | 60.000 |
| Prerequisite ordering | n/a |
| Narrative flow | 0.400 |
| Visual quality | 0.700 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.708 |

- required claims: 16 | evidence claims: 12 | assertions: 26
- slides: 11 (max 25)
- target w/s: 120.0 | word_count: 660.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: Definition of BHC as existence of center c and radius r in Hamming distance separating blue/red vectors
- C02: verdict=partial score=0.5 depth=1 slides=[2] critical=False
  - missing: Statement that extensive prior study covered hyperplane separation and real-valued variants
- C03: verdict=complete score=1.0 depth=2 slides=[2, 3, 11] critical=False
- C04: verdict=complete score=1.0 depth=2 slides=[3, 7, 10] critical=False
- C05: verdict=partial score=0.5 depth=1 slides=[2] critical=True
  - missing: Explicit statement that real-valued hypersphere classification is in P (evidence_required)
- C06: verdict=complete score=1.0 depth=2 slides=[3, 5] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[3, 6] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Explicit runtime bound O(|V|d)
- C10: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C11: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Description of the branching proof technique
- C13: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C14: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C15: verdict=complete score=1.0 depth=3 slides=[8, 9, 11] critical=False
  - missing: Detail that branching is on B = 1(b) \ (1(r) ∪ 1(c)) — actually visible on slide 9
- C16: verdict=partial score=0.5 depth=1 slides=[10] critical=True
  - missing: Explicit statement that BHC and EC-BHC are in XP parameterized by tw(G_I) alone
- C17: verdict=complete score=1.0 depth=3 slides=[10, 11] critical=False
- C18: verdict=complete score=1.0 depth=3 slides=[10, 11] critical=False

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
- [supported] Conciseness measures dcon (data conciseness) and econ (explanation conciseness) enable tractability for BHC
- [supported] 2RED-BHC and 2BLUE-BHC are NP-complete
- [supported] The NP-hardness proof uses a reduction from the Minimum Radius (Rest-MR) problem: given V of Rest-MR, construct V⁺ with 
- [partial] BHC remains NP-hard even with only 2 red and 2 blue vectors
  - category: omitted_qualifier
- [supported] BHC is FPT by dimension d via the trivial enumeration of 2^d possible centers
- [supported] BHC is FPT by |V| via reduction to ILP with 2^{k+1} variables (k=|V|) solved using Lenstra's algorithm
- [supported] These basic parameterizations (d, |V|) are too restrictive for explainability
- [supported] BHC is solvable in polynomial time when dcon ≤ 3 (Thm 6), via case analysis on minimum red distance and reduction to CSP
- [supported] BHC is NP-hard when dcon ≥ 4 (Thm 7), via reduction from NP-hard CSP(Γ₄), where Γ₄ consists of Boolean 4-ary relations w
- [supported] BHC is FPT parameterized by dcon + min(|V_B|, |V_R|) (Thm 9)
- [supported] EC-BHC is in XP parameterized by econ, with O(d^{econ} |V|d) brute-force algorithm (Obs 10)
- [supported] EC-BHC is W[2]-hard parameterized by econ (Thm 11), via reduction from Uniform Hitting Set with |V_R|=1
- [supported] EC-BHC is W[1]-hard parameterized by econ (Thm 12), via reduction from Multi-Colored Independent Set with |V_B|=1
- [supported] econ alone cannot achieve fixed-parameter tractability for EC-BHC
- [supported] EC-BHC is FPT parameterized by econ + dcon (Thm 13)
- [supported] The econ + dcon algorithm runs in O(dcon^{econ} |V|d) time by branching on coordinates in B = 1(b) \ (1(r) ∪ 1(c)), with
- [supported] The incidence graph G_I is a bipartite graph with vectors and coordinates, with an edge if the vector has a 1 in the coo
- [supported] BHC is FPT parameterized by tw + econ (Cor 16) and by tw + dcon (Cor 17)
- [supported] The treewidth-based dynamic programming algorithm on a nice tree-decomposition has runtime (2 min{econ_min, dcon})^{2w+2
- [supported] It is an open question whether BHC is fixed-parameter tractable parameterized by treewidth alone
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
