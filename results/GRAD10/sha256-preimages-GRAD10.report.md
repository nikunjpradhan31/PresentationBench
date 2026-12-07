# Evaluation Report — sha256-preimages-GRAD10

- paper_id: sha256-preimages
- profile_id: GRAD10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:51:23.346860Z
- model: glm-5.3-flash | reference_hash: ce6195a475a1
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.250 |
| Essential claim recall | 0.200 |
| Unweighted required coverage | 0.211 |
| EG (evidence grounding, gated) | 0.333 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.917 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.979 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.200 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.383 |
| Words / slide | 57.400 |
| Prerequisite ordering | 0.429 |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.167 |
| CA delta (deck - prior) | 0.167 |

- required claims: 19 | evidence claims: 7 | assertions: 22
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 574.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[3, 10] critical=False
  - missing: 24-47 step theoretical attacks, 2^240-2^255.6 complexity figures
- C02: verdict=partial score=0.5 depth=1 slides=[4, 6] critical=False
  - missing: 72-bit padding specifics, selector-saturation / majority-absorption decoupling conditions
- C03: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all technical specifics of the padding-byte inversion
- C04: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theorem 1 statement and conditions
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all quantitative pruning statistics
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theorem 2 formulas and verification statistics
- C07: verdict=complete score=1.0 depth=2 slides=[7] critical=False
- C08: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: 246.6 CPU-ref evaluation figure, CPU-ref conversion definition
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Zero-a3 bridge and all quantitative results
- C10: verdict=partial score=0.5 depth=1 slides=[4, 9] critical=False
  - missing: witness counts and breakdown, verification check count and runtime, specific example targets
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all table memory and coverage/survival statistics
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all sol19/s and CPU-ref-per-sol19 figures
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all Level-2/Level-3 pruning percentages
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: twin-pair statistics and target outcome
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: heuristic survival model and uniformity caveat
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: subspace-restriction scope statement, construction-specific negative results caveat
- C17: verdict=complete score=1.0 depth=1 slides=[5, 10] critical=False
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: entire multi-block chaining result
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: manifold pinning, table build details, throughput figures

## Evidence diagnostics

- C05: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C10: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[4, 9]
- C13: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[6]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Inverting a specified 256-bit reduced-step SHA-256 digest with standard padding, standard initial state, and feed-forwar
- [supported] A preimage is an input message M for a digest fixed before the search.
- [supported] Feed-forward combines the working state with the input chaining state.
- [supported] The varied parameter is the number of internal update steps.
- [supported] Padding narrows the admissible search domain.
- [supported] Prior reduced-step experiments include unconstrained compression blocks.
- [supported] Some padded demonstrations allow only a specially structured target.
- [supported] The present target digest may be supplied externally.
- [supported] The paper reports witnesses for both 19- and 20-step variants under standard padding.
- [supported] The construction treats padding as an exact constraint.
- [supported] Partial compatibility tests reduce work before final checks.
- [supported] Reduced step count runs 19 or 20 of the standard 64 steps.
- [supported] The 19-step search has median online time 19.45 s (rounded to 19.5 s) on one Apple M4 CPU core across 14 public-label ta
- [supported] Observed online range for the 19-step search is 1.2–86.4 s.
- [supported] A separate one-time table build takes about 18 s.
- [supported] The padded 20-step search with a prescribed 256-bit target costs about 191 node-hours on a 10-core Apple M4 CPU node wit
- [supported] One NVIDIA L4 GPU takes about 9.0–22.2 GPU-hours for the 20-step search across production configurations.
- [supported] One additional step changes the time scale sharply in this construction.
- [supported] Forward computation of the digest verifies a found witness independently of the search process.
- [supported] The study preserves standard message formatting in the reduced variants.
- [supported] The practical costs differ sharply between the 19- and 20-step counts.
- [supported] The security scope remains the 19- and 20-step variants.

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
