# Evaluation Report — graph-coloring-UG30

- paper_id: graph-coloring
- profile_id: UG30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:18:16.214955Z
- model: glm-5.3-flash | reference_hash: 8b91f0575adb
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.362 |
| Essential claim recall | 0.222 |
| Unweighted required coverage | 0.342 |
| EG (evidence grounding, gated) | 0.118 |
| SF (scientific faithfulness) | 0.967 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 0.773 |
| Redundancy ratio (5-gram overlap) | 0.003 |
| Information density | 0.469 |
| Words / slide | 56.273 |
| Prerequisite ordering | 0.643 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.250 |
| CA delta (deck - prior) | 0.250 |

- required claims: 19 | evidence claims: 7 | assertions: 15
- slides: 22 (max 25)
- target w/s: 120.0 | word_count: 1238.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2, 3, 4, 6] critical=False
  - missing: A wide gap between algorithms and hardness not explicitly stated
- C02: verdict=partial score=0.5 depth=1 slides=[20] critical=False
  - missing: Kawarabayashi–Thorup–Yoneda STOC 2024 attribution, SDP stagnation since 2007
- C03: verdict=complete score=1.0 depth=2 slides=[20, 21] critical=False
- C04: verdict=partial score=0.5 depth=1 slides=[13, 14, 17] critical=False
  - missing: First progress in nearly two decades, ACC/Chlamtáč attribution
- C05: verdict=partial score=0.5 depth=2 slides=[14, 15, 16, 17] critical=False
  - missing: Explicit three-step walk vectors and pairwise near-orthogonality
- C06: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: uℓ = normalized difference construction, uℓ1·uℓ2 = −2/3, SoS local distribution derivation
- C07: verdict=complete score=1.0 depth=2 slides=[17, 15] critical=False
  - missing: The O(√(c′t)) loss-term qualification
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Three-step pruning claim, −1/8 + Θ(c) bound, c = 0.01 example
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Ω(min{f_c′, g_c′}) bound, all parameters and conditions
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Ω(n^0.8046102) independent set and parameter choices
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 1/(5+3c) < 0.19539 reasoning with c = 0.0393241
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: KMS guarantee for vector 3-colorings and κ-coloring generalization
- C13: verdict=partial score=0.5 depth=1 slides=[20, 19] critical=False
  - missing: KTY24 mechanism: combinatorial + second-level SDP combination
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 3.2 statement and formula
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 3.4 statement and t = 1/4 special case
- C17: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: 3-round SoS/Lasserre origin, v(i,R) formula, vi·vj = −1/2 on edges
- C18: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: KMS′ vs KMS distinction, symmetric edge packing
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Polynomial-time solvability of constant-round SoS, local-distribution inner product interpretation
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 4.14, Gaussian isoperimetry loss source, ACC06 Conjecture 1

## Evidence diagnostics

- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[11]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[19, 20]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[20]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] A polynomial-time algorithm is given that colors any n-vertex 3-colorable graph using n^0.19539 (up to a constant multip
- [supported] The algorithm runs in polynomial time in the input size.
- [supported] Finding a valid three-color assignment for a 3-colorable graph is computationally hard in general.
- [supported] The method uses an SDP assigning unit vectors to vertices, where connected vertices' vectors point far apart and unconne
- [supported] A random direction is used to select vertices whose vectors point strongly that way, and conflict checks extract an inde
- [supported] A maximal matching over conflicting selected vertices is built and both endpoints of each matched edge are removed to el
- [supported] In the bounded (low) maximum degree regime, a random direction already finds useful independent sets, improving the over
- [supported] A separate known combinatorial algorithm handles the high minimum degree regime, and an overall bound comes from balanci
- [supported] When a sampled independent set loses too many vertices to conflicts, the pattern of losses reveals structure in nearby v
- [partial] In the two-step case, if many usable endpoints exist, the two-step neighborhood nearly separates into two sides and can 
- [supported] Extending walks to three steps can introduce poorly aligned vectors; the proof removes such walks, and the remaining end
- [supported] The proof has a two-case split: many more two-step endpoints than expected yields a large two-step group, while few enou
- [supported] A '2½-coloring' is a vector coloring where endpoints of each edge must satisfy a stronger angular separation, which help
- [supported] A degree-splitting theorem combines the improved sparse (low maximum degree) case with the known dense (high minimum deg
- [supported] The exponent 0.19539 describes how the guaranteed color budget scales with graph size n, with a constant multiplier allo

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
