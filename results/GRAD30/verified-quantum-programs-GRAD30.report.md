# Evaluation Report — verified-quantum-programs-GRAD30

- paper_id: verified-quantum-programs
- profile_id: GRAD30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:58:23.181846Z
- model: glm-5.3-flash | reference_hash: 56daa0f55546
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.802 |
| Essential claim recall | 0.700 |
| Unweighted required coverage | 0.789 |
| EG (evidence grounding, gated) | 0.913 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.948 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.987 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.833 |
| Redundancy ratio (5-gram overlap) | 0.008 |
| Information density | 0.526 |
| Words / slide | 63.143 |
| Prerequisite ordering | 0.706 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.583 |
| CA delta (deck - prior) | 0.333 |

- required claims: 19 | evidence claims: 9 | assertions: 29
- slides: 21 (max 25)
- target w/s: 120.0 | word_count: 1326.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[3, 4] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[3, 4] critical=False
  - missing: LLM application lag vs math/classical algorithms, verification hard without fault-tolerant hardware, concurrent formalization work targeted at known algorithms
- C03: verdict=complete score=1.0 depth=2 slides=[5, 9] critical=False
  - missing: 'quantum Hoare logic' not named by that exact term, though Hoare triple/weakest-precondition machinery is shown
- C04: verdict=partial score=0.5 depth=2 slides=[5, 7, 11, 19] critical=False
  - missing: 'sorry' placeholder mechanism in specification, iterating on Lean kernel error feedback, heterogeneous team compositions
- C05: verdict=complete score=1.0 depth=3 slides=[9, 8] critical=False
  - missing: Examples 'T-gate count and qubit number' not explicitly named as the costed resources (only 'resources')
- C06: verdict=partial score=0.5 depth=2 slides=[6, 14, 15, 16] critical=False
  - missing: Toffoli = 4T via measurement-based uncomputation, surface-code lattice-surgery architecture assumption, peak-qubit/clean-ancilla definition of Q, parallel-factory caveat
- C07: verdict=complete score=1.0 depth=3 slides=[13] critical=False
- C08: verdict=complete score=1.0 depth=3 slides=[14] critical=False
  - missing: Caveat that baseline's larger error makes its cost a lower bound; baseline neglects persistent registers/branch-selection blocks (the slide shows the error mismatch but does not state the lower-bound implication)
- C09: verdict=complete score=1.0 depth=3 slides=[15] critical=False
  - missing: Averaging over 500 runs (50 repeats × 10 time steps) and baseline convention differences not visible
- C10: verdict=complete score=1.0 depth=3 slides=[16] critical=False
- C11: verdict=partial score=0.5 depth=2 slides=[17] critical=False
  - missing: 333 and 481 logical qubit counts
- C12: verdict=partial score=0.5 depth=2 slides=[15] critical=False
  - missing: Fourier transform to real-space grid mechanism, 42-qubit momentum register and 10% T-gate-per-step reduction, cancellation caveat
- C13: verdict=complete score=1.0 depth=2 slides=[16] critical=False
  - missing: Specific detail: Bernstein polynomial in r² computed via comparisons and table lookup instead of multiplication, Boolean logic on uniform superposition replacing alias sampling, 25102 vs 46.8k routing T figures
- C14: verdict=partial score=0.5 depth=1 slides=[17] critical=False
  - missing: >95% share of T-gate saving per step, one-hot used for both term weights and rotation angles, prior-work finding that one-hot alone was narrowly worse
- C15: verdict=partial score=0.5 depth=2 slides=[18] critical=False
  - missing: 13–63% cross-team share range across tasks
- C16: verdict=partial score=0.5 depth=2 slides=[11] critical=False
  - missing: List of gaming behaviors agents may attempt, grading isolated from agent environment, specific allowed axioms (propext, Quot.sound, Classical.choice)
