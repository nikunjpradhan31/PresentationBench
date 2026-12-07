# Evaluation Report — verified-quantum-programs-RES10

- paper_id: verified-quantum-programs
- profile_id: RES10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:59:17.131035Z
- model: glm-5.3-flash | reference_hash: 56daa0f55546
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.573 |
| Essential claim recall | 0.400 |
| Unweighted required coverage | 0.553 |
| EG (evidence grounding, gated) | 0.739 |
| SF (scientific faithfulness) | 0.985 |
| Critical errors | 0 |
| Depth fit | 0.891 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.973 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.750 |
| Redundancy ratio (5-gram overlap) | 0.000 |
| Information density | 0.430 |
| Words / slide | 64.500 |
| Prerequisite ordering | 0.667 |
| Narrative flow | 0.600 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.625 |
| CA delta (deck - prior) | 0.375 |

- required claims: 19 | evidence claims: 9 | assertions: 34
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 645.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
- C02: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: lag relative to math/classical algorithms, verification hardness without fault-tolerant hardware, concurrent work limited to verifying known algorithms
- C03: verdict=complete score=1.0 depth=2 slides=[3, 4] critical=False
- C04: verdict=partial score=0.5 depth=2 slides=[5] critical=False
  - missing: Gemini 4 Carbon models, sorry placeholders in specification, Lean Comparator verifier name, researchers review only the spec
- C05: verdict=complete score=1.0 depth=3 slides=[4] critical=False
  - missing: Feng and Ying QHL attribution and modifications
- C06: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: Toffoli cost 4 T gates via measurement-based uncomputation, 2D planar surface-code lattice-surgery modeling, clean workspace ancillas in peak qubit count
- C07: verdict=complete score=1.0 depth=3 slides=[6] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[7] critical=False
- C09: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: 4,338 logical qubits (vs baseline 5,650), averaging over 500 runs
- C10: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: 6,033 logical qubits, C23H20N3O non-BO problem identification, t=1 fs, ε=10⁻² specification
- C11: verdict=partial score=0.5 depth=2 slides=[8] critical=False
  - missing: 333 vs 481 logical qubits, Δ=0.1 Ha eigenstate scope and RMSE ≤1 mHa, DFTHC factorization fixed
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: real-space Fourier transform exploiting Pauli exclusion, 12.8× fewer walk steps at 1.42× T per step, 42-qubit momentum register with 10% T-per-step saving, range separation ~1.4 Ha
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: measurement-based ancilla loading, piecewise Bernstein polynomial 1/r via comparisons/table lookup, Boolean-logic nuclear charges replacing alias sampling, 25,102 T/step vs 46.8k baseline
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: one-hot register for weights and angles, >95% of T-gate saving per step, contrast with prior one-hot vs binary findings
- C15: verdict=partial score=0.5 depth=2 slides=[9] critical=False
  - missing: cross-team share range 13%–63%, observational attribution caveat is present (slide 9)
- C16: verdict=complete score=1.0 depth=2 slides=[5] critical=False
  - missing: specific allowed axiom names (propext, Quot.sound, Classical.choice), explicit enumeration of gaming attacks
- C17: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: teraquop vs application-scale Q·T comparison (~10¹² vs ~10¹⁵), explicit statement that simulations exceed early FT hardware by orders of magnitude
- C18: verdict=partial score=0.5 depth=1 slides=[10, 8] critical=False
  - missing: non-BO spec covering all input states including unphysical ones, DFTHC factorization excluded from improvement in P450
- C19: verdict=partial score=0.5 depth=1 slides=[3, 5] critical=False
  - missing: researchers interpret verified solutions, shifts rather than replaces human researchers, external verification enabling independent teams to build on each other

## Evidence diagnostics

- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[6]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[8]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]

## Faithfulness diagnostics

- [supported] The paper presents frozen Lean specifications and proof-graded search for logical-resource reductions to discover formal
- [external_context] General state-vector simulation grows rapidly with qubit count.
- [supported] Numerical scoring can evaluate restricted gate sets efficiently.
- [supported] Asymptotic and all-input claims require additional reasoning beyond simulation.
- [supported] Formal proof extends the candidate domain while preserving exact checks against the task.
- [supported] A Lean library expresses and verifies programs with quantum and classical operations.
- [supported] Researchers freeze the task before agent search.
- [supported] Independent team proposals compete on proven resource bounds.
- [supported] The workflow is evaluated across search, arithmetic, and three scientific simulations.
- [supported] The program logic combines classical stores with quantum assertions and measurement-dependent semantics.
- [supported] Weakest preconditions are computed backward using denotational semantics.
- [supported] The method proves expected or worst-case resource bounds across branches and loops.
- [supported] The program proof certifies more than the unitary realized on one test input.
- [supported] Every submission is checked independently in a clean sandbox.
- [supported] Theorem statements and transitive definitions are compared against the fixed specification.
- [supported] The allowed axiom set is enforced and resource theorems are verified.
- [supported] The external comparison controls changes to the formal problem while specification design remains load-bearing.
- [supported] For the output task of finding any one of k marked items (shared register, large N, powers-of-two m and k up to 1,024), 
- [supported] For the find-all-k task, the parallel Grover protocol improves for k ≥ 2 with up to 2.57× fewer expected rounds.
- [supported] The largest find-all gains come from coherent search over subsets rather than partitioned search.
- [partial] A piecewise-polynomial baseline for 25-bit fixed-point arcsin over [−1,1] has error ≈ 10^-6 and logical resource cost gr
  - category: scope_expansion
- [supported] A classically tractable kickmix circuit for the 25-bit arcsin task has cost 4,152 T gates × 100 qubits with error ≤ 1.25
- [supported] A final Lean-verified circuit for the 25-bit arcsin task has cost 3,698 T gates × 100 qubits with error ≤ 1.25 × 10^-7.
- [supported] Lifting the gate restriction cuts another 11% from the intermediate solution, yielding over 290× reduction vs baseline f
- [supported] For fusion stopping power, the verified circuit uses 4.59 × 10^14 versus a baseline of 5.42 × 10^15 (11.8× reduction) in
- [supported] For light-driven molecular dynamics, the verified circuit uses 6.06 × 10^14 versus a baseline of 4.98 × 10^15 (8.22× red
- [supported] For cytochrome P450 energy estimation, the verified circuit uses 4.37 × 10^11 versus a baseline of 1.09 × 10^12 (2.49× r
- [supported] Each reduction compares two circuits for one modeled task under its specified error target.
- [supported] The unweighted mean share of logarithmic resource reduction across three science tasks was 61% within team, 15% cross-te
- [supported] Idea attribution tracks idea origins and is observational, showing reuse across teams.
- [supported] Verified candidates improve several distinct cost models under fixed tasks.
- [supported] Matching errors, input scope, and compilation choices is essential for comparability.
- [supported] Larger-scale use requires formal hardware constraints and better task representation.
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
