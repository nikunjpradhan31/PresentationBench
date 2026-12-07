# Evaluation Report — priority-load-balancing-GRAD30

- paper_id: priority-load-balancing
- profile_id: GRAD30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:42:02.971248Z
- model: glm-5.3-flash | reference_hash: a736d6921a80
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.750 |
| Essential claim recall | 0.700 |
| Unweighted required coverage | 0.737 |
| EG (evidence grounding, gated) | 0.692 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.982 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.995 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.500 |
| Redundancy ratio (5-gram overlap) | 0.010 |
| Information density | 0.501 |
| Words / slide | 60.167 |
| Prerequisite ordering | 0.829 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.542 |
| CA delta (deck - prior) | 0.542 |

- required claims: 19 | evidence claims: 5 | assertions: 34
- slides: 24 (max 25)
- target w/s: 120.0 | word_count: 1444.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[3, 4] critical=False
- C02: verdict=missing score=0.0 depth=0 slides=[4] critical=False
  - missing: prior-work taxonomy (admission control vs engine scheduling), PostgreSQL wiki-supported claim, load-balancer-as-routing-locus argument
- C03: verdict=complete score=1.0 depth=2 slides=[4, 14] critical=False
- C04: verdict=partial score=0.5 depth=2 slides=[3, 4, 5, 7, 15] critical=False
  - missing: formalization of the isolation-efficiency trade-off as a contribution, explicit enumeration of four contributions, open-source statement
- C05: verdict=complete score=1.0 depth=3 slides=[6, 9, 10, 11, 13, 16] critical=False
  - missing: K = |RP|+|RF|+|RM| identity not stated explicitly
- C06: verdict=complete score=1.0 depth=3 slides=[9, 10, 11, 16] critical=False
- C07: verdict=complete score=1.0 depth=3 slides=[12, 13] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[7, 8, 6] critical=False
  - missing: explicit note about JDBC connection-pool compatibility not present but not required in visible facts
- C10: verdict=complete score=1.0 depth=2 slides=[3, 6] critical=False
- C11: verdict=complete score=1.0 depth=3 slides=[16] critical=False
- C12: verdict=partial score=0.5 depth=2 slides=[15] critical=False
  - missing: gros cluster Nancy, 18-core Xeon Gold 5220, 96 GiB RAM, Ubuntu 22.04, OpenJDK 21
- C13: verdict=partial score=0.5 depth=2 slides=[20, 17] critical=False
  - missing: 0.80-0.84 utilization range for 0.2-0.8 Premium shares, CV<0.12 balance for 5PLB, CV≈0.80 for 4RR+1RR and CV≈0.36 for 5PLB
- C14: verdict=complete score=1.0 depth=3 slides=[17, 18, 19] critical=False
- C15: verdict=complete score=1.0 depth=3 slides=[18, 19, 22] critical=False
- C16: verdict=partial score=0.5 depth=2 slides=[17, 21] critical=False
  - missing: Premium median gap vs 3RR+2RR and 4RR+1RR in Premium-minority mixes, 16% Premium advantage once Premium is substantial
- C17: verdict=missing score=0.0 depth=0 slides=[21] critical=False
  - missing: Freemium median reductions of 14-17% vs 3RR+2RR and 25-30% vs 4RR+1RR, 20-25% Freemium gap vs best static partition under Premium dominance
- C18: verdict=complete score=1.0 depth=2 slides=[23, 15] critical=False
  - missing: explicit enumeration of other DBMSs/replication/heterogeneous hardware as untested
- C19: verdict=complete score=1.0 depth=2 slides=[23] critical=False
- C20: verdict=missing score=0.0 depth=0 slides=[24] critical=False
  - missing: generalization possibility to other services, class semantics reinterpretation

## Evidence diagnostics

- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[20, 17, 15]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 19, 15]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[22, 19]
- C16: P=0.0 R=1.0 A=1.0 I=0.0 -> e=0.00 slides=[21]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] PLB provides connection-level priority-aware load balancing for replicated databases with dynamic borrowing under fixed 
- [supported] A session is a stream of queries on one persistent connection, and each incoming session has a Premium or Freemium class
- [supported] Each read-only replica stores the same data and the budget K does not scale with demand.
- [supported] The routing goal is lower Premium latency, controlled Freemium slowdown, and high utilization.
- [supported] Shared round-robin uses one pool that obscures service priority, and dedicated round-robin partitions cannot follow shif
- [supported] PLB makes the assignment per session while preserving the fixed budget.
- [supported] PLB assigns each replica a dynamic tier role, with active-session counts determining when to borrow capacity, and donor 
- [supported] The hypothesis is that dynamic sharing improves utilization while preserving latency differentiation.
- [supported] The model assumes all fixed replicas are homogeneous read-only copies, class labels are available before admission, sess
- [supported] The study targets connection-level routing without modifying query execution.
- [supported] A JDBC driver assigns replica roles: on new connection it reads class and counters, evaluates roles, pins the session an
- [supported] Loads counted for role decisions are class-c sessions on replicas assigned to c, and both classes on borrowed replicas i
- [supported] Borrowing proceeds in stages: try the class pool, check donors in Mixed then the other dedicated pool subject to safegua
- [supported] A saturation threshold triggers borrowing and does not reject an incoming connection.
- [supported] Premium's Mixed donor selection prefers replicas without Premium sessions then minimizes Freemium load; a direct donor m
- [supported] Freemium's Mixed donor selection minimizes Premium load first then Freemium load; with no Mixed donor the Premium replic
- [supported] Four controls govern role changes: saturation threshold θ (start seeking a donor when pool full), return watermark τ (bo
- [supported] The difference between borrow and return thresholds provides hysteresis.
- [supported] A replica returns when borrower pressure eased (at least one replica below its return watermark) and borrower sessions d
- [supported] Role changes leave existing connections in place and can be applied at admission.
- [supported] Sharing couples the two groups' performance, while splitting can strand spare capacity.
- [supported] Experiments used PostgreSQL 14 on homogeneous Grid'5000 nodes with a separate injector, TPC-H scale factor 10 read-only 
- [supported] One terminal denotes a session, so total terminals differ from active query concurrency.
- [supported] The five-replica policy uses a single calibration: starting pools 2 Premium / 2 Freemium / 1 Mixed; θP = θF = 10 active 
- [supported] Statistical treatments differ by baseline: dedicated across loads combines class-specific runs for overall means (Fig. 2
- [supported] In matched-budget comparison (5PLB vs 5RR, 39 configurations), significant median Premium effects improved in 26/39 at p
- [supported] Significant median Freemium effects degraded in 28/39 configurations, with reported overhead about 11%.
- [supported] For 95th-percentile latency (5PLB vs 5RR), Premium improved in 14/39 configurations by about 10% (up to 14%) with no sig
- [supported] Tail gains favor Premium and Freemium slowdowns concentrate in Premium-heavy mixes.
- [supported] At 1,000 terminals with 10% Premium on five replicas, mean cluster CPU utilization was about 69% for 5PLB versus about 3
- [supported] Against 3RR+2RR and 4RR+1RR at 100–1,800 terminals, at light load (about 200 terminals or fewer) the three strategies ha
- [supported] Freemium median was about 11% higher where significantly slower (28 of 39 configurations versus 5RR), while the overall 
- [supported] The evaluation covers read-only analytics on PostgreSQL 14 with homogeneous hardware and a fixed benchmark scale; parame
- [supported] Reassigning access at session admission helps when the static split disagrees with the observed mix; the cost to the oth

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
