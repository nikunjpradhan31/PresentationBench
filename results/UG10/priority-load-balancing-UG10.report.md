# Evaluation Report — priority-load-balancing-UG10

- paper_id: priority-load-balancing
- profile_id: UG10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:39:21.119905Z
- model: glm-5.3-flash | reference_hash: a736d6921a80
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.354 |
| Essential claim recall | 0.100 |
| Unweighted required coverage | 0.342 |
| EG (evidence grounding, gated) | 0.462 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.966 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.750 |
| Audience adaptation | 0.929 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.700 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.359 |
| Words / slide | 53.800 |
| Prerequisite ordering | 0.722 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.250 |
| CA delta (deck - prior) | 0.250 |

- required claims: 19 | evidence claims: 5 | assertions: 11
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 538.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[2, 5] critical=False
  - missing: DB optimizer/query processing does not encode the user's priority class; the framing as a property of database systems is absent
- C02: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Prior work on priority enforcement; PostgreSQL citation; 'unexploited routing locus' argument
- C03: verdict=complete score=1.0 depth=1 slides=[5] critical=False
- C04: verdict=partial score=0.5 depth=1 slides=[6, 8, 9] critical=False
  - missing: Formalization of isolation-efficiency trade-off, Open-source implementation contribution
- C05: verdict=partial score=0.5 depth=1 slides=[6, 7] critical=False
  - missing: Borrowing from opposite dedicated pools under stricter conditions, K = |RP|+|RF|+|RM| formulation
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Asymmetric borrowing rules and reserves
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Return policy details entirely absent
- C08: verdict=partial score=0.5 depth=1 slides=[3, 6] critical=False
  - missing: JDBC middleware identity, Per-replica counters updated atomically, Role/session-count bookkeeping
- C10: verdict=complete score=1.0 depth=1 slides=[2, 3, 7] critical=False
  - missing: Explicit 'no DBMS internals modified' statement is implied rather than stated, but negligible at depth 1
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All parameter values absent
- C12: verdict=partial score=0.5 depth=1 slides=[8, 9] critical=False
  - missing: BENCHBASE generator, Hardware/OS/PostgreSQL 14/OpenJDK 21 versions, Arrival process and session lifetime distribution
- C13: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 0.80–0.84 utilization range across mixes, CV values, u≈0.69 as 'most skewed' floor, Bootstrap construction of dedicated baselines
- C14: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: 26/39 significant-config counts, p95 results, improvement range 8–18%, Welch t-test methodology
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Freemium median/p95 regression results (28/39, ~11%, 14/39, ~7%)
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Premium latency comparisons with dedicated partitions
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All Freemium median latency comparisons absent
- C18: verdict=partial score=0.5 depth=1 slides=[8, 10] critical=False
  - missing: Homogeneous hardware / single scale factor / other DBMS limitations, Explicit non-transferability caveat
- C19: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: Parameter tuning/space exploration limitation, Session-level routing granularity limitation
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Generalization discussion entirely absent

## Evidence diagnostics

- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] The paper studies how to give Premium faster responses using machines already available when Premium and Freemium reques
- [supported] A replica is a separate server with a copy of the same read-only data; a session is a connection used for a sequence of 
- [supported] Once a session connects, its queries stay on that server.
- [supported] The paper checks latency (median, 95th percentile) and server utilization for both service groups across the cluster.
- [supported] Shared round-robin assigns new sessions by taking turns sending both groups to every server, which couples the two group
- [supported] The contribution is to let groups borrow spare replicas: keep some servers available for either tier and, under pressure
- [supported] A role change affects future connections while sessions already running stay put.
- [supported] The method uses three pools (Premium, Freemium, Mixed) sharing one fixed budget, with each replica having one current ro
- [supported] With five PostgreSQL replicas running read-only TPC-H analytics at scale factor 10 versus shared round-robin, Premium me
- [supported] With five PostgreSQL replicas, 1,000 terminals, 10% Premium, read-only TPC-H at scale factor 10, priority-aware load bal
- [supported] The experiment used read-only analytics with one benchmark and two service tiers, so write-heavy databases can behave di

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
