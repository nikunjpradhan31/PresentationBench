# Evaluation Report — verified-quantum-programs-RES30

- paper_id: verified-quantum-programs
- profile_id: RES30
- git_sha: 40178f7 | timestamp: 2026-12-07T04:00:20.171296Z
- model: glm-5.3-flash | reference_hash: 56daa0f55546
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.750 |
| Essential claim recall | 0.700 |
| Unweighted required coverage | 0.737 |
| EG (evidence grounding, gated) | 0.652 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.911 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.978 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.565 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.532 |
| Words / slide | 63.826 |
| Prerequisite ordering | 0.750 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.625 |
| CA delta (deck - prior) | 0.375 |

- required claims: 19 | evidence claims: 9 | assertions: 36
- slides: 23 (max 25)
- target w/s: 120.0 | word_count: 1468.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[4, 5] critical=False
  - missing: LLM validation framing not explicit (simulation framing used instead)
- C02: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: LLM lag vs math/classical domains, concurrent formalization of known algorithms
- C03: verdict=complete score=1.0 depth=2 slides=[3, 10, 14, 15, 16, 17, 18] critical=False
  - missing: 'quantum Hoare logic' not named explicitly (only Hoare triple shown)
- C04: verdict=partial score=0.5 depth=3 slides=[3, 8, 12] critical=False
  - missing: 'sorry' placeholder in specification, Lean Comparator name, 'researchers review only the spec' statement
- C05: verdict=complete score=1.0 depth=3 slides=[10, 11, 9] critical=False
  - missing: Feng/Ying attribution not on slides (minor), specific T-gate and qubit-number bound examples not shown
- C06: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: Toffoli 4T via temporary-AND uncomputation, 2D surface-code lattice-surgery assumption, parallel-factory caveat
- C07: verdict=complete score=1.0 depth=3 slides=[14] critical=False
  - missing: none significant
- C08: verdict=complete score=1.0 depth=3 slides=[15] critical=False
  - missing: explicit statement that baseline cost is a lower bound and neglects persistent registers (qualifications)
- C09: verdict=complete score=1.0 depth=3 slides=[16, 20] critical=False
  - missing: '11.8×' not printed but directly derivable; 500-run averaging not stated
- C10: verdict=complete score=1.0 depth=3 slides=[17] critical=False
  - missing: Ref. 59 QSP tightening attribution not visible (qualification)
- C11: verdict=complete score=1.0 depth=3 slides=[18] critical=False
  - missing: baseline 481-qubit figure not visible
- C12: verdict=partial score=0.5 depth=2 slides=[16] critical=False
  - missing: momentum reuse 10% T-per-step reduction, 42-qubit register, Pauli-subroutine vs basis-change attribution
- C13: verdict=complete score=1.0 depth=3 slides=[17] critical=False
  - missing: fine details (Bernstein polynomial in r², vs alias sampling); slide implies not-only-changes via '…and charge encoding yield' phrasing
- C14: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: >95% T-gate saving share, most-of-qubit-saving claim, prior one-hot-mixing work
- C15: verdict=partial score=0.5 depth=3 slides=[19] critical=False
  - missing: 13% to 63% range across applications
- C16: verdict=complete score=1.0 depth=3 slides=[12, 21] critical=False
  - missing: explicit list of gaming tactics; specific allowed axioms
- C17: verdict=partial score=0.5 depth=2 slides=[22, 20] critical=False
  - missing: ~10¹² teraquop vs ~10¹⁵ figures, explicit orders-of-magnitude statement
- C18: verdict=partial score=0.5 depth=2 slides=[22] critical=False
  - missing: non-BO spec all-inputs example, DFTHC/representation detail
- C19: verdict=partial score=0.5 depth=2 slides=[7, 8, 12] critical=False
  - missing: interpretation phase, reallocation-not-replacement framing

## Evidence diagnostics

- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[14]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[15]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16, 20]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18, 20]
- C12: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[16]
- C13: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[17]
- C14: P=1.0 R=1.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C15: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[19]

## Faithfulness diagnostics

