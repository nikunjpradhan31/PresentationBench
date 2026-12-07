# Evaluation Report — intent-os-kernel-UG10

- paper_id: intent-os-kernel
- profile_id: UG10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:44:40.093467Z
- model: glm-5.3-flash | reference_hash: 0ea5143e2b02
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.342 |
| Essential claim recall | 0.231 |
| Unweighted required coverage | 0.318 |
| EG (evidence grounding, gated) | 0.130 |
| SF (scientific faithfulness) | 0.944 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.950 |
| Redundancy ratio (5-gram overlap) | 0.006 |
| Information density | 0.375 |
| Words / slide | 56.300 |
| Prerequisite ordering | 0.800 |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.500 |
| CA delta (deck - prior) | 0.500 |

- required claims: 22 | evidence claims: 9 | assertions: 9
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 563.0

## Claim diagnostics

- C01: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: Linux 3.0→6.18 LOC vs syscall counts, 26.7% increase, 40% of new syscalls exceed 400 days since v2.6
- C02: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: copy_mm 78.89% of fork latency, vfork waiting 70.281%
- C03: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: enumeration of prior approaches, expert-knowledge and development-time-only focus, missing runtime discovery/optimization
- C04: verdict=complete score=1.0 depth=1 slides=[3, 5, 6] critical=False
  - missing: 'designed to enhance, not replace' qualification (above required depth)
- C05: verdict=complete score=1.0 depth=2 slides=[7] critical=False
  - missing: LLM Planner wording, kernel-space cache, verifier (above depth_max)
- C06: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: multi-level decomposition, syscall-grained tools first, then low-level substitution, tool search/deferred loading
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: UPtr/Exist/Len/Perm/RLimit/Flags checks, object handles, lock reentrancy, rollback
- C08: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: static verifier, bounded loops/termination, loop-control groups
- C09: verdict=partial score=0.5 depth=1 slides=[5, 10] critical=False
  - missing: tool-description-driven capability assumption, kernel runtime metrics helping planner
- C10: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 98.38% accuracy, 66.74% oracle baseline, four models, 31 intents, three domains
- C11: verdict=partial score=0.5 depth=1 slides=[8] critical=False
  - missing: 69.83% reduction, 64KB–32MB file sizes, micro-benchmark framing
- C12: verdict=complete score=1.0 depth=2 slides=[9] critical=False
  - missing: none material
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 20.69% micro-benchmark reduction, 6.97% end-to-end reduction, Redis/Coreutils conditions
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 10.89% latency overhead, 94.49% page-cache reduction, 16MB window, Direct I/O
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 5GB memory scenario, 4MB Nginx files, 75.52% impact reduction
- C16: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: 12378x/6020x/3.30x speedups, no-plan latencies, sliding mmap explanation
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 6.714% framework latency, latency decomposition
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: versions 3.18/4.19/5.15/6.18, consistent improvements, QEMU-KVM conditions
- C19: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: LLM as flexibility mechanism not interface replacement, not replacing posix_spawn/vfork/io_uring/eBPF
- C20: verdict=partial score=0.5 depth=0 slides=[3] critical=False
  - missing: three tool sets, isyscall_rt/dev/dry_run interfaces, generality-across-OSes qualification
- C21: verdict=partial score=0.5 depth=0 slides=[6] critical=False
  - missing: LLMSidecar component, per-process sessions, privileged channel, kernel-side-only execution
- C22: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: first-architecture novelty claim, declarative semantics extension as principle, Barrelfish/Singularity/DBOS comparison

## Evidence diagnostics

- C10: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C16: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C18: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] One task can require a sequence of system requests, and a fixed interface can repeat work across those requests.
- [supported] IntentOS is the Linux prototype that accepts intents.
- [supported] A micro-syscall is a smaller kernel operation that the planner can combine.
- [supported] An application submits an intent and arguments; a language model proposes a sequence of operations; the kernel executes 
- [supported] Planning and execution happen in different components: the system retrieves a saved plan or asks the planner to make one
- [supported] The kernel caches plans: first requests are planned and checked before execution, while requests with a saved plan ID re
- [supported] For starting a background job, IntentOS combines selected operations and reduces copying and waiting compared to the usu
- [partial] On BusyBox ash, using the cached combined process plan reduces end-to-end job submission latency by up to 17.55% versus 
  - category: method_misrepresentation
- [supported] New intents can take a long time to plan and a model can misunderstand an intent, while saved plans make repeat calls mu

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
