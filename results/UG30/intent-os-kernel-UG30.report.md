# Evaluation Report — intent-os-kernel-UG30

- paper_id: intent-os-kernel
- profile_id: UG30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:45:29.900798Z
- model: glm-5.3-flash | reference_hash: 0ea5143e2b02
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.544 |
| Essential claim recall | 0.385 |
| Unweighted required coverage | 0.523 |
| EG (evidence grounding, gated) | 0.261 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.983 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.996 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.476 |
| Redundancy ratio (5-gram overlap) | 0.011 |
| Information density | 0.472 |
| Words / slide | 56.619 |
| Prerequisite ordering | 0.647 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.333 |
| CA delta (deck - prior) | 0.333 |

- required claims: 22 | evidence claims: 9 | assertions: 27
- slides: 21 (max 25)
- target w/s: 120.0 | word_count: 1189.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[3, 6] critical=False
  - missing: syscall count increase 26.7% with Linux 3.0–6.18 baseline, 400-day merge statistic, 40% share of new syscalls
- C02: verdict=partial score=0.5 depth=1 slides=[5, 14] critical=False
  - missing: 78.89% copy_mm share of fork latency, 70.281% vfork waiting share, copy_mm executed only for execve to discard it
- C03: verdict=partial score=0.5 depth=1 slides=[6] critical=False
  - missing: named prior systems, require expert knowledge, development-time-only focus, missing runtime discovery/optimization of hot compositions
- C04: verdict=complete score=1.0 depth=2 slides=[2, 5, 7, 8] critical=False
- C05: verdict=complete score=1.0 depth=2 slides=[8, 10, 11] critical=False
- C06: verdict=complete score=1.0 depth=2 slides=[12] critical=False
- C07: verdict=partial score=0.5 depth=1 slides=[13] critical=False
  - missing: six security check types (UPtr, Exist, Len/OVF, Perm, RLimit, Flags), lock reentrancy / no global locks across boundaries, rollback for all-or-nothing semantics, independence from LLM correctness
- C08: verdict=complete score=1.0 depth=2 slides=[13] critical=False
- C09: verdict=partial score=0.5 depth=1 slides=[7, 8, 13] critical=False
  - missing: kernel runtime metrics informing the LLM Planner, probabilistic errors on unseen intents stated explicitly
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: 98.38% vs 66.74% accuracy, four models, 31 intents across three domains, oracle baseline description
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: 69.83% latency reduction, micro-benchmark, 64KB–32MB file sizes
- C12: verdict=complete score=1.0 depth=2 slides=[17] critical=False
- C13: verdict=partial score=0.5 depth=2 slides=[15, 18] critical=False
  - missing: 20.69% micro-benchmark deletion overhead reduction, 50-file micro-benchmark setup, comparison to unlinkat
- C14: verdict=partial score=0.5 depth=1 slides=[16] critical=False
  - missing: 10.89% latency overhead, 94.49% page cache reduction, 16 MB window size, Direct I/O path
- C15: verdict=complete score=1.0 depth=2 slides=[19] critical=False
- C16: verdict=partial score=0.5 depth=1 slides=[2, 11, 20] critical=False
  - missing: 12378x fork+exec speedup, 6020x batch unlink speedup, 3.30x slidingmmap speedup, 56340/26477/28816 ms baselines, page-fault configuration explanation
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: 6.714% framework latency share, latency decomposition
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: four kernel versions test, QEMU-KVM environment, consistency of improvements across versions
- C19: verdict=partial score=0.5 depth=1 slides=[14, 20, 21] critical=False
  - missing: list of mechanisms not replaced, reduced developer burden framing
- C20: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: isyscall_rt, isyscall_dev, isyscall_dry_run, three tool domain sets, generality claim across OSes
- C21: verdict=complete score=1.0 depth=1 slides=[8, 9] critical=False
- C22: verdict=missing score=0.0 depth=0 slides=[] critical=True
  - missing: first/primacy claim, declarative kernel-semantics extension positioning, comparison to prior declarative systems

## Evidence diagnostics

- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[16]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[19]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[11, 20]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C18: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Applications often repeat predictable sequences of operating-system calls.
- [supported] Repeated requests can reuse a plan and avoid planning time.
- [supported] One task can require a sequence of requests (system calls).
- [supported] A fixed interface can repeat work across requests in a task.
- [supported] IntentOS is the Linux prototype that accepts intents.
- [supported] A large system call groups together smaller operations, and another call might need some of the same operations.
- [supported] Exposing smaller operations lets the kernel combine selected pieces of calls.
- [supported] Applications choose and coordinate system calls themselves, and new kernel interfaces take time to develop and maintain.
- [supported] A micro-syscall is a smaller kernel operation that the planner can combine.
- [supported] An application submits an intent and the needed arguments; a language model proposes a sequence using available operatio
- [supported] The system retrieves a saved plan or asks the planner to make one, then the kernel applies its checks and runs the opera
- [supported] Planning and execution happen in different components: the planner works outside the kernel, with a separate helper comm
- [supported] A plan stores steps separately from a list of current arguments, so a later request can reuse the plan with different va
- [supported] For first requests the kernel asks for a plan and checks it before execution; requests with a saved plan ID retrieve the
- [supported] A plan cache saves the time of asking the model again.
- [supported] The planner can refine a working plan by replacing frequently occurring or performance-critical system-call steps with s
- [supported] The kernel checks permissions, validates inputs, requires handle-based access to protected resources, and enforces bound
- [supported] A plan can pass kernel checks and still misunderstand the application's intent.
- [supported] For starting a background job, the IntentOS plan combines selected process-creation operations and reduces copying and w
- [supported] Batch deletion of files sharing a parent directory holds the directory lock once and groups updates instead of repeated 
- [supported] A sliding memory mapping window keeps only the current region of a large scanned file mapped, limiting the scan's memory
- [supported] Shell job submission with a cached combined process plan shows up to 17.55% lower end-to-end latency on BusyBox ash vers
- [supported] Grouped deletion rm shows up to 6.97% lower end-to-end execution time clearing build artifacts for Redis and GNU Coreuti
- [supported] grep with sliding memory mapping shows up to 75.52% lower performance impact on Nginx (serving 4 MB files under 5 GB mem
- [supported] The 75.52% figure measures avoided impact on Nginx, not a throughput increase.
- [supported] A new intent can take a long time to plan, and a model can misunderstand an intent, so repeated requests are the best fi
- [supported] Small kernel operations provide building blocks, the kernel keeps control of execution and permissions, and the prototyp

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
