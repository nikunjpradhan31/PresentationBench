# Evaluation Report — graph-coloring-UG10

- paper_id: graph-coloring
- profile_id: UG10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:17:25.410371Z
- model: glm-5.3-flash | reference_hash: 8b91f0575adb
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.372 |
| Essential claim recall | 0.333 |
| Unweighted required coverage | 0.342 |
| EG (evidence grounding, gated) | 0.147 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.750 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.385 |
| Words / slide | 57.800 |
| Prerequisite ordering | 0.400 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.167 |
| CA delta (deck - prior) | 0.167 |

- required claims: 19 | evidence claims: 7 | assertions: 13
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 578.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[1, 2, 3, 5, 10] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: author attribution [KTY24], no SDP progress since 2007
- C03: verdict=complete score=1.0 depth=1 slides=[9, 10] critical=False
- C04: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: 'first progress in nearly two decades' claim, ACC/Chlamtáč attribution
- C05: verdict=complete score=1.0 depth=2 slides=[8] critical=False
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: vector 5/2-coloring construction, SoS local distributions, -2/3 inner product
- C07: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: vector 2-coloring branch, cover composition and loss terms
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: pruning extension, -1/8 inner product analysis, c=0.01 example
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: KMS' failure win-win bound, f_c' and g_c' expressions
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: parameter choices, Omega(n^0.8046102) independent set
- C11: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 1/(5+3c) computation, Cor. 2.7 / KT17 combination theorem
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: KMS independent-set guarantee, vector kappa-coloring generalization
- C13: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: KTY24 attribution, combinatorial + SDP combination mechanism
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 3.2 statement
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Lemma 3.4 statement
- C17: verdict=partial score=0.5 depth=1 slides=[6] critical=False
  - missing: 3-round SoS/Lasserre relaxation, v(i,R) formula, strictness (vi·vj = -1/2)
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: KMS' variant steps, symmetric packing
- C19: verdict=partial score=0.5 depth=0 slides=[6] critical=False
  - missing: constant-round SoS solvability, local-distribution interpretation of inner products
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: cover composition lemma, Gaussian isoperimetry discussion

## Evidence diagnostics

- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C11: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[9]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[9]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] The paper studies coloring 3-colorable graphs: how few colors a fast algorithm can guarantee.
- [external_context] Graph coloring models assignments where some pairs of tasks cannot share a slot: each vertex is a task, an edge marks tw
- [supported] A proper coloring assigns different colors to the endpoints of every edge; 3-colorable means at least one proper colorin
- [supported] The three-color assignment itself can still be hard to find even when guaranteed to exist.
- [supported] An independent set is a group of vertices with no edges between them; such a group can be given one color, and larger gr
- [supported] Finding a valid three-color assignment is computationally hard in general; the paper assumes a graph guaranteed to admit
- [supported] A semidefinite program assigns unit vectors (arrows) to vertices with connected vertices' arrows pointing far apart and 
- [supported] The method picks a random direction, selects vertices whose arrows point strongly in that direction, and removes edges t
- [supported] The paper's contribution identifies structured neighborhoods from a failed sample, extends selected two-step walks by on
- [supported] Previous best result (2024): worst-case color budget for n-vertex 3-colorable graphs grows as n^0.19747 with extra logar
- [supported] New result in this paper: worst-case color budget grows as n^0.19539, up to a constant multiplier.
- [supported] The smaller exponent 0.19539 gives a tighter guarantee for very large graphs; the input graph must admit a proper three-
- [supported] Open question: how much further can the guaranteed color count fall?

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
