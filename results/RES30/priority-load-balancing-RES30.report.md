# Evaluation Report — priority-load-balancing-RES30

- paper_id: priority-load-balancing
- profile_id: RES30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:43:49.898611Z
- model: glm-5.3-flash | reference_hash: a736d6921a80
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.792 |
| Essential claim recall | 0.600 |
| Unweighted required coverage | 0.789 |
| EG (evidence grounding, gated) | 0.462 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.973 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.993 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.583 |
| Redundancy ratio (5-gram overlap) | 0.006 |
| Information density | 0.507 |
| Words / slide | 60.792 |
| Prerequisite ordering | 0.744 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.708 |
| CA delta (deck - prior) | 0.708 |

- required claims: 19 | evidence claims: 5 | assertions: 38
- slides: 24 (max 25)
- target w/s: 120.0 | word_count: 1459.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=2 slides=[3, 4, 18] critical=False
  - missing: explicit over-provisioning vs. low-priority slowdown framing, contention with fixed capacity mechanism
- C02: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: PostgreSQL OS-level CPU scheduling claim, citation to PostgreSQL wiki
- C03: verdict=complete score=1.0 depth=2 slides=[4, 3] critical=False
- C04: verdict=partial score=0.5 depth=3 slides=[5, 8, 10, 18] critical=False
  - missing: open-source status of the implementation, explicit enumeration of four formal contributions
- C05: verdict=complete score=1.0 depth=4 slides=[10, 13, 14, 16] critical=False
- C06: verdict=complete score=1.0 depth=4 slides=[11, 12, 13] critical=False
- C07: verdict=complete score=1.0 depth=4 slides=[14, 13] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[8, 9, 7] critical=False
- C10: verdict=complete score=1.0 depth=3 slides=[7, 3] critical=False
- C11: verdict=complete score=1.0 depth=4 slides=[16, 13, 23] critical=False
- C12: verdict=complete score=1.0 depth=3 slides=[15] critical=False
  - missing: node CPU/RAM specifications, Ubuntu 22.04 and OpenJDK 21 versions
- C13: verdict=partial score=0.5 depth=2 slides=[20, 17] critical=False
  - missing: 5PLB utilization range 0.80–0.84, CV values (<0.12, 0.80, 0.36), Premium share 0.2–0.8 condition for high utilization
- C14: verdict=complete score=1.0 depth=3 slides=[18, 19, 17, 22] critical=False
  - missing: explicit 8–18% range of median gains
- C15: verdict=complete score=1.0 depth=3 slides=[18, 19] critical=False
- C16: verdict=partial score=0.5 depth=2 slides=[21] critical=False
  - missing: Premium-minority median gaps vs both dedicated splits, up-to-16% advantage over 3RR+2RR, tracking best dedicated partition when Premium dominates
- C17: verdict=partial score=0.5 depth=3 slides=[21] critical=False
  - missing: 14–17% Freemium reduction vs 3RR+2RR, 5PLB achieving the lowest Freemium median
- C18: verdict=complete score=1.0 depth=3 slides=[23, 15] critical=False
- C19: verdict=complete score=1.0 depth=3 slides=[23, 16, 7] critical=False
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: generalization to other replicated read-heavy services, alternative interpretations of the two priority classes

## Evidence diagnostics

- C13: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[20, 17]
- C14: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 19, 17]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 19]
- C16: P=0.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[21, 20]
- C17: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[21]

## Faithfulness diagnostics

- [supported] PLB is a priority-aware load balancing approach for replicated databases under constrained resources that uses asymmetri
- [supported] The work studies role transitions and class-specific borrowing, comparing utilization and per-class latency against two 
- [supported] The paper positions PLB as a session admission policy for replicated, read-only PostgreSQL with fixed replica capacity.
- [supported] Shared round-robin routing has no priority signal.
- [supported] Dedicated (fixed partition) round-robin isolates traffic while leaving idle replicas stranded.
- [supported] PLB introduces role changes triggered by class-specific session counts, intervening at connection placement.
- [supported] Static dedicated partitions impose a capacity mismatch: capacity cannot follow shifts in the class mix.
- [supported] PLB makes the replica assignment per session while preserving the fixed budget.
- [supported] PLB assigns each replica a dynamic tier role and active-session counts determine when to borrow capacity.
- [supported] Donor eligibility protects the lower-priority reserve and the Premium target.
- [supported] The hypothesis is that dynamic sharing improves utilization while preserving latency differentiation.
- [supported] PLB decides which copy of the database a new session connects to, complementing admission control and query scheduling w
- [supported] The session model assumes all fixed replicas are homogeneous read-only copies.
- [supported] A class label is available before session admission and sessions stay pinned to their initial replica.
- [supported] The router can observe active counts by replica and class, targeting connection-level routing without modifying query ex
- [supported] A JDBC driver assigns replica roles: on a new connection it reads the service class and session counters, evaluates role
- [supported] The load used for a replica depends on its current role: a replica assigned to class c counts sessions of class c, while
- [supported] Counters are incremented or decremented atomically at connection open or close, preventing borrowed replicas with residu
- [supported] The assignment function Γ(class(s), Σ(t)) returns a replica for an arriving session, checking the least-loaded eligible 
- [supported] Admission time is O(K) and router state is O(K).
- [supported] Premium borrowing: Mixed donor selection prefers replicas without Premium sessions then minimizes Freemium load; a direc
- [supported] Freemium borrowing has a stronger guard: Mixed donors minimize Premium load first, with no Mixed donor the Premium repli
- [supported] With five replicas, the borrow gate θP = θF is 10 active sessions on each active class-pool replica.
- [supported] Return watermarks use τc = floor(αc θc): τP = 6 and τF = 8, plus borrower-session drain.
- [supported] Asymmetry between classes comes from role constraints and return thresholds.
- [supported] A replica returns when borrower pressure is eased (at least one replica in the borrowing class is below its return water
- [supported] Experiments use PostgreSQL 14 on homogeneous Grid'5000 nodes with a separate injector.
- [supported] The workload is TPC-H scale factor 10, read-only queries, using a modified BenchBase with Poisson arrivals, 10–30 s sess
- [supported] The evaluation covers 161 load and mix settings, 3 minutes per run, 10 repeats.
- [supported] The five-replica policy uses starting pools of 2 Premium, 2 Freemium, 1 Mixed; saturation θP = θF = 10; return fractions
- [supported] Dedicated comparisons combine class-specific runs for overall means; at 1,000 terminals bootstrap CPU pools average 400 
- [supported] At p < 0.05, Premium medians improve in 26/39 significant configurations (median gain 11.5%, max 28.4%) and Freemium med
- [supported] At the 95th percentile, Premium improves in 14/39 configurations by about 10% (up to 14%) with no significant regression
- [supported] Under a workload with 10% Premium at 1,000 terminals, 5PLB achieves about 69% mean cluster CPU utilization versus about 
- [supported] When Freemium dominates demand, 5PLB makes Freemium about 25–30% faster than 4RR+1RR; when Premium becomes dominant, the
- [supported] Each comparison uses repeated runs within one workload setting, with Welch's tests, Hedges' g for standardized differenc
- [supported] The evaluation is limited to read-only analytics on PostgreSQL 14, homogeneous hardware, fixed benchmark scale, two clas
- [supported] Dynamic loans reduce the utilization penalty of a fixed split, and shared-pool comparisons expose both tiers' latency ef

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
