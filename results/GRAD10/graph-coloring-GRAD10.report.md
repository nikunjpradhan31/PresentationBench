# Evaluation Report — graph-coloring-GRAD10

- paper_id: graph-coloring
- profile_id: GRAD10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:35:15.296417Z
- model: glm-5.3-flash | reference_hash: 8b91f0575adb
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.628 |
| Essential claim recall | 0.444 |
| Unweighted required coverage | 0.605 |
| EG (evidence grounding, gated) | 0.647 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.929 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.982 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.950 |
| Redundancy ratio (5-gram overlap) | 0.006 |
| Information density | 0.392 |
| Words / slide | 58.800 |
| Prerequisite ordering | 0.276 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 19 | evidence claims: 7 | assertions: 22
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 588.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[1, 2, 3, 7] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[3, 7] critical=False
  - missing: SDP stagnation since Chl07 (nearly two decades)
- C03: verdict=complete score=1.0 depth=2 slides=[2, 7] critical=False
- C04: verdict=partial score=0.5 depth=1 slides=[1, 4, 6] critical=False
  - missing: first progress in nearly two decades
- C05: verdict=complete score=1.0 depth=2 slides=[4, 6, 8, 9] critical=False
- C06: verdict=partial score=0.5 depth=1 slides=[8, 9] critical=False
  - missing: vector 5/2-coloring parameter, u-vectors definition, u1·u2 = −2/3 on edges
- C07: verdict=complete score=1.0 depth=2 slides=[4, 8] critical=False
- C08: verdict=partial score=0.5 depth=1 slides=[6, 9] critical=False
  - missing: pruning effect Θ(c) vs Θ(√c), c = 0.01 example
- C09: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: min{f,g} formula, exponent definitions of f_c′ and g_c′
- C10: verdict=complete score=1.0 depth=2 slides=[8] critical=False
- C11: verdict=partial score=0.5 depth=1 slides=[7, 8] critical=False
  - missing: Corollary 2.7 combination step, 1/(5+3c) computation
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: KMS bound, vector κ-coloring generalization
- C13: verdict=complete score=1.0 depth=2 slides=[3, 7] critical=False
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 3.2 statement
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 3.4 statement, t=1/4 giving vector 2-coloring
- C17: verdict=complete score=1.0 depth=1 slides=[5, 9] critical=False
  - missing: exact extraction formula v(i,R)
- C18: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: symmetric edge packing, KMS′ algorithmic difference
- C19: verdict=complete score=1.0 depth=1 slides=[9] critical=False
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Gaussian isoperimetry loss source, potential improvement via Conjecture 1 of ACC06

## Evidence diagnostics

- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7, 3]
- C14: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[6]
- C15: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[6, 8]

## Faithfulness diagnostics

- [supported] Recovering a three-coloring is NP-hard even under the three-color promise.
- [supported] An independent set gives one fresh color class in approximate coloring.
- [supported] The previous bound combined SDP rounding for low maximum degree with the combinatorial progress guarantee of Kawarabayas
- [supported] The paper improves the sparse-side (low maximum degree) analysis and keeps the high-degree component.
- [supported] A large second neighborhood or a controlled third neighborhood suffices for sparse-side progress.
- [supported] Conditioned local distributions give stronger vector colorings.
- [supported] The resulting independent set guarantee improves the final color bound.
- [supported] A strict vector three-coloring sets edge dot products to −1/2.
- [supported] In a vector κ-coloring SDP, X is positive semidefinite, X_ii = 1, and X_ij ≤ −1/(κ−1) on edges.
- [supported] On typical retained walks, cross-correlations stay small.
- [supported] Two-step endpoint dot products with the root cluster are near 1/4.
- [supported] At three steps the ideal dot product changes to −1/8.
- [supported] These correlations determine which stronger vector coloring becomes available.
- [supported] Kawarabayashi, Thorup and Yoneda (2024) gave a polynomial-time algorithm coloring 3-colorable n-vertex graphs with Õ(n^0
- [supported] Bansal, Huang and Lee give a polynomial-time algorithm coloring 3-colorable n-vertex graphs with O(n^0.19539) colors.
- [supported] The proof uses c = 0.0393241 and a sufficiently large n at the degree scale used in Theorem 1.1.
- [supported] In the large second-level cover failure branch, an independent set with near-2 vector coloring is extracted.
- [supported] In the composable second-level cover failure branch, third-level endpoints are rounded with the new vector coloring.
- [supported] At balanced degree scale, the proof guarantees an Ω(n^0.8046102) independent-set size conditioned on failure of the modi
- [supported] The numerical check certifies an exponent from inequalities, with no training data required.
- [supported] Larger independent sets reduce the guaranteed color budget.
- [supported] A failed rounding is evidence about the vector configuration; the right neighborhood supplies stronger edge separation.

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
