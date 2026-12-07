# Evaluation Report — intent-os-kernel-RES30

- paper_id: intent-os-kernel
- profile_id: RES30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:48:56.964341Z
- model: glm-5.3-flash | reference_hash: 0ea5143e2b02
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.728 |
| Essential claim recall | 0.538 |
| Unweighted required coverage | 0.727 |
| EG (evidence grounding, gated) | 0.913 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.963 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.991 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.660 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.500 |
| Words / slide | 60.040 |
| Prerequisite ordering | 0.679 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.500 |
| CA delta (deck - prior) | 0.500 |

- required claims: 22 | evidence claims: 9 | assertions: 35
- slides: 25 (max 25)
- target w/s: 120.0 | word_count: 1501.0

## Claim diagnostics

- C01: verdict=missing score=0.0 depth=1 slides=[3, 4] critical=False
  - missing: LoC growth statistic, 26.7% syscall count increase, 400-day proposal-to-merge stat for ~40% of new syscalls
- C02: verdict=partial score=0.5 depth=1 slides=[4, 14] critical=False
  - missing: 78.89% copy_mm share of fork latency, 70.281% vfork waiting share
- C03: verdict=partial score=0.5 depth=1 slides=[3, 6] critical=False
  - missing: expert-knowledge requirement of prior approaches, focus on development-time customization / missing runtime discovery of hot compositions, named examples (LibOS, unikernels, Skyloft, DemiKernel)
- C04: verdict=complete score=1.0 depth=2 slides=[4, 5, 8] critical=False
- C05: verdict=complete score=1.0 depth=4 slides=[9, 10] critical=False
- C06: verdict=partial score=0.5 depth=3 slides=[11] critical=False
  - missing: explicit statement that tool search and deferred loading limit considered tools
- C07: verdict=partial score=0.5 depth=3 slides=[12] critical=False
  - missing: enumeration of the six check types
- C08: verdict=complete score=1.0 depth=4 slides=[13] critical=False
- C09: verdict=partial score=0.5 depth=3 slides=[7, 13, 24] critical=False
  - missing: explicit LLM tool-use capability assumption, kernel metrics aiding the planner as a stated assumption
- C10: verdict=complete score=1.0 depth=3 slides=[17, 18] critical=False
  - missing: oracle baseline requires recompilation
- C11: verdict=partial score=0.5 depth=3 slides=[19] critical=False
  - missing: 64KB-32MB executable size range, 880KB base file with data segments
- C12: verdict=complete score=1.0 depth=3 slides=[20] critical=False
- C13: verdict=complete score=1.0 depth=3 slides=[19, 20] critical=False
- C14: verdict=partial score=0.5 depth=2 slides=[16, 20] critical=False
  - missing: 10.89% latency overhead, 94.49% page-cache footprint reduction, 16MB window / Direct I/O details
- C15: verdict=complete score=1.0 depth=3 slides=[20] critical=False
  - missing: 4MB per-file detail
- C16: verdict=complete score=1.0 depth=3 slides=[21] critical=False
  - missing: explicit speedup ratios (derivable)
- C17: verdict=complete score=1.0 depth=3 slides=[23] critical=False
- C18: verdict=complete score=1.0 depth=3 slides=[17, 22] critical=False
- C19: verdict=complete score=1.0 depth=3 slides=[6, 24] critical=False
- C20: verdict=partial score=0.5 depth=3 slides=[5, 8, 10, 18] critical=False
  - missing: isyscall_dev direct plan-execution interface, isyscall_dry_run dry-run interface
- C21: verdict=partial score=0.5 depth=3 slides=[8] critical=False
  - missing: per-process session maintenance, dedicated privileged channel, isyscall-only interaction restriction
- C22: verdict=partial score=0.5 depth=1 slides=[3, 25] critical=False
  - missing: first OS architecture novelty claim, named declarative-system comparisons

## Evidence diagnostics

- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[19]
- C12: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[20]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[19, 20]
- C14: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[16, 20, 21]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[20]
- C16: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[21]
- C17: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[23]
- C18: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[22]

## Faithfulness diagnostics

- [supported] IntentOS is a runtime syscall specialization system with checked tools and an amortized synthesis path.
- [supported] IntentOS adds an intent system call, isymbol isyscall.
- [supported] A language model orchestrates a hierarchy of kernel tools in IntentOS.
- [supported] Verified plans can be cached and reused with new arguments.
- [supported] Fixed POSIX interfaces like posix_spawn, vfork, and io_uring provide dedicated fixed OS interfaces for common cases.
- [supported] eBPF extends kernel behavior at authorized points within existing mechanisms.
- [supported] Exokernel and bypass architectures expose lower-level resources or use specialized data-plane stacks.
- [supported] IntentOS retains kernel-native execution and adds a runtime composition surface.
- [supported] Planning and execution use different components: an application submits declarative intent via isyscall, a user-space si
- [supported] The language model proposes tool sequences and native kernel code performs the operations.
- [supported] Plan nodes encode tool calls and bounded control flow; argument positions refer to entries in a separate value array, an
- [supported] Keeping values separate allows the same plan ID to serve repeated requests with different argument values.
- [supported] On cache miss, the system requests a plan, validates it, runs the tools, and stores the plan; on a reused intent with pl
- [supported] Hierarchical tool exposure starts with syscall-grained tools, identifies hot intents via invocation traces and kernel me
- [supported] Per-tool checks validate arguments and enforce caller permissions; resource handles protect kernel-owned state; tools en
- [supported] The design separates kernel safety properties from the planner's semantic correctness.
- [supported] Plan verification (bounds on progressing loops) and runtime tool checks cover different properties, and bounded executio
- [supported] Fork/exec specialization shares selected resources to reduce copying, completes planned operations inside the kernel, av
- [supported] Batch deletion holds the directory lock once and groups updates, reducing repeated lock/update work for files sharing a 
- [supported] A sliding-window mmap keeps only the current region of a background search mapped, limiting the scan's memory footprint 
- [supported] Planner accuracy was evaluated with 31 intents across three domains, four language models, with the same prompts for bot
- [supported] Performance experiments used a bare-metal Intel Xeon Platinum 8468V running Ubuntu 22.04 with Linux 6.18.6.
- [supported] Compatibility experiments used Linux 3.18, 4.19, 5.15, and 6.18 under QEMU-KVM.
- [supported] Average planner accuracy over four models and 31 matched intents: oracle baseline (kernel source in, new syscall out) 66
- [supported] Process launch via the specialized path is 69.83% lower latency than separate fork and exec on bare-metal Linux 6.18.6 m
- [supported] Batch deletion is 20.69% lower deletion overhead than repeated unlink.
- [supported] BusyBox ash background jobs with the specialized path show 17.55% lower submission latency than traditional ash.
- [supported] Unix rm cleanup of Redis/Coreutils build artifacts with batch deletion shows 6.97% lower execution time than regular rm.
- [supported] Nginx with sliding-mmap grep shows 75.52% lower performance impact than other grep methods at a 5 GB limit.
- [supported] End-to-end isyscall latency: fork+exec 56,340 ms full planning vs 4.56 ms cached; batch unlink 26,477 ms vs 4.40 ms; sli
- [supported] The cached path skips inference, and sliding mmap still has substantial memory operation cost.
- [supported] The same intents compose across Linux 3.18, 4.19, 5.15, and 6.18, with figures reporting gains for fork+exec, batch unli
- [supported] Framework (lookup, argument parsing, extra pointer accesses) accounts for up to 6.714% of isyscall latency for the teste
- [supported] Unseen intents incur slow language-model inference (cold-path latency), tool-safe plans can be semantically wrong, porti
- [supported] Cached plans dominate the performance case; cold misses and specification errors remain relevant to applicability.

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
