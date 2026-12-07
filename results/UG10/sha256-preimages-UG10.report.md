# Evaluation Report — sha256-preimages-UG10

- paper_id: sha256-preimages
- profile_id: UG10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:49:45.232257Z
- model: glm-5.3-flash | reference_hash: ce6195a475a1
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.156 |
| Essential claim recall | 0.200 |
| Unweighted required coverage | 0.132 |
| EG (evidence grounding, gated) | 0.333 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.917 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.750 |
| Audience adaptation | 0.917 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 0.750 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.350 |
| Words / slide | 52.500 |
| Prerequisite ordering | 1.000 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.083 |
| CA delta (deck - prior) | 0.083 |

- required claims: 19 | evidence claims: 7 | assertions: 11
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 525.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theoretical preimage complexity figures, Theory/practice divide framing, Unpadded practical targets note
- C02: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Padding-bit conditions, Decoupling conditions
- C03: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All technical content of the claim
- C04: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theorem 1 statement
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Node-evaluation statistics, Completeness verification
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theorem 2 content
- C07: verdict=complete score=1.0 depth=2 slides=[8] critical=False
- C08: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 246.6 CPU-ref evaluations figure, CPU-ref definition
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Zero-a3 bridge results
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Witness counts, Verification details
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All table statistics
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All throughput figures
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Pruning statistics
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Twin-pair statistics
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Heuristic model discussion
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Subspace restriction caveats
- C17: verdict=complete score=1.0 depth=2 slides=[10] critical=False
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Multi-block result
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All Zero-a3 figures

## Evidence diagnostics

- C05: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [external_context] A hash produces a fixed-length digest (fingerprint) of a message of arbitrary length; SHA-256 produces a 256-bit digest.
- [external_context] A preimage is a message that produces a chosen target digest; finding one means starting from a digest and finding a mes
- [supported] SHA-256 processes messages in fixed-size blocks, with padding that adds a marker, fills space, and records the original 
- [supported] A block can produce a digest yet fail to represent a valid padded message.
- [supported] The hash starts from a defined initial state, each step updates the state using message-derived data, and the final stat
- [supported] The paper varies the number of steps while retaining the standard message format.
- [supported] The method uses internal hash structure: keeping the padding condition satisfied, discarding partial candidates that vio
- [supported] For the 19-step search with standard padding on 14 public-label targets, online time on one Apple M4 CPU core had a medi
- [supported] For the 20-step search with a prescribed 256-bit target, reported cost was about 191 node-hours on a 10-core Apple M4 CP
- [supported] Adding one step (19 to 20) sharply increases the required computation time scale.
- [supported] The paper's results concern 19- or 20-step reduced variants while standard SHA-256 uses 64 steps, and the reduced varian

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
