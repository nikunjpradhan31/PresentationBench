# Evaluation Report — intent-os-kernel-RES10

- paper_id: intent-os-kernel
- profile_id: RES10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:47:57.635488Z
- model: glm-5.3-flash | reference_hash: 0ea5143e2b02
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.570 |
| Essential claim recall | 0.538 |
| Unweighted required coverage | 0.545 |
| EG (evidence grounding, gated) | 0.522 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.864 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.966 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 3.250 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.397 |
| Words / slide | 59.500 |
| Prerequisite ordering | 0.550 |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.500 |
| CA delta (deck - prior) | 0.500 |

- required claims: 22 | evidence claims: 9 | assertions: 36
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 595.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 3.0–6.18 code growth, 26.7% syscall count increase, 40% of new syscalls >400 days
- C02: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: copy_mm share 78.89%, vfork waiting share 70.281%
- C03: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: LibOS/unikernels/Skyloft/DemiKernel, expert knowledge requirement, development-time vs runtime characterization
- C04: verdict=complete score=1.0 depth=2 slides=[2, 3, 9, 10] critical=False
- C05: verdict=complete score=1.0 depth=3 slides=[3, 4, 7] critical=False
- C06: verdict=partial score=0.5 depth=1 slides=[3, 10] critical=False
  - missing: initial syscall-grained plans then progressive low-level substitution, deferred loading / tool search detail
- C07: verdict=complete score=1.0 depth=2 slides=[5] critical=False
  - missing: explicit six check-type names (detail only)
- C08: verdict=partial score=0.5 depth=1 slides=[5] critical=False
  - missing: termination guarantee of plans, loop-control group specification
- C09: verdict=partial score=0.5 depth=1 slides=[4, 6] critical=False
  - missing: design assumption about LLM capabilities, kernel runtime metrics aiding planning, probabilistic-error limitation on unseen intents
- C10: verdict=complete score=1.0 depth=3 slides=[6] critical=False
  - missing: model names (not visible; non-material)
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 69.83% micro-benchmark reduction, 64KB–32MB file sizes
- C12: verdict=complete score=1.0 depth=3 slides=[8] critical=False
- C13: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: 20.69% micro-benchmark figure, fewer directory-lock/metadata-commit explanation (not on-slide)
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 10.89% latency overhead, 94.49% page-cache reduction, 16MB window / Direct I/O
- C15: verdict=complete score=1.0 depth=2 slides=[8] critical=False
  - missing: 4MB file size detail (minor, non-material)
- C16: verdict=complete score=1.0 depth=2 slides=[7] critical=False
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: framework latency share 6.714%
- C18: verdict=partial score=0.5 depth=1 slides=[3, 10] critical=False
  - missing: specific kernel versions, QEMU-KVM condition
- C19: verdict=partial score=0.5 depth=1 slides=[10, 9] critical=False
  - missing: LLM Planner as flexibility-not-replacement framing, explicit non-replacement list
- C20: verdict=partial score=0.5 depth=1 slides=[3, 4, 6] critical=False
  - missing: isyscall_rt/isyscall_dev/isyscall_dry_run interfaces, three tool sets enumeration
- C21: verdict=partial score=0.5 depth=1 slides=[4] critical=False
  - missing: per-process sessions, privileged channel, user-interaction restriction
- C22: verdict=partial score=0.5 depth=1 slides=[1, 9, 10] critical=False
  - missing: 'first' novelty claim, cited declarative systems comparison

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C18: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[10]

## Faithfulness diagnostics

- [supported] A syscall can encapsulate sequencing that is redundant in a composition.
- [supported] User-space orchestration incurs traps and manages API-specific state.
- [supported] Direct kernel coding exposes a large planning space.
- [supported] The proposal aims for narrower planning choices and finer execution granularity.
- [supported] IntentOS adds an intent system call, isyscall.
- [supported] A language model orchestrates a hierarchy of kernel tools.
- [supported] Verified plans can be cached and reused with new arguments.
- [supported] The experiments test plan accuracy, execution latency, and cross-version composition.
- [supported] An uncached intent goes to the user-space planning sidecar.
- [supported] A schema encodes tool calls, control flow, and indexed arguments.
- [supported] The kernel checks and caches executable plans.
- [supported] Reused IDs bind fresh values and bypass inference.
- [supported] The hot path amortizes synthesis over repeated intents.
- [supported] Per-tool checks validate arguments and enforce caller permissions.
- [supported] Resource handles protect kernel-owned state.
- [supported] Tools enforce lock release and tracked rollback behavior.
- [supported] Static checks bound loop execution.
- [supported] The design separates kernel safety properties from the planner's semantic correctness.
- [supported] Average over four models and 31 matched intents across files, memory, and communication, oracle baseline (kernel source 
- [supported] IntentOS (syscall-grained tools in, composition plan out) reported mean accuracy is 98.38%.
- [supported] Composing predefined tools produces correct answers more often than direct kernel coding for these prompts.
- [supported] Fork + exec end-to-end isyscall latency: 56,340 ms without cached plan versus 4.56 ms with cached plan.
- [supported] Batch unlink latency: 26,477 ms without cached plan versus 4.40 ms with cached plan.
- [supported] Sliding mmap latency: 28,816 ms without cached plan versus 8,742 ms with cached plan.
- [supported] The cached path skips inference; sliding mmap still has substantial memory operation cost.
- [supported] BusyBox ash background jobs versus traditional ash shows 17.55% lower submission latency.
- [supported] Unix rm cleanup of Redis / Coreutils build artifacts versus regular rm shows 6.97% lower execution time.
- [supported] Nginx with sliding-mmap grep versus other grep methods (5 GB limit) shows 75.52% lower performance impact.
- [supported] posix_spawn, vfork, and io_uring provide dedicated, fixed OS interfaces for common cases.
- [supported] eBPF extends behavior at authorized points within existing mechanisms.
- [supported] Exokernel and bypass architectures expose lower-level resources or use specialized data-plane stacks.
- [supported] IntentOS retains kernel-native execution and adds a runtime composition surface.
- [supported] The tool hierarchy limits planner search and exposes finer execution.
- [supported] Cached plans dominate the performance case.
- [supported] Cold misses and specification errors remain relevant to applicability.
- [supported] The prototype establishes the architecture on selected Linux workloads across the tested versions.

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
