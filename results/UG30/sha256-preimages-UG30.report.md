# Evaluation Report — sha256-preimages-UG30

- paper_id: sha256-preimages
- profile_id: UG30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:50:39.257900Z
- model: glm-5.3-flash | reference_hash: ce6195a475a1
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.323 |
| Essential claim recall | 0.200 |
| Unweighted required coverage | 0.289 |
| EG (evidence grounding, gated) | 0.333 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.950 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.988 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 0.738 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.460 |
| Words / slide | 55.190 |
| Prerequisite ordering | 0.538 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.167 |
| CA delta (deck - prior) | 0.167 |

- required claims: 19 | evidence claims: 7 | assertions: 18
- slides: 21 (max 25)
- target w/s: 120.0 | word_count: 1159.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[13, 20] critical=False
  - missing: 24–47-step theoretical range, 2^240–2^255.6 cost figures, FIPS 180-4 padding in theoretical attacks, explicit statement that 19–20-step arbitrary-target padded preimages were unsolved before
- C02: verdict=partial score=0.5 depth=1 slides=[6, 12] critical=False
  - missing: 72-bit padding detail (W15=440, W14=0, 0x80), selector-saturation and majority-absorption decoupling conditions, framing of their simultaneous satisfaction as the central barrier
- C03: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: pivot-bit mechanism, 100% inner-loop validity, backward absorption of W15/W14, exact a5=a6 shaping
- C04: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Theorem 1 statement, carry condition independent of a6, selector saturation requirement
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all quantitative pruning statistics, completeness verification against brute force
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: closed-form recovery formulas, zero lookup tables fact, verification with 0 mismatches
- C07: verdict=complete score=1.0 depth=2 slides=[16, 17] critical=False
  - missing: soft shaping popcount(a5⊕a6)≤3 implementation detail (minor)
- C08: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: 246.6 CPU-ref evaluation figure, CPU-ref definition and conversion factors, GPU figures as supplementary slice telemetry
- C09: verdict=partial score=0.5 depth=1 slides=[13] critical=False
  - missing: Zero-a3 bridge designation, 238.1 CPU-ref cost, expected/observed timing figures, deadbeef target
- C10: verdict=partial score=0.5 depth=1 slides=[15, 19] critical=False
  - missing: 46-witness total and category breakdown, 48 checks in verify_all_witnesses.py, <1 s verification time, 0^256 preimage
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 6/16/32 GiB table parameters, coverage and survival percentages, 16-bit preimage-half storage design
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all CPU and GPU throughput figures, CPU-ref per sol19, twin throughput
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all elimination/rejection percentages, threshold values, Binomial-tail derivation
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: universe estimate, twin-pair count, 12/16 twin-solved targets, reservoir-kernel fallback
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: heuristic 2^-32 survival model, det_F2(σ0)=1 caveat
- C16: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: 55-byte manifold definition via [E8]/[E11]/[E13]/[E22], 15 negative-result directions and their construction-specific scope
- C17: verdict=complete score=1.0 depth=1 slides=[20, 21] critical=False
- C18: verdict=partial score=0.5 depth=1 slides=[19] critical=False
  - missing: arbitrary plain ASCII first block, identical complexity assertion, W15=952, demonstration for SHA-256("") target
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Zero-a3 pinning conditions, table memory and build time, sol19 rate

## Evidence diagnostics

- C05: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[14]
- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16, 17]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18]
- C09: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[13]
- C10: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[15, 19]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[14]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [external_context] SHA-256 stands for Secure Hash Algorithm 256 and its digest is 256 bits long.
- [external_context] A message that produces a chosen target digest is a preimage.
- [supported] The hash processes messages in blocks of fixed size, padding adds a marker and fills space, and padding records the orig
- [supported] A block can produce a digest yet fail to represent a valid padded message.
- [supported] The paper changes the number of steps and retains the message format.
- [supported] The study uses properties of the internal computation to shrink the search (padding maintenance, pruning, and reduced-ha
- [supported] Fixing a message length fixes the format of its ending, which the method treats as a requirement from the start while ot
- [supported] Step count alone cannot fairly compare earlier results: practical compression inversion, practical structured-target has
- [supported] A failing partial condition rules out its extensions, and the full reduced hash provides the final test.
- [supported] All 14 of 14 public-label targets in the single-block suite were checked for both the 19-step and 20-step padded hashes.
- [supported] For the 19-step padded hash on one Apple M4 CPU core across 14 public-label targets, the median online time was 19.45 s 
- [supported] The 19-step configuration uses a separate one-time table build of about 18 s.
- [supported] The 19-step default single-core configuration reports one-time precomputation of 16.8–19.1 s, persistent memory of 2.062
- [supported] The 20-step padded hash search costs about 191 node-hours on a 10-core Apple M4 CPU node with 16 threads, and about 9.0–
- [supported] One additional step (19 to 20) changes the time scale sharply in this construction.
- [supported] Witnesses include 55-byte one-block messages and 119-byte two-block messages (with a fixed text first block), the latter
- [supported] The paper evaluates 19- or 20-step reduced versions while standard SHA-256 uses 64 steps, retaining the full 256-bit dig
- [supported] The experiments span an externally chosen digest and multiple witness settings, and the security scope remains the 19- a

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
