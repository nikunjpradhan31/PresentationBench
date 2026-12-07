# Evaluation Report — priority-load-balancing-RES10

- paper_id: priority-load-balancing
- profile_id: RES10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:42:53.373069Z
- model: glm-5.3-flash | reference_hash: a736d6921a80
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.625 |
| Essential claim recall | 0.600 |
| Unweighted required coverage | 0.579 |
| EG (evidence grounding, gated) | 0.577 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 3.000 |
| Redundancy ratio (5-gram overlap) | 0.006 |
| Information density | 0.395 |
| Words / slide | 59.200 |
| Prerequisite ordering | 0.727 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.417 |
| CA delta (deck - prior) | 0.417 |

- required claims: 19 | evidence claims: 5 | assertions: 30
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 592.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[1, 2] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: PostgreSQL lacks native query-priority/isolation mechanisms (cited to PostgreSQL wiki)
- C03: verdict=complete score=1.0 depth=1 slides=[2] critical=False
- C04: verdict=partial score=0.5 depth=2 slides=[3, 4, 6] critical=False
  - missing: Open-source JDBC middleware implementation as an explicit contribution
- C05: verdict=complete score=1.0 depth=3 slides=[3, 4, 5] critical=False
- C06: verdict=complete score=1.0 depth=3 slides=[4, 5] critical=False
- C07: verdict=partial score=0.5 depth=3 slides=[5] critical=False
  - missing: Returned replicas normally go to Mixed pool unless a class pool is below its configured target
- C08: verdict=partial score=0.5 depth=2 slides=[3, 9] critical=False
  - missing: JDBC middleware framing, Compatibility with JDBC connection pools
- C10: verdict=partial score=0.5 depth=2 slides=[2, 6, 9] critical=False
  - missing: No DBMS-internal modification assumption, Identical data/configured replicas assumption, Class-tagged sessions as an explicit model assumption
- C11: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: 2/2/1 split, KP=KF=2 and κF=1, Calibration-kept-fixed statement
- C12: verdict=partial score=0.5 depth=2 slides=[6, 8] critical=False
  - missing: Grid'5000/hardware/OS stack, Modified BENCHBASE generator, Poisson arrivals and uniform [10,30] s session lifetimes
- C13: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: 0.80–0.84 utilization and CV<0.12 for balanced mixes, CV ≈0.80 vs 0.36 figures, Bootstrap-approximation qualification
- C14: verdict=complete score=1.0 depth=3 slides=[6, 7] critical=False
- C15: verdict=complete score=1.0 depth=3 slides=[6, 7] critical=False
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All latency comparisons vs dedicated partitions, Premium-minority gaps, Premium-heavy tracking/advantage
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: All Freemium-vs-dedicated latency results
- C18: verdict=partial score=0.5 depth=2 slides=[6, 8, 10] critical=False
  - missing: Heterogeneous hardware / other DBMSs / replication schemes not covered, Explicit non-transfer disclaimer
- C19: verdict=partial score=0.5 depth=2 slides=[10] critical=False
  - missing: No full parameter-space exploration / no automatic tuning, Session-tagging assumption
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Generalization discussion beyond PLB's evaluated setting

## Evidence diagnostics

- C13: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[8]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6, 7]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6, 7]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] PLB is priority-aware load balancing for replicated databases under constrained resources, using asymmetric replica borr
- [supported] Static partitions impose a capacity mismatch (design limit under contention)
- [supported] Shared round-robin routing obscures service priority because one pool is used
- [supported] Dedicated round-robin partitions cannot follow shifts in the class mix because capacity is fixed
- [supported] PLB makes the replica assignment per session while preserving the fixed budget
- [supported] PLB assigns each replica a dynamic tier role at connection time
- [supported] Active-session counts determine when to borrow capacity between replicas
- [supported] Donor eligibility protects the lower-priority reserve and the Premium target
- [supported] The hypothesis is that dynamic sharing improves utilization while preserving latency differentiation
- [supported] PLB's assignment function Γ(class(s), Σ(t)) returns a replica for arriving session s, where Σ(t) contains per-replica cl
- [supported] PLB checks the least-loaded eligible member of the class pool
- [supported] PLB borrows from Mixed before trying guarded opposite-tier donors, and if all borrowing fails assigns the least-loaded r
- [supported] PLB has O(K) admission time and O(K) router state
- [supported] Control with five replicas: borrow gate θP = θF with 10 active sessions on each active class-pool replica
- [supported] Return threshold τc = floor(αc θc), giving τP = 6 and τF = 8, plus borrower-session drain
- [supported] Direct donor constraints: Premium preserves the Freemium floor; Freemium preserves the Premium target and needs a Premiu
- [supported] The asymmetry comes from role constraints and thresholds for return
- [supported] Evaluation used five PostgreSQL 14 replicas, read-only TPC-H SF10, 13 loads × 3 mixes, comparing 5PLB versus 5RR
- [supported] For median query latency at p < 0.05, Premium improves in 26/39 query groups with median gain 11.5% among significant ca
- [supported] For median query latency at p < 0.05, Freemium degrades in 28/39 query groups with reported overhead of about 11%
- [supported] 95th-percentile query latency, 5PLB versus 5RR across 39 read-only TPC-H SF10 configurations: Premium improves in 14/39 
- [supported] 95th-percentile query latency: Freemium slows in 14/39 configurations by about 7%, up to 15%
- [supported] Tail gains favor Premium and Freemium slowdowns concentrate in Premium-heavy mixes
- [supported] With five PostgreSQL replicas, 1,000 terminals, 10% Premium, read-only TPC-H SF10, 5PLB achieves about 69% mean cluster 
- [supported] Under this skewed workload, borrowing gave the busiest group access to more capacity
- [supported] Priority can be applied at several layers: admission control, query scheduling, and replica selection, acting on differe
- [supported] PLB controls which copy of the database a new session connects to
- [supported] Dynamic loans reduce the utilization penalty of a fixed split
- [supported] Shared-pool comparisons expose both tiers' latency effects
- [supported] The policy's next tests are transactional workloads and finer priority granularity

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
