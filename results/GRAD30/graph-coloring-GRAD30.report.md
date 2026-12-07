# Evaluation Report — graph-coloring-GRAD30

- paper_id: graph-coloring
- profile_id: GRAD30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:36:19.933646Z
- model: glm-5.3-flash | reference_hash: 8b91f0575adb
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.766 |
| Essential claim recall | 0.556 |
| Unweighted required coverage | 0.763 |
| EG (evidence grounding, gated) | 0.588 |
| SF (scientific faithfulness) | 0.948 |
| Critical errors | 2 |
| Depth fit | 0.911 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.978 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.565 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.489 |
| Words / slide | 58.739 |
| Prerequisite ordering | 0.688 |
| Narrative flow | 1.000 |
| Visual quality | 0.900 |
| CA (comprehension answerability) | 0.667 |
| CA delta (deck - prior) | 0.667 |

- required claims: 19 | evidence claims: 7 | assertions: 48
- slides: 23 (max 25)
- target w/s: 120.0 | word_count: 1351.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[1, 3] critical=False
- C02: verdict=complete score=1.0 depth=2 slides=[18, 4] critical=False
- C03: verdict=complete score=1.0 depth=2 slides=[18] critical=False
- C04: verdict=partial score=0.5 depth=2 slides=[20, 5] critical=False
  - missing: explicit 'first progress in nearly two decades' statement
- C05: verdict=partial score=0.5 depth=1 slides=[9, 12, 5] critical=False
  - missing: explicit large N(3)(i) and independent-set extraction statements, near-orthogonality qualification
- C06: verdict=complete score=1.0 depth=3 slides=[15, 16] critical=False
- C07: verdict=complete score=1.0 depth=2 slides=[14] critical=False
- C08: verdict=complete score=1.0 depth=2 slides=[13] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[14, 19] critical=False
  - missing: exact Ω(min{f_c′(n,η), g_c′(n,λ)}) statement with exponent formulas
- C10: verdict=complete score=1.0 depth=3 slides=[19] critical=False
- C11: verdict=partial score=0.5 depth=2 slides=[17, 18] critical=False
  - missing: the inequality 1/(5+3c) < 0.19539 and Cor. 2.7's role
- C12: verdict=partial score=0.5 depth=3 slides=[11] critical=False
  - missing: explicit KMS independent-set bound n·Δ^{-1/3}
- C13: verdict=complete score=1.0 depth=3 slides=[4, 18] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: Lemma 3.2 statement with ((3−6t)/(1−4t)) parameter
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: Lemma 3.4 entirely
- C17: verdict=complete score=1.0 depth=2 slides=[6, 7] critical=False
- C18: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C19: verdict=complete score=1.0 depth=2 slides=[6, 15] critical=False
- C20: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: Gaussian isoperimetry tightness for half-spaces and Conjecture 1 from [ACC06]

## Evidence diagnostics

- C09: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[14, 19]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[19]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17, 18, 19]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[11]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[4, 18, 20]
- C14: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[15, 16]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[11, 16]

## Faithfulness diagnostics

- [CRITICAL] Recovering a three-coloring is NP-hard even under the promise.
  - category: scope_expansion
- [supported] An independent set gives one fresh color class.
- [supported] Large independent sets suffice for sparse-side progress.
- [unsupported] Dense-side progress can exploit other graph reductions.
- [supported] The earlier bound rounded an SDP and exploited second neighborhoods for low maximum degree graphs, and used the combinat
- [supported] The paper improves the sparse-side analysis and keeps the high-degree component.
- [supported] Failure of global rounding exposes useful local structure.
- [supported] A large second neighborhood or a controlled third neighborhood suffices for independent set guarantees.
- [supported] Conditioned local distributions give stronger vector colorings.
- [supported] The resulting independent set guarantee improves the final color bound.
- [supported] The input graph admits a proper three-coloring.
- [supported] A constant-level local-distribution relaxation supplies consistent moments.
- [supported] The analysis assumes exact SDP solutions for simplicity.
- [supported] The quantitative sparse-case argument applies for sufficiently large n.
- [supported] An SDP for vector κ-coloring searches over a positive semidefinite matrix X with X_ii = 1 and X_ij ≤ −1/(κ−1) on edges.
- [supported] A strict vector three-coloring sets edge dot products to −1/2.
- [supported] Gaussian rounding samples a direction r and selects vertices with r·vᵢ ≥ t; modified rounding deletes endpoints of a max
- [supported] A lower threshold selects more vertices but creates more conflicts.
- [supported] Decomposing rounding steps, cross-correlations stay small on typical retained walks.
- [supported] Two-step endpoint dot products with the root cluster near 1/4.
- [supported] At three steps the ideal dot product changes to −1/8.
- [supported] These correlations determine which stronger vector coloring becomes available.
- [CRITICAL] An (s, δ)-cover has a Gaussian projection reaching s with probability at least δ, and each unit vector reaches the thres
  - category: omitted_qualifier
- [supported] The union bound lower-bounds how many vectors the cover contains.
- [supported] Composition extends the cover argument to neighborhoods reached by longer walks; excess size over the union-bound scale 
- [supported] A large second neighborhood has endpoint correlations near or above 1/4.
- [supported] Conditioned color vectors provide a vector (2 + o(1))-coloring.
- [supported] KMS rounding extracts nearly the full neighborhood size up to suppressed factors.
- [supported] The proof removes walks that distort the expected geometry; remaining endpoints can still form a large group.
- [supported] Without pruning the three-step root correlation deviation is order √c; the pruning argument reduces it to order c.
- [supported] The smaller error keeps the third-level vector-coloring parameter below three.
- [supported] If the second-level cover is too inefficient, round it with a near-2 vector coloring; if efficient enough, compose a thi
- [supported] The worse of these two independent-set guarantees controls the bound.
- [supported] Sum-of-Squares vectors encode probabilities of small, consistent color assignments.
- [supported] In the construction, the root's color is fixed to red, red receives zero weight, and the other colors have opposite sign
- [supported] In the symmetric ideal case, conditioning on a red root gives endpoint red probability 1/4, squared norm of conditioned 
- [supported] The proof allows perturbations.
- [supported] Global success gives independent-set progress directly; failure invokes the second- or third-neighborhood guarantee.
- [supported] The degree-splitting theorem converts case-wise progress guarantees into coloring.
- [supported] Kawarabayashi, Thorup and Yoneda (2024) guarantee Õ(n^0.19747) colors for 3-colorable graphs in polynomial time.
- [supported] Bansal, Huang and Lee guarantee O(n^0.19539) colors for 3-colorable graphs in polynomial time.
- [supported] The proof uses c = 0.0393241 and a sufficiently large n at the degree scale used in Theorem 1.1.
- [supported] The joint guarantee at the balanced degree scale is an Ω(n^0.8046102) independent-set size, conditioned on failure of th
- [supported] Karger, Motwani and Sudan rounded a global vector three-coloring; Arora, Chlamtáč and Charikar / Chlamtáč rounded a seco
- [supported] The advance changes the sparse-side mechanism rather than the dense routine.
- [supported] The numerical check certifies an exponent from inequalities, with no training data required.
- [supported] The bound applies to promised three-colorable graphs; asymptotic exponents leave finite-instance performance open; the S
- [supported] A failed rounding is evidence about the vector configuration that can supply stronger edge separation and larger indepen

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