- [supported] The paper presents a workflow for discovering formally verified quantum programs using AI, with frozen Lean specificatio
- [supported] The workflow has three stages: formalization (define language, behavior, resource model), discovery (search with agent t
- [supported] Gemini 4 Carbon teams explore implementation candidates while Lean proves operational correctness and resource bounds.
- [supported] Task-specific results include asymptotic rounds and logical spacetime.
- [supported] The verifier is the common evaluation surface across heterogeneous search methods.
- [external_context] General state-vector simulation grows rapidly with qubit count.
- [supported] Numerical scoring can evaluate restricted gate sets efficiently, but asymptotic and all-input claims require additional 
- [supported] Teams vary internally and submit against the same external verification rules, unlike single-loop optimization or fixed 
- [supported] A Lean library expresses and verifies programs with quantum and classical operations; tasks are frozen before agent sear
- [supported] The workflow is evaluated across search, arithmetic, and three scientific simulations.
- [supported] Logical resource counts omit physical routing and error correction costs; valid proofs inherit the scope and quality of 
- [supported] The paper fixes the workflow and verifier across tasks, with team architecture varying by task.
- [supported] The program language includes classical operations (assignment, branches, unbounded loops), quantum operations (unitary 
- [supported] Correctness and cost must account for measurement-dependent executions.
- [supported] Verification uses weakest preconditions: compute wp(P, Ψ) from the desired output Ψ and prove the input assertion implie
- [supported] The library formalizes total correctness and counts expected or worst-case resources.
- [supported] Q × T (product of logical qubits and T gates) is the cost measure for four task families; expected oracle rounds allow p
- [supported] The objective compares designs within a task and abstracts away hardware execution time.
- [supported] Submissions are checked independently in a clean sandbox, comparing theorem statements and transitive definitions agains
- [supported] A coherent subset-walk algorithm maintains a superposition over subsets of m candidates, encodes parity of remaining mar
- [supported] Finding all marked items benefits when a final query can extract them together.
- [supported] For finding any one of k marked items (with shared register, large N, powers-of-two m and k up to 1,024), the protocol m
- [supported] For finding all k marked items, the protocol improves across k ≥ 2 with up to 2.57× fewer expected rounds; the largest f
- [supported] For 25-bit fixed-point arcsin over [−1,1] with error ≤ 1.25×10⁻⁷, the piecewise-polynomial baseline (error ≈ 10⁻⁶) costs
- [supported] Lifting the gate restriction cuts another 11% from the intermediate arcsin solution, yielding over 290× improvement vers
- [supported] For stopping power of an α particle with 218 electrons and 216 fixed protons (error 10⁻² on same-spin antisymmetric stat
- [supported] Exploiting Pauli exclusion lowers the walk-step count 12.8×, with 1.42× T gates per step.
- [supported] For C₂₃H₂₀N₃O molecular dynamics (187 electrons, 47 quantum nuclei, 1 fs evolution, error ≤ 10⁻²), the refined published
- [supported] For cytochrome P450 Compound I (63 electrons in 58 orbitals, fixed Hamiltonian factorization, states within 0.1 Ha of gr
- [supported] The unweighted mean share of logarithmic resource reduction across three science tasks after sharing began: 61% from ide
- [supported] Verified scientific circuits use 4,338 logical qubits (fusion stopping power), 6,033 (non-Born–Oppenheimer dynamics), an
- [supported] The authors report revising a cost rule when it rewarded a spurious improvement, illustrating that valid proofs can expl
- [supported] The scientific circuits exceed projected early fault-tolerant hardware resources; proof-checking catches invalid proofs 
- [supported] Fixing the factorization or allowed input space constrains discoverable optimizations; a physical design could favor a d
- [supported] Verified candidates improve several distinct cost models under fixed tasks; matching errors, input scope, and compilatio
- [supported] Proofs support comparison before physical execution at the required scale.

## Comprehension QA

- [question_only] Q01: grade=0.5 grounded=False
- [question_only] Q02: grade=0.5 grounded=False
- [question_only] Q03: grade=0.0 grounded=False
- [question_only] Q04: grade=0.5 grounded=False
- [question_only] Q05: grade=0.0 grounded=False
- [question_only] Q06: grade=0.0 grounded=False
- [question_only] Q07: grade=0.0 grounded=False
- [question_only] Q08: grade=0.0 grounded=False
- [question_only] Q09: grade=0.0 grounded=False
- [question_only] Q10: grade=0.5 grounded=False
- [question_only] Q11: grade=0.5 grounded=False
- [question_only] Q12: grade=0.5 grounded=False
