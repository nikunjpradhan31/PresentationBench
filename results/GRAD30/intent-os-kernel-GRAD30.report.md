# Evaluation Report — intent-os-kernel-GRAD30

- paper_id: intent-os-kernel
- profile_id: GRAD30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:47:09.450555Z
- model: glm-5.3-flash | reference_hash: 0ea5143e2b02
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.711 |
| Essential claim recall | 0.615 |
| Unweighted required coverage | 0.705 |
| EG (evidence grounding, gated) | 0.826 |
| SF (scientific faithfulness) | 0.975 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 0.750 |
| Audience adaptation | 0.938 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.761 |
| Redundancy ratio (5-gram overlap) | 0.002 |
| Information density | 0.493 |
| Words / slide | 59.217 |
| Prerequisite ordering | 0.704 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.417 |
| CA delta (deck - prior) | 0.417 |

- required claims: 22 | evidence claims: 9 | assertions: 40
- slides: 23 (max 25)
- target w/s: 120.0 | word_count: 1362.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=1 slides=[3] critical=False
  - missing: LoC tripling, 26.7% syscall count increase, 40% of syscalls >400 days to merge
- C02: verdict=missing score=0.0 depth=1 slides=[3, 13] critical=False
  - missing: copy_mm = 78.89% of fork latency, vfork waiting = 70.281% of latency
- C03: verdict=partial score=0.5 depth=2 slides=[4] critical=False
  - missing: named prior systems (exokernels, LibOS, unikernels, Skyloft, DemiKernel), expert knowledge requirement, development-time customization point
- C04: verdict=complete score=1.0 depth=2 slides=[5, 7, 22] critical=False
- C05: verdict=complete score=1.0 depth=3 slides=[8, 9, 12] critical=False
- C06: verdict=complete score=1.0 depth=3 slides=[5, 10] critical=False
- C07: verdict=partial score=0.5 depth=3 slides=[11] critical=False
  - missing: enumeration of the six check types, explicit 'no global locks retained across boundaries' phrasing
- C08: verdict=complete score=1.0 depth=3 slides=[12] critical=False
- C09: verdict=complete score=1.0 depth=2 slides=[5, 6, 10, 22] critical=False
- C10: verdict=complete score=1.0 depth=3 slides=[16, 17] critical=False
  - missing: names of the four models
- C11: verdict=partial score=0.5 depth=3 slides=[18] critical=False
  - missing: file size range 64KB–32MB, 880KB original file with attached data segments
- C12: verdict=complete score=1.0 depth=3 slides=[20] critical=False
- C13: verdict=complete score=1.0 depth=3 slides=[14, 18, 20] critical=False
  - missing: 50-file micro-benchmark detail, directory depth variation
- C14: verdict=missing score=0.0 depth=1 slides=[15] critical=False
  - missing: 10.89% access latency overhead, 94.49% page-cache footprint reduction, 16MB window and Direct I/O
- C15: verdict=complete score=1.0 depth=2 slides=[20] critical=False
  - missing: 4MB per-file size detail
- C16: verdict=complete score=1.0 depth=2 slides=[19] critical=False
  - missing: explicit multiplier figures in the deck
- C17: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: 6.714% framework latency figure, latency breakdown
- C18: verdict=complete score=1.0 depth=2 slides=[16, 21] critical=False
- C19: verdict=complete score=1.0 depth=2 slides=[22] critical=False
  - missing: explicit list (posix_spawn, vfork, io_uring, madvise, eBPF)
- C20: verdict=partial score=0.5 depth=2 slides=[5, 7] critical=False
  - missing: isyscall_rt / isyscall_dev / isyscall_dry_run interfaces, three tool domains explicitly
- C21: verdict=complete score=1.0 depth=2 slides=[7, 11, 12] critical=False
  - missing: per-process sessions, dedicated privileged channel detail
- C22: verdict=partial score=0.5 depth=1 slides=[5, 23, 22] critical=False
  - missing: 'first OS architecture' novelty claim, contrast with cited declarative systems

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[20]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 20]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[20]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[19]
- C17: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C18: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16, 21]

## Faithfulness diagnostics

