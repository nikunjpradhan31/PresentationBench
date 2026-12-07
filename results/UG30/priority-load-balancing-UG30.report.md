# Evaluation Report — priority-load-balancing-UG30

- paper_id: priority-load-balancing
- profile_id: UG30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:40:17.615448Z
- model: glm-5.3-flash | reference_hash: a736d6921a80
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.646 |
| Essential claim recall | 0.600 |
| Unweighted required coverage | 0.605 |
| EG (evidence grounding, gated) | 0.577 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.963 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.991 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.476 |
| Redundancy ratio (5-gram overlap) | 0.011 |
| Information density | 0.468 |
| Words / slide | 56.190 |
| Prerequisite ordering | 0.786 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.542 |
| CA delta (deck - prior) | 0.542 |

- required claims: 19 | evidence claims: 5 | assertions: 18
- slides: 21 (max 25)
- target w/s: 120.0 | word_count: 1180.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[1, 3, 6, 7] critical=False
  - missing: The precise phrasing that DB engine does not encode priority class is not shown verbatim, but the trade-off framing conveys the meaning.
- C02: verdict=partial score=0.5 depth=1 slides=[15] critical=False
  - missing: PostgreSQL lacks native priority mechanisms (with citation), Load balancer described as unexploited locus explicitly
- C03: verdict=complete score=1.0 depth=2 slides=[6] critical=False
- C04: verdict=partial score=0.5 depth=1 slides=[2, 8, 9] critical=False
  - missing: Formalization contribution, Open-source JDBC implementation
- C05: verdict=complete score=1.0 depth=3 slides=[8, 9, 10, 12] critical=False
  - missing: Notation K = |RP|+|RF|+|RM| is simplified away
- C06: verdict=complete score=1.0 depth=2 slides=[12] critical=False
  - missing: Symbolic conditions (κF, |RP|-1 ≥ KP) simplified
- C07: verdict=complete score=1.0 depth=2 slides=[13] critical=False
  - missing: Explicit watermark formula τc = ⌊αcθc⌋ simplified
- C08: verdict=partial score=0.5 depth=1 slides=[14, 11] critical=False
  - missing: JDBC middleware implementation, Compatibility with standard JDBC pools
- C10: verdict=complete score=1.0 depth=2 slides=[3, 4, 8, 9, 14] critical=False
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All parameter values and calibration procedure
- C12: verdict=partial score=0.5 depth=1 slides=[16, 20] critical=False
  - missing: Testbed (Grid'5000) and hardware/software versions, BENCHBASE workload generator details, Session lifetime parameters
- C13: verdict=partial score=0.5 depth=1 slides=[16] critical=False
  - missing: Utilization range 0.80–0.84 and CV balance data, Bootstrap resampling methodology for dedicated baselines
- C14: verdict=partial score=0.5 depth=1 slides=[17, 19] critical=False
  - missing: 26/39 significant median configurations, 8–18% median improvement range, Statistical test specification
- C15: verdict=complete score=1.0 depth=2 slides=[18, 19] critical=False
  - missing: Welch t-test at p=0.05 not named
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All Premium latency gaps vs dedicated partitions
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All Freemium-vs-dedicated latency numbers
- C18: verdict=complete score=1.0 depth=2 slides=[20] critical=False
  - missing: Explicit mention of other DBMSs/heterogeneous hardware exclusion
- C19: verdict=partial score=0.5 depth=1 slides=[20, 9] critical=False
  - missing: Parameter tuning not explored, Per-query priorities out of scope
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Generalizability discussion

## Evidence diagnostics

- C13: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[16]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17, 19]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 19]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] The paper proposes priority-aware load balancing so two service tiers (Premium and Freemium) can share a fixed set of da
- [supported] Once a session connects, its queries stay on that server.
- [supported] Server utilization measures how much compute capacity is busy.
- [supported] Sharing (shared round-robin) couples the two groups' performance, while splitting can strand spare capacity.
- [supported] With shifted demand, an overloaded group can coexist with underused reserved servers.
- [supported] The contribution is letting tiers borrow spare replicas: under pressure, a server's role is moved to the group that need
- [supported] The method uses three pools (Premium, Freemium, Mixed) with a fixed total replica count, and each replica has one curren
- [supported] The router counts active sessions per server and uses a threshold to decide where to connect the next session.
- [supported] Borrowing rules differ by tier: Premium borrowing reserves a minimum number of servers for Freemium; Freemium may take a
- [supported] Servers are returned after pressure eases: the borrowing group has room, the borrowed server has drained sessions from t
- [supported] A role change affects only new connections; existing sessions finish on their server, and the routing layer works withou
- [supported] Priority mechanisms at different layers—admission control, query scheduling, and proxy load balancing—control different 
- [supported] In an experiment with five PostgreSQL replicas, 1,000 terminals, 10% Premium, and read-only TPC-H SF10, priority-aware l
- [supported] Versus shared round-robin on TPC-H SF10, Premium median latency improved significantly in many configurations with a med
- [supported] Freemium median latency was about 11% higher in 28 of 39 significantly slower configurations, while the overall median w
- [supported] For 95th-percentile latency, Premium improved in 14/39 configurations by about 10% (up to 14%) with no significant regre
- [supported] The experiments were read-only, used one benchmark and two tiers, and each replica held the same data; write-heavy datab
- [supported] Fixed replicas can be reassigned at session admission, and the cost to the other tier should be evaluated alongside Prem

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
