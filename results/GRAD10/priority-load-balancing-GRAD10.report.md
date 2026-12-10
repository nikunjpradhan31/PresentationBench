# Evaluation Report — priority-load-balancing-GRAD10

- paper_id: priority-load-balancing
- profile_id: GRAD10
- git_sha: 9925d2a | timestamp: 2026-12-10T01:28:08.029171Z
- model: glm-5.3-flash | reference_hash: a736d6921a80
- reference_status: verified | reviewer: verification_agent/40178f7

- Rerun used 15 cached model responses.

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.552 |
| Essential claim recall | 0.300 |
| Unweighted required coverage | 0.526 |
| EG (evidence grounding, gated) | 0.000 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.963 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.991 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.650 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.383 |
| Words / slide | 57.400 |
| Prerequisite ordering | 0.633 |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.208 |
| CA delta (deck - prior) | 0.208 |

- required claims: 19 | evidence claims: 5 | assertions: 21
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 574.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2, 3] critical=False
  - missing: Explicit 'over-provision vs large slowdowns' framing, Note that DB layers do not encode priority class
- C02: verdict=partial score=0.5 depth=1 slides=[3, 5] critical=False
  - missing: Prior priority mechanisms at admission/engine level, PostgreSQL OS-scheduling claim, Load balancer as unexploited locus
- C03: verdict=complete score=1.0 depth=1 slides=[3] critical=False
  - missing: Explicit utilization framing for shared cluster
- C04: verdict=partial score=0.5 depth=1 slides=[4, 5, 7] critical=False
  - missing: Formalization contribution, Open-source JDBC implementation claim, Explicit contribution list
- C05: verdict=complete score=1.0 depth=2 slides=[4, 5, 6, 10] critical=False
  - missing: K = |RP|+|RF|+|RM| notation, Explicit guarantee that existing sessions are never migrated/killed
- C06: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: Premium-only Freemium-empty donor condition, κF and KP formulas, Explicit asymmetry between classes
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Return watermark τc, Two-condition return rule, Returned replicas normally go to Mixed
- C08: verdict=complete score=1.0 depth=1 slides=[5, 6] critical=False
  - missing: Atomicity of counter updates, JDBC connection-pool compatibility note
- C10: verdict=complete score=1.0 depth=1 slides=[2, 5] critical=False
  - missing: Explicit 'no modification of optimizer/executor' statement
- C11: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: θP=θF=10, αP=0.6, αF=0.8, KP=KF=2, κF=1, Calibration methodology
- C12: verdict=partial score=0.5 depth=1 slides=[7, 9] critical=False
  - missing: Grid'5000/hardware/OS/JDK details, BENCHBASE Poisson arrivals, Uniformly random query selection
- C13: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: Utilization 0.80–0.84 across Premium shares 0.2–0.8, CV values, Bootstrap-approximation caveat for dedicated partitions
- C14: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: p95: 14/39 significant, ~10% (up to 14%) improvement with no regressions
- C15: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: Freemium p95: 14/39, ~7% (up to 15%), Concentration in Premium-dominated mixes, Overall-latency closeness note
- C16: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Premium median +8–17% vs 3RR+2RR, +12–25% vs 4RR+1RR, Up to 16% better when Premium substantial, Hybrid-construction caveat
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 14–17% Freemium gain vs 3RR+2RR, 25–30% vs 4RR+1RR, 20–25% Freemium slowdown vs best static partition
- C18: verdict=partial score=0.5 depth=1 slides=[7, 9] critical=False
  - missing: Explicit non-transferability/out-of-scope statement (OLTP, other DBMSs, heterogeneous hardware)
- C19: verdict=partial score=0.5 depth=1 slides=[2, 10] critical=False
  - missing: Parameter calibration without exhaustive tuning, Explicit exclusion of per-query priorities and richer hierarchies
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Generalization beyond Premium/Freemium, Application to other replicated read-heavy services

## Evidence diagnostics

- C13: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[8]
- C14: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[7]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[7]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] A session is a stream of queries on one persistent connection, with each incoming session assigned a Premium or Freemium
- [supported] The budget K does not scale with demand.
- [supported] The routing goal is lower Premium latency, controlled Freemium slowdown, and high utilization.
- [supported] Static shared round-robin pools obscure service priority.
- [supported] Dedicated round-robin partitions impose a capacity mismatch because capacity cannot follow shifts in the class mix.
- [supported] PLB makes the session assignment per session while preserving the fixed budget.
- [supported] PLB assigns each replica a dynamic tier role, with active-session counts determining when to borrow capacity.
- [supported] Donor eligibility protects the lower-priority reserve and the Premium target.
- [supported] The hypothesis is that dynamic sharing improves utilization while preserving latency differentiation.
- [supported] A JDBC driver assigns replica roles: reading the service class and session counters, evaluating roles, and pinning the s
- [supported] PLB borrows in stages: first the class pool (least-loaded replica with headroom), then a donor (Mixed, then the other de
- [supported] A saturation threshold triggers borrowing and never rejects an incoming connection.
- [supported] Experiments use five replicas, PostgreSQL 14, read-only TPC-H SF10, 13 loads × 3 mixes, comparing 5PLB versus 5RR.
- [supported] Premium latency: 26/39 query groups improve significantly (p < 0.05), with a median gain of 11.5% among significant case
- [supported] Freemium latency: 28/39 query groups degrade significantly, with reported overhead of about 11%.
- [supported] With five PostgreSQL replicas, 1,000 terminals, 10% Premium, read-only TPC-H SF10, 5PLB achieves about 69% mean cluster 
- [supported] Under this skewed workload, borrowing gave the busiest group access to more capacity.
- [supported] The reproduction uses five identical PostgreSQL replicas with TPC-H scale factor 10, a modified BenchBase client, and a 
- [supported] The reproduction varies terminal count and Premium share, with ten three-minute repeats, comparing 5PLB to 5RR using per
- [supported] Session lifetimes are kept between 10 and 30 seconds with queries sequential within sessions.
- [supported] Fixed replicas can be reassigned at session admission, and borrowing combines service tiers with flexible capacity.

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