- [supported] IntentOS separates plan synthesis, verification, and native kernel execution.
- [supported] Applications repeatedly compose fixed kernel interfaces, and coarse system calls couple necessary work with incidental w
- [supported] Compatibility makes it difficult to add a dedicated kernel interface for every application need.
- [supported] IntentOS resolves a high-level goal into kernel-native operations at runtime, shifting the composition decision into the
- [supported] IntentOS adds an intent system call, isyscall.
- [supported] A language model orchestrates a hierarchy of kernel tools.
- [supported] Verified plans can be cached and reused with new arguments.
- [partial] Kernel developers provide tool implementations and schemas, and any intent can be expressed by composing the exposed too
  - category: scope_expansion
- [supported] Reused plans can accept argument values different from the initial invocation.
- [partial] The security boundary depends on checks in the verifier and individual tools.
  - category: method_misrepresentation
- [supported] The expected performance case is a recurring intent.
- [supported] Applications submit declarative intents and arguments through isyscall; a cache is checked first, and on a miss the user
- [supported] The kernel execution plane applies verification, executes native tools, and caches the plan; the model proposes tool seq
- [supported] Plans encode tool calls and bounded control flow in nodes, with argument positions referring to entries in a separate va
- [supported] Keeping values separate from plan structure allows the same plan ID to serve repeated requests.
- [supported] On a cache miss the system requests a plan, validates it, runs the tools, and stores the plan; on a reuse hit it loads t
- [supported] Planning is hierarchical: initial compositions use syscall-grained tools, hot intents are identified via invocation trac
- [supported] Hierarchical tool exposure reduces the number of choices the planner must consider at a time.
- [supported] Each kernel tool validates arguments, permissions, and resource limits; resource handles mediate access to kernel object
- [supported] The model's interpretation of an intent is separate from the kernel's safety checks.
- [supported] Plans use a constrained loop representation, and the verifier checks that control progresses toward a finite bound; plan
- [supported] Process creation can share selected kernel resources to reduce copying, with the child completing planned operations ins
- [supported] Batch deletion of a group of files holds the directory lock once and groups updates, reducing repeated work for files th
- [supported] A sliding mmap plan keeps only the current region of a scanned file mapped, limiting the scan's memory footprint so a we
- [supported] Planner accuracy was tested with 31 intents across three domains, four language models, and identical prompts for both a
- [supported] Performance tests were run on a bare-metal Intel Xeon Platinum 8468V with Ubuntu 22.04 and Linux 6.18.6.
- [supported] Compatibility was tested on Linux 3.18, 4.19, 5.15, and 6.18 under QEMU-KVM.
- [supported] With kernel source as input and a new system call as output, the planner achieved a mean accuracy of 66.74% (oracle base
- [supported] With syscall-grained tools as input and a composition plan as output, IntentOS achieved a mean accuracy of 98.38%.
- [supported] Process launch via a specialized plan had 69.83% lower latency than separate fork and exec in microbenchmarks.
- [supported] Batch deletion had 20.69% lower deletion overhead than repeated unlink in microbenchmarks.
- [supported] With a cached plan, fork + exec latency dropped from 56,340 ms to 4.56 ms.
- [supported] With a cached plan, batch unlink latency dropped from 26,477 ms to 4.40 ms.
- [supported] With a cached plan, sliding mmap latency dropped from 28,816 ms to 8,742 ms; sliding mmap retains substantial memory ope
- [supported] BusyBox ash background jobs showed up to 17.55% lower submission latency versus traditional ash.
- [supported] Unix rm cleanup of Redis/Coreutils build artifacts showed up to 6.97% lower execution time versus regular rm.
- [supported] Nginx with sliding-mmap grep showed up to 75.52% lower performance impact versus other grep methods under a 5 GB limit.
- [supported] The same intents compose across Linux 3.18, 4.19, 5.15, and 6.18 with performance gains for fork + exec, batch unlink, a
- [supported] Limitations: unseen intents incur slow language model inference, tool-safe plans can be semantically wrong, porting requ
- [supported] Small kernel operations provide building blocks for new combinations while the kernel keeps control of execution and per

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
