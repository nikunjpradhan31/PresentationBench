# Evaluation Report — sha256-preimages-RES30

- paper_id: sha256-preimages
- profile_id: RES30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:54:29.764088Z
- model: glm-5.3-flash | reference_hash: ce6195a475a1
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.573 |
| Essential claim recall | 0.400 |
| Unweighted required coverage | 0.553 |
| EG (evidence grounding, gated) | 0.611 |
| SF (scientific faithfulness) | 0.986 |
| Critical errors | 0 |
| Depth fit | 0.787 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.947 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.146 |
| Redundancy ratio (5-gram overlap) | 0.007 |
| Information density | 0.465 |
| Words / slide | 55.750 |
| Prerequisite ordering | 0.536 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 19 | evidence claims: 7 | assertions: 35
- slides: 24 (max 25)
- target w/s: 120.0 | word_count: 1338.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: Theoretical step count 24–47, 2^240–2^255.6 evaluation costs, Explicit statement that padded practical preimages are limited to 19–20 steps
- C02: verdict=partial score=0.5 depth=2 slides=[10, 4] critical=False
  - missing: 72 padding bits figure, W15/W14/W13 specific values, framing as the central barrier for arbitrary-target padded inversion
- C03: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Pivot bit specification, 100% inner-loop validity, absorption of W15/W14, a5=a6 shaping
- C04: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: Theorem statement with e9=e10=0xffffffff, S, D, and both conjuncts, independence of a6 and Σ0(a9)
- C05: verdict=partial score=0.5 depth=3 slides=[12] critical=False
  - missing: 99.99% pre-Σ0(a9) pruning figure, survivor count 1,660–2,149, 100% completeness / brute-force validation on 300 blocks
- C06: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: Closed-form for L(T) and bits b0, b12, zero-table characterization (deck says 'small root tables'), verification on 10^6 words + boundary cases
- C07: verdict=complete score=1.0 depth=4 slides=[17] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[18, 19] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[19, 20] critical=False
  - missing: Expected 33.14 min, Observed 21.10 min on 10-core M4, target-deadbeef condition
- C10: verdict=partial score=0.5 depth=2 slides=[21, 6, 22] critical=False
  - missing: 46-witness count and 16/16/13/1 breakdown, verify_all_witnesses.py with 48 checks, <1 s verification time, specific demonstration targets
- C11: verdict=partial score=0.5 depth=2 slides=[13, 14] critical=False
  - missing: 6.00 GiB nested table details (82.976%, 57.13%), 16.00 GiB 2-way (89.7935%, 72.399%), 32.00 GiB 4-way (99.5906%, 98.777%), 16-bit lower-half storage
- C12: verdict=partial score=0.5 depth=1 slides=[15, 16] critical=False
  - missing: 6,242.8 sol19/s CPU rate, 24,228 CPU-ref per sol19, GPU 53,847.5–73,560.5 and 132,888.7 sol19/s figures
- C13: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: All quantitative elimination/rejection percentages, w_thresh and w_lo,thresh values, Binomial-tail derivation
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Universe U estimate, twin pair count, 12 of 16 solved by twin2, 4 solved by non-twin reservoir kernels
- C15: verdict=complete score=1.0 depth=2 slides=[7, 15] critical=False
- C16: verdict=complete score=1.0 depth=2 slides=[7, 23, 24] critical=False
- C17: verdict=complete score=1.0 depth=3 slides=[23, 24] critical=False
- C18: verdict=partial score=0.5 depth=1 slides=[21] critical=False
  - missing: W15=952=0x3b8, claim that first block can be arbitrary ASCII at identical cost, SHA-256("") demonstration example
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Zero-a3 manifold pinning, 48.0 GiB table set and 45 s build, 2.16 million sol19/s rate, majority-function vanishing for all a4

## Evidence diagnostics

- C05: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[12]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 19]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[19, 20, 15]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[6, 21, 22]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Practical preimages for 19- and 20-step SHA-256 with standard padding are demonstrated, with chosen-target inversion usi
- [supported] The work compares constraints and costs by separating the prescribed target from the restricted message search, tracing 
- [supported] The work extends a selector-saturation and backward-padding line of work and combines exact padding treatment with stage
- [supported] The paper includes arbitrary prescribed targets for the padded reduced hash.
- [partial] The attacked functions considered are chosen-target padded hash (standard IV, feed-forward, FIPS 180-4 padding), unpadde
  - category: method_misrepresentation
- [supported] Zaikin demonstrated 19-step practical compression inversion for an all-ones target without padding.
- [supported] Basra demonstrated 19–20-step unpadded results plus 20-step standard padding for a structured target.
- [supported] Wain demonstrated 19–20-step standard-padded hash for prescribed targets.
- [supported] Earlier theoretical bounds at more steps occupy a different cost regime.
- [supported] The paper reports witnesses for both retained step counts (19 and 20).
- [supported] Practical demonstrations use unrestricted target selection and structured messages.
- [supported] The target is a prescribed 256-bit value and candidate inputs occupy a structured internal-state subspace.
- [supported] Two message lengths are demonstrated.
- [supported] Arbitrary targets and arbitrary candidate-message searches are distinct claims.
- [supported] The experiment uses standard initialization, standard padding, feed-forward, and a reduced step count of 19 or 20 of the
- [supported] Algebraic padding inversion enforces a format condition while preserving state freedom; causal equivalence enables exact
- [supported] The construction makes one padding constraint algebraically solvable, preserving degrees of freedom used elsewhere.
- [supported] The paper proves a partial compatibility condition is exact, and failing it rules out every extension in the branch.
- [supported] The reported pruning saving concerns search nodes within the right-hand context construction.
- [supported] On the paper's seven-stage tree, the unpruned tree has 2^24 candidate nodes, the mean visited nodes is 43,580, and pruni
- [supported] The pruning report is a node-count comparison for one stage, separate from end-to-end runtime.
- [supported] The solver stores partial information in a lookup structure, and an inverse over two-element arithmetic recovers complem
- [supported] Capacity constraints can leave inverse roots unstored, coverage compounds across indexed lookup levels, and exact recons
- [supported] A partial match must also pass the terminal schedule condition and independent confirmation that the reduced hash produc
- [supported] Bridge throughput counts an intermediate object; final preimage cost uses a success model.
- [supported] Three costs are measured separately: table construction (one-time, amortizable), candidate search (online throughput), a
- [supported] For the 19-step search on one Apple M4 CPU core across 14 public-label targets with standard padding, the median target 
- [supported] For the padded 20-step hash with a prescribed 256-bit target, cost is about 191 node-hours on a 10-core Apple M4 CPU nod
- [supported] One additional step changes the time scale sharply in this construction.
- [supported] The padded 20-step hash costs approximately 2^46.6 CPU-reference evaluations, and the unpadded 20-step compression costs
- [supported] Freeing the block format enables a different construction; the padded-vs-unpadded comparison is not a single-component a
- [supported] The witnesses include 55-byte one-block messages (padding completes the block) and 119-byte two-block messages, includin
- [supported] Forward verification establishes correctness of a found witness independently of the search process.
- [supported] The paper's step range is 19–20 of 64; the searched subspace provides a limited budget of free choices; the evidence pro
- [supported] The findings characterize the two reduced variants, which use 19 or 20 of 64 standard steps, with the search restricted 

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
