# Evaluation Report — sha256-preimages-GRAD30

- paper_id: sha256-preimages
- profile_id: GRAD30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:52:17.762047Z
- model: glm-5.3-flash | reference_hash: ce6195a475a1
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.510 |
| Essential claim recall | 0.200 |
| Unweighted required coverage | 0.500 |
| EG (evidence grounding, gated) | 0.333 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.750 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.938 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.167 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.468 |
| Words / slide | 56.143 |
| Prerequisite ordering | 0.429 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.125 |
| CA delta (deck - prior) | 0.125 |

- required claims: 19 | evidence claims: 7 | assertions: 29
- slides: 21 (max 25)
- target w/s: 120.0 | word_count: 1179.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[14, 5] critical=False
  - missing: 2^240–2^255.6 complexity range, 24–47 theoretical step range, 19–20 step boundary for practical padded preimages
- C02: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 72 padding-bit condition specifics, decoupling conditions and their simultaneous satisfaction as the central barrier
- C03: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all specific mechanism and performance figures
- C04: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: the precise iff conditions and selector-saturation prerequisites of Theorem 1
- C05: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: all numeric pruning and completeness figures
- C06: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: closed-form expression details, verification statistics
- C07: verdict=complete score=1.0 depth=2 slides=[15, 16, 5] critical=False
  - missing: soft shaping popcount ≤3 qualification (minor)
- C08: verdict=partial score=0.5 depth=2 slides=[17] critical=False
  - missing: 246.6 CPU-ref figure, CPU-ref conversion definition
- C09: verdict=partial score=0.5 depth=1 slides=[14, 19] critical=False
  - missing: all numeric cost and timing figures, Zero-a3 bridge identity
- C10: verdict=partial score=0.5 depth=1 slides=[18, 19] critical=False
  - missing: 46-witness count and breakdown, 48 verification checks, <1 s verification time, specific targets SHA-256("abc") and 0^256
- C11: verdict=partial score=0.5 depth=1 slides=[11] critical=False
  - missing: 6/16/32 GiB sizes, 82.976%, 57.13%, 89.7935%, 99.5906%, etc. figures, 16-bit lower-half storage detail
- C12: verdict=partial score=0.5 depth=1 slides=[13, 12] critical=False
  - missing: all CPU and GPU sol19 throughput figures
- C13: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: 81.15%, 70.17%, 59.82%, 3.84%, threshold values
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: U, N_twins, twin solve counts, 4-way reservoir kernel
- C15: verdict=complete score=1.0 depth=2 slides=[7, 12] critical=False
  - missing: det_F2(σ0)=1 detail (minor)
- C16: verdict=partial score=0.5 depth=1 slides=[7, 20, 6] critical=False
  - missing: 15 evaluated negative-result directions
- C17: verdict=complete score=1.0 depth=2 slides=[20, 21, 4] critical=False
- C18: verdict=partial score=0.5 depth=1 slides=[18] critical=False
  - missing: 119-byte figure, W15=952, identical complexity statement
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all Zero-a3 mechanism and performance figures

## Evidence diagnostics

- C05: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[10]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[15, 16]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C09: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C10: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[18, 19]
- C13: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[8, 10]
- C14: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[11]

## Faithfulness diagnostics

- [supported] The paper presents practical preimages for 19- and 20-step SHA-256 with standard padding
- [supported] A preimage is an input message M for a digest fixed before the search, and the digest has 256 bits
- [supported] The experiment retains padding, the standard initial state, and feed-forward, where feed-forward combines the working st
- [supported] The varied parameter is the number of internal update steps (19 or 20 of the standard 64 steps)
- [supported] Prior reduced-step experiments include unconstrained compression blocks and some padded demonstrations allow only specia
- [supported] The paper reports witnesses for both retained step counts (19 and 20)
- [supported] The construction treats padding as an exact constraint and partial compatibility tests reduce work before final checks
- [supported] The claim concerns practical demonstrations with unrestricted target selection and structured messages
- [supported] Candidate inputs occupy a structured internal-state subspace and two message lengths are demonstrated
- [supported] Expected cost reasoning uses a model for terminal success
- [supported] Arbitrary targets and arbitrary candidate-message searches are distinct claims
- [supported] The three mechanisms are exact padding treatment, partial consistency checks, and compact reconstruction trading lookup 
- [supported] The fixed-length message must satisfy a prescribed padding pattern, and the construction makes one padding constraint al
- [supported] Low-order arithmetic can constrain compatibility before higher parts are assigned, and the paper proves a partial compat
- [supported] Failing the partial compatibility condition rules out every extension in the branch, saving search nodes within the righ
- [supported] The solver stores partial information in a lookup structure and an inverse over two-element arithmetic recovers compleme
- [supported] Bridge throughput counts an intermediate object; final preimage cost uses a success model
- [supported] Costs are split into table construction (one-time, amortizable), candidate search (online throughput), and verification 
- [supported] Step count alone cannot fairly compare earlier results: practical compression inversion, practical structured-target has
- [supported] For 19-step search on one Apple M4 CPU core across 14 public-label targets with standard padding, the median time was 19
- [supported] For 19-step default single-core configuration, one-time precomputation was 16.8–19.1 s, persistent memory 2.0625 GiB, an
- [supported] For the padded 20-step hash with a prescribed 256-bit target, reported costs were about 191 node-hours on a 10-core Appl
- [supported] One additional step (19 to 20) changes the time scale sharply in this construction
- [supported] Witnesses include 55-byte one-block messages (padding completes the block) and 119-byte two-block messages including a f
- [supported] Forward verification establishes correctness of a found witness independently of the search process
- [supported] The searched subspace provides a limited budget of free choices; success modeling and table coverage affect the runtime 
- [supported] The paper's step range is 19–20 of 64, and the evidence provides neither a universal lower bound nor a practical result 
- [supported] The practical costs differ sharply between the 19- and 20-step counts, and the security scope remains the 19- and 20-ste
- [supported] The study preserves standard message formatting in the reduced variants and spans an externally chosen digest and multip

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
