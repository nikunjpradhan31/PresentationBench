# Evaluation Report — verified-quantum-programs-GRAD10

- paper_id: verified-quantum-programs
- profile_id: GRAD10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:57:17.244238Z
- model: glm-5.3-flash | reference_hash: 56daa0f55546
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.490 |
| Essential claim recall | 0.200 |
| Unweighted required coverage | 0.474 |
| EG (evidence grounding, gated) | 0.522 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 2.350 |
| Redundancy ratio (5-gram overlap) | 0.004 |
| Information density | 0.413 |
| Words / slide | 61.900 |
| Prerequisite ordering | 0.615 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.417 |
| CA delta (deck - prior) | 0.167 |

- required claims: 19 | evidence claims: 9 | assertions: 25
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 619.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=2 slides=[2] critical=False
  - missing: formal proof is proposed as alternative
- C02: verdict=partial score=0.5 depth=2 slides=[2] critical=False
  - missing: lag vs. math/classical algorithms, prior/concurrent LLM formalization verifying known algorithms
- C03: verdict=partial score=0.5 depth=2 slides=[3, 7] critical=False
  - missing: quantum Hoare logic (QHL) as library foundation
- C04: verdict=partial score=0.5 depth=2 slides=[9, 6] critical=False
  - missing: sorry placeholders in spec, agent iteration on Lean kernel feedback, researcher involvement limited to spec review
- C05: verdict=partial score=0.5 depth=2 slides=[3, 5] critical=False
  - missing: total Hoare triples, weakest precondition method, T/qubit cost bounds including branches and loops
- C06: verdict=complete score=1.0 depth=1 slides=[7] critical=False
  - missing: Toffoli 4T pricing, surface-code lattice-surgery assumptions
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all Grover results
- C08: verdict=complete score=1.0 depth=3 slides=[8] critical=False
  - missing: explicit 3.70×10⁵ Q·T figure (computable from shown values)
- C09: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: 4,338 logical qubits
- C10: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: 6,033 logical qubits, non-BO dynamics task framing
- C11: verdict=partial score=0.5 depth=2 slides=[7] critical=False
  - missing: 333 vs 481 logical qubits
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all stopping-power method details
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all non-BO method details
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: one-hot encoding analysis
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: collaboration attribution results
- C16: verdict=partial score=0.5 depth=1 slides=[6] critical=False
  - missing: gaming threat list, grading isolation from agent environment
- C17: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: explicit statement that improved simulations still exceed near-term FTQC by orders of magnitude
- C18: verdict=partial score=0.5 depth=1 slides=[3, 7] critical=False
  - missing: non-BO spec covering unphysical states, fixed DFTHC factorization
- C19: verdict=complete score=1.0 depth=1 slides=[10, 4] critical=False
  - missing: active-steering qualification

## Evidence diagnostics

- C07: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[7]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] Classical simulation becomes infeasible for large quantum states.
- [supported] Some candidate programs quantify over many inputs or asymptotic sizes, so numerical evaluation alone cannot validate the
- [supported] The paper replaces direct evaluation at hard scales with formal proof checking.
- [supported] A Lean library expresses and verifies programs with quantum and classical operations.
- [supported] The task is frozen before agent search begins.
- [supported] Independent team proposals compete on proven resource bounds.
- [supported] The workflow is evaluated across search, arithmetic, and three scientific simulations.
- [supported] The workflow keeps a fixed verifier while team architecture varies by task.
- [supported] A simulation task consists of obligations: defining the target (Hamiltonian, time, allowed initial states), bounding the
- [supported] Separate obligations expose whether a candidate improves the implementation or changes the modeled task.
- [supported] The Lean Comparator checks statements, definitions, and allowed axioms.
- [supported] An external sandbox independently replays the proof check.
- [supported] Passing requires a proof of the frozen statement including its resource claims.
- [supported] Verified circuits reduce resource cost (logical qubits × T gates) for fusion stopping power from a baseline of 5.42 × 10
- [supported] Verified circuits reduce resource cost for light-driven molecular dynamics from 4.98 × 10^15 to 6.06 × 10^14, an 8.22× r
- [supported] Verified circuits reduce resource cost for cytochrome P450 energy estimation from 1.09 × 10^12 to 4.37 × 10^11, a 2.49× 
- [supported] Each reduction compares two circuits for one modeled task under its specified error target.
- [supported] The arithmetic task is 25-bit fixed-point arcsin over [−1, 1] with output error ≤ 1.25 × 10^−7.
- [supported] The piecewise-polynomial baseline has error ≈ 10^−6 and cost greater than 1.08 × 10^8 (Q × T).
- [supported] A classically tractable kickmix circuit costs 4,152 T gates × 100 qubits.
- [supported] The final Lean-verified circuit costs 3,698 T gates × 100 qubits.
- [supported] Lifting the gate restriction cuts another 11% from the intermediate solution, yielding over 290× reduction versus the ba
- [supported] Reproduction requires the frozen problem specification, the Lean library, the matching baseline and metric, and replayin
- [supported] Large-scale autonomous discovery used Gemini 4 Carbon with task-specific team organization.
- [supported] Better verified circuits lower the modeled resource requirement for future hardware.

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