- C17: verdict=complete score=1.0 depth=2 slides=[20, 21] critical=False
  - missing: Specific teraquop (~10^12) and FASQ (~10^15) scale points not shown
- C18: verdict=complete score=1.0 depth=1 slides=[20] critical=False
  - missing: Non-BO spec requiring correctness on all input states including unphysical exchange-symmetry-breaking states (explicitly not visible)
- C19: verdict=complete score=1.0 depth=1 slides=[21, 7, 12] critical=False
  - missing: 'Researchers interpret verified solutions' only weakly implied by Slide 21's closing point; workflow supports active steering caveat not shown

## Evidence diagnostics

- C07: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[13]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[14]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[15]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C12: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[15]
- C13: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[16]
- C14: P=1.0 R=1.0 A=1.0 I=0.0 -> e=0.50 slides=[17]
- C15: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[18]

## Faithfulness diagnostics

- [supported] The paper presents program synthesis with independently verified correctness and logical resource bounds for quantum pro
- [supported] Classical simulation becomes infeasible for large quantum states, so numerical evaluation alone cannot validate candidat
- [supported] The paper replaces direct evaluation at hard scales with formal proof checking.
- [supported] Simulation can guide candidate improvement for restricted gates or small instances, while proofs establish guarantees fo
- [supported] A Lean library expresses and verifies programs with quantum and classical operations.
- [supported] The workflow was evaluated across search, arithmetic, and three scientific simulations.
- [supported] Humans specify valid inputs, output tolerance, and cost metric; the verifier holds definitions and allowed assumptions f
- [supported] Logical resource counts omit physical routing and error correction costs.
- [supported] The language supports classical assignment, branches, and unbounded loops, quantum unitary gates, measurement, and reset
- [supported] Correctness and cost must account for measurement-dependent executions.
- [supported] The method computes a weakest precondition wp(P, Ψ) from the desired output and proves the input assertion implies the r
- [supported] The library formalizes total correctness and counts expected or worst-case resources.
- [supported] A simulation-task verification consists of specifying the target, bounding approximation error of the circuit's unitary,
- [supported] The Lean Comparator checks statements, definitions, and allowed axioms; an external sandbox replays the check independen
- [supported] Parallel Grover search requires up to 1.22× fewer expected query rounds for find-one-of-k with m,k ≥ 2, matching at m = 
- [supported] Parallel Grover achieves up to 2.57× fewer expected rounds for find-all-k across k ≥ 2.
- [supported] The largest find-all gains come from coherent search over subsets rather than partitioned search.
- [supported] For 25-bit fixed-point arcsin, the piecewise-polynomial baseline costs more than 1.08 × 10^8 Q×T with error ≈ 10^−6.
- [supported] A classically tractable kickmix circuit costs 4,152 T gates × 100 qubits and the final Lean-verified circuit costs 3,698
- [supported] Lifting the gate restriction cuts another 11% from the intermediate solution, yielding over 290× improvement vs baseline
- [supported] For α-particle stopping power, the recomputed published baseline costs 5.42 × 10^15 while the verified real-space design
- [supported] Exploiting Pauli exclusion lowers walk-step count 12.8× with 1.42× T gates per step.
- [supported] For molecular dynamics of C₂₃H₂₀N₃O, the refined published baseline costs 4.98 × 10^15 while the verified design with 6,
- [supported] Coordinate copying with measurement cleanup, sampled Bernstein approximation, and charge encoding yield the molecular dy
- [supported] For Compound I enzyme simulation at root-mean-square error ≤ 1 mHa, the adjusted baseline costs 1.09 × 10^12 and the ver
- [supported] Across three science tasks after sharing began, the unweighted mean share of logarithmic resource reduction is 61% withi
- [supported] Large-scale autonomous discovery uses Gemini 4 Carbon, with task-specific team organization.
- [supported] The scientific circuits exceed projected early fault-tolerant hardware resources.
- [supported] A physical design could favor a different objective, such as T depth or a qubit-weighted metric.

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
