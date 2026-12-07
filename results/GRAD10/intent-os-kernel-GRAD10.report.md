# Evaluation Report — intent-os-kernel-GRAD10

- paper_id: intent-os-kernel
- profile_id: GRAD10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:46:12.641102Z
- model: glm-5.3-flash | reference_hash: 0ea5143e2b02
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.202 |
| Essential claim recall | 0.154 |
| Unweighted required coverage | 0.182 |
| EG (evidence grounding, gated) | 0.261 |
| SF (scientific faithfulness) | 0.984 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.150 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.377 |
| Words / slide | 56.500 |
| Prerequisite ordering | 0.375 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.250 |
| CA delta (deck - prior) | 0.250 |

- required claims: 22 | evidence claims: 9 | assertions: 32
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 565.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=0 slides=[2] critical=False
  - missing: 26.7% syscall growth stat, LOC tripling, 400-day merge latency / 40% of new syscalls, version range
- C02: verdict=missing score=0.0 depth=0 slides=[2] critical=False
  - missing: copy_mm 78.89% of fork latency, vfork waiting 70.281% of vfork latency
- C03: verdict=missing score=0.0 depth=1 slides=[3] critical=False
  - missing: expert knowledge requirement, development-time focus, runtime discovery/optimization gap, list of prior systems
- C04: verdict=partial score=0.5 depth=1 slides=[4, 5] critical=False
  - missing: explicit 'micro-syscall' decomposition framing, designed to enhance not replace existing ecosystems statement
- C05: verdict=partial score=0.5 depth=2 slides=[4, 5, 8] critical=False
  - missing: plan verifier requirement before caching, args-decoupled reuse rationale
- C06: verdict=missing score=0.0 depth=1 slides=[4] critical=False
  - missing: initial coarse-tool plans for correctness, progressive substitution with low-level tools, tool search / deferred loading qualification
- C07: verdict=partial score=0.5 depth=2 slides=[6] critical=False
  - missing: six check types enumerated, lock reentrancy phrasing, independence from LLM correctness qualification
- C08: verdict=missing score=0.0 depth=0 slides=[5] critical=False
  - missing: bounded-loop checking, termination guarantee, loop-control groups
- C09: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: design assumption about LLM tool-use, runtime metrics aiding planning, probabilistic-error limitation note
- C10: verdict=complete score=1.0 depth=2 slides=[7] critical=False
  - missing: individual model names, oracle recompilation requirement note
- C11: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 69.83% latency reduction, file-size range, micro-benchmark condition
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Busybox-ash integration, 17.55% reduction, background job condition
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 20.69% micro-benchmark result, 6.97% total execution time reduction, 50-file condition
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: slidingmmap semantics, 10.89% latency overhead, 94.49% cache reduction, 16MB window / Direct I/O
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Nginx frontend scenario, 75.52% impact reduction, 5GB / 4MB file conditions
- C16: verdict=complete score=1.0 depth=2 slides=[8] critical=False
  - missing: explicit speedup multiples printed on slide (numbers are derivable)
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 6.714% framework overhead, latency decomposition
- C18: verdict=missing score=0.0 depth=1 slides=[4, 9] critical=False
  - missing: kernel versions 3.18/4.19/5.15/6.18, measured consistent improvements, compatibility test framing
- C19: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: cold-path latency limitation, probabilistic errors on unseen intents, not replacing posix_spawn/vfork/io_uring/madvise/eBPF
- C20: verdict=missing score=0.0 depth=0 slides=[4] critical=False
  - missing: isyscall_rt/isyscall_dev/isyscall_dry_run, three tool sets, Linux prototype / non-portability
- C21: verdict=partial score=0.5 depth=2 slides=[5, 6] critical=False
  - missing: per-process sessions, dedicated privileged channel, interaction only via isyscall entries
- C22: verdict=missing score=0.0 depth=0 slides=[4, 10] critical=False
  - missing: novelty positioning claim, declarative semantics-extension principle, comparison to declarative systems

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C18: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[4, 9]

## Faithfulness diagnostics

- [partial] IntentOS separates plan synthesis, verification, and native kernel execution
- [supported] Application goals can span several system calls
- [supported] Applications repeatedly compose fixed kernel interfaces
- [supported] Coarse system calls couple necessary work with incidental work
- [supported] Compatibility makes it difficult to add a dedicated interface for every need
- [supported] The paper targets the semantics of recurring compositions
- [supported] Developers still compose existing calls (eBPF-style customization inserts policy at supported points; fixed system calls
- [supported] IntentOS resolves a high-level goal into kernel-native operations at runtime
- [supported] The proposed interface shifts the composition decision into the operating-system architecture
- [supported] IntentOS adds an intent system call, isyscall
- [supported] A language model orchestrates a hierarchy of kernel tools
- [supported] Verified plans can be cached and reused with new arguments
- [supported] The experiments test plan accuracy, execution latency, and cross-version composition
- [supported] Applications submit declarative intents through isyscall; on cache miss a user-space sidecar asks the planner for a sequ
- [supported] The model proposes tool sequences, while native kernel code performs the operations
- [supported] Each tool validates arguments, permissions, and resource limits
- [supported] Resource handles mediate access to kernel objects
- [supported] Tools release global locks before returning
- [supported] Error handling reclaims resources and reverts tracked partial effects
- [supported] The model's interpretation of an intent is separate from the kernel's safety checks
- [supported] With oracle input (kernel source in, new system call out), reported mean accuracy is 66.74%
- [supported] With IntentOS (syscall-grained tools in, composition plan out), reported mean accuracy is 98.38%
- [supported] Average over four models and 31 matched intents across files, memory, and communication
- [supported] Composing predefined tools produces correct answers more often than direct kernel coding
- [supported] Fork + exec latency: 56,340 ms without cached plan versus 4.56 ms with cached plan
- [supported] Batch unlink latency: 26,477 ms without cached plan versus 4.40 ms with cached plan
- [supported] Sliding mmap latency: 28,816 ms without cached plan versus 8,742 ms with cached plan
- [supported] The cached path skips inference; sliding mmap still has substantial memory operation cost
- [supported] Reproduction should keep each application, operation, and Linux baseline paired, use the same 31 intent prompts, measure
- [supported] Small kernel operations provide building blocks for new combinations
- [supported] The kernel keeps control of execution and permissions
- [supported] The prototype shows gains for recurring, application-specific requests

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
