# Evaluation Report — sha256-preimages-RES10

- paper_id: sha256-preimages
- profile_id: RES10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:53:12.975975Z
- model: glm-5.3-flash | reference_hash: ce6195a475a1
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.354 |
| Essential claim recall | 0.300 |
| Unweighted required coverage | 0.316 |
| EG (evidence grounding, gated) | 0.528 |
| SF (scientific faithfulness) | 0.981 |
| Critical errors | 0 |
| Depth fit | 0.967 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.992 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.700 |
| Redundancy ratio (5-gram overlap) | 0.006 |
| Information density | 0.379 |
| Words / slide | 56.900 |
| Prerequisite ordering | 0.714 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.250 |
| CA delta (deck - prior) | 0.250 |

- required claims: 19 | evidence claims: 7 | assertions: 27
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 569.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 24–47 step theoretical attacks, 2^240–2^255.6 complexity range, unpadded/structured practical demonstrations detail, 19–20 step unsolved padded preimages
- C02: verdict=partial score=0.5 depth=1 slides=[3] critical=False
  - missing: 72 padding bits specifics, W15/W14/W13 constraints, selector-saturation and majority-absorption decoupling conditions
- C03: verdict=missing score=0.0 depth=1 slides=[4] critical=False
  - missing: 8 pivot bits {18,25..31} of σ1(e13), 100% inner-loop validity, absorption into (a8,a7), a5=a6 exact shaping
- C04: verdict=missing score=0.0 depth=1 slides=[4] critical=False
  - missing: Theorem 1 statement, e9=e10=0xffffffff, carry-Sudoku equivalence conditions
- C05: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: pre-σ0(a9) pruning 99.99%, 1,660–2,149 survivors, completeness verification detail
- C06: verdict=missing score=0.0 depth=0 slides=[4] critical=True
  - missing: Theorem 2 closed form, zero lookup tables, 10^6 + 3×2^16 verification with 0 mismatches
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[7, 8] critical=False
  - missing: CPU-ref conversion constants (minor)
- C09: verdict=complete score=1.0 depth=3 slides=[8] critical=False
  - missing: 33.14 min expected / 21.10 min observed runtimes, Zero-a3 name (minor)
- C10: verdict=missing score=0.0 depth=1 slides=[3] critical=False
  - missing: 46 witnesses with per-category counts, 48 checks, verification time
- C11: verdict=missing score=0.0 depth=0 slides=[4] critical=False
  - missing: 6/16/32 GiB table figures, 82.976% etc. coverage/survival numbers, 16-bit half storage
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 6,242.8 sol19/s, 24,228 CPU-ref per sol19, GPU telemetry rates
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 81.15%/70.17% Level-3 elimination, 59.82%/3.84% Level-2 rejection
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: universe estimate, twin pair count, 12 of 16 solved by twins
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 2^-32 heuristic survival, det_F2(σ0)=1 uniformity caveat
- C16: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: [E8]/[E11]/[E13]/[E22] manifold definition, negative results as construction-specific, MitM/biclique analogy
- C17: verdict=complete score=1.0 depth=2 slides=[10] critical=False
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 119-byte two-block message, W15=952, chaining state IV' construction
- C19: verdict=missing score=0.0 depth=0 slides=[8] critical=False
  - missing: Zero-a3 manifold pins, 16/48 GiB tables and 45 s build, 2.16 million sol19/s

## Evidence diagnostics

- C05: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[5]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7, 8]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] The paper describes practical chosen-target inversion of SHA-256 with standard IV, feed-forward, and FIPS 180-4 padding 
- [supported] Chosen-target padded hash experiments use standard IV, feed-forward, and FIPS 180-4 padding; unpadded compression uses a
- [supported] The paper reports witnesses for both retained step counts (19 and 20)
- [supported] The construction treats padding as an exact constraint
- [supported] Partial compatibility tests reduce work before final checks
- [partial] The claim concerns practical demonstrations with unrestricted target selection and structured messages
  - category: scope_expansion
- [supported] Algebraic padding inversion enforces a format condition while preserving state freedom
- [supported] Causal equivalence enables exact pruning across partial assignments
- [supported] Binary linear reconstruction supports small root tables
- [supported] The paper pairs structural techniques with hardware-specific layouts and separates their effects in reporting
- [supported] The unpruned tree scale is 2^24 candidate nodes
- [supported] Mean visited nodes is 43,580
- [supported] Reported pruning is 99.74%, about 385× fewer node visits
- [supported] Median online time for the 19-step target is 19.45 s (rounded to 19.5 s) on one Apple M4 CPU core
- [supported] Observed 19-step online time range is 1.2–86.4 s
- [supported] A separate one-time table build takes about 18 s
- [supported] The padded 20-step hash search with a prescribed 256-bit target costs about 191 node-hours on a 10-core Apple M4 CPU nod
- [supported] The same 20-step search costs about 9.0–22.2 GPU-hours on one NVIDIA L4 across production configurations
- [supported] One additional step (19 to 20) changes the time scale sharply in this construction
- [supported] Standard padded 20-step hash costs an estimated 2^46.6 CPU-reference evaluations
- [supported] Companion unpadded compression construction costs an estimated 2^38.1 CPU-reference evaluations
- [supported] Zaikin demonstrates 19-step practical compression inversion for an all-ones target without padding
- [supported] Basra demonstrates 19–20-step unpadded results plus 20-step standard padding for a structured target
- [supported] Wain demonstrates 19–20-step standard-padded hash for prescribed targets
- [supported] Valid padding and prescribed targets close an experimental gap
- [supported] The search remains restricted to a structured family
- [supported] The findings characterize two reduced variants using 19 or 20 of 64 standard steps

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
