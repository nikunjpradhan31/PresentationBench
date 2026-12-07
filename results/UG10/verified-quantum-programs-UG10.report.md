# Evaluation Report — verified-quantum-programs-UG10

- paper_id: verified-quantum-programs
- profile_id: UG10
- git_sha: 40178f7 | timestamp: 2026-12-07T03:55:28.121492Z
- model: glm-5.3-flash | reference_hash: 56daa0f55546
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.365 |
| Essential claim recall | 0.200 |
| Unweighted required coverage | 0.316 |
| EG (evidence grounding, gated) | 0.522 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 1.000 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 1.000 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.750 |
| Redundancy ratio (5-gram overlap) | 0.007 |
| Information density | 0.399 |
| Words / slide | 59.800 |
| Prerequisite ordering | 0.778 |
| Narrative flow | 0.800 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.375 |
| CA delta (deck - prior) | 0.125 |

- required claims: 19 | evidence claims: 9 | assertions: 27
- slides: 10 (max 10)
- target w/s: 150.0 | word_count: 598.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[2, 6] critical=False
- C02: verdict=partial score=0.5 depth=1 slides=[6] critical=False
  - missing: lag relative to math/classical algorithms, prior LLM formalization scope = known algorithms
- C03: verdict=partial score=0.5 depth=1 slides=[4, 7, 9] critical=False
  - missing: QHL-based library, multi-agent workflow framing details, new proofs across asymptotic and simulation regimes
- C04: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: sorry placeholders in spec, kernel error-feedback iteration, Lean Comparator, Gemini 4 Carbon models
- C05: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Hoare triples / weakest precondition formalism, expected and worst-case resource bounds
- C06: verdict=missing score=0.0 depth=0 slides=[5] critical=False
  - missing: Toffoli = 4 T gates, lattice surgery / surface-code model, factory assumptions
- C07: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: Grover search results, 1.22× and 2.57× reductions
- C08: verdict=complete score=1.0 depth=2 slides=[8] critical=False
  - missing: 3,698 T gates on 100 qubits
- C09: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 4,338 logical qubits, baseline qubit count and averaging details
- C10: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 6,033 logical qubits, explicit C23H20N3O / ε=10^-2 framing
- C11: verdict=partial score=0.5 depth=1 slides=[9] critical=False
  - missing: 333 vs 481 logical qubits, Δ=0.1 Ha / RMSE ≤ 1 mHa spec details
- C12: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all stopping-power mechanism details
- C13: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: all three non-BO walk-step changes
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: one-hot encoding attribution
- C15: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: idea-source attribution percentages
- C16: verdict=partial score=0.5 depth=1 slides=[7] critical=False
  - missing: gaming threat model, sandbox replay against frozen spec, allowed axioms
- C17: verdict=partial score=0.5 depth=1 slides=[10] critical=False
  - missing: orders-of-magnitude quantification, teraquop/FASQ regime framing
- C18: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: specification scope limits and their consequences
- C19: verdict=missing score=0.0 depth=0 slides=[7] critical=False
  - missing: reallocation narrative: spec-prep, independent teams building on shared work, interpretation

## Evidence diagnostics

- C07: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[8]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[9]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]

## Faithfulness diagnostics

- [supported] A quantum computer could help model difficult physical systems.
- [supported] Useful simulations can need more resources than current machines have.
- [supported] A classical computer cannot directly simulate every large quantum program.
- [supported] The authors looked for a way to judge new programs before such hardware exists.
- [supported] A qubit is a unit of quantum information.
- [supported] A quantum gate changes the state of one or more qubits.
- [supported] A resource estimate can count memory and selected gates without executing the program.
- [supported] A specification states what inputs and outputs are allowed.
- [supported] A proof shows that a program follows the specification.
- [supported] Lean is software that mechanically checks these proofs.
- [supported] A checked proof can cover cases that are too large to simulate.
- [supported] The paper multiplies logical qubits by the count of T gates for four tasks.
- [supported] The product of logical qubits and T gate count favors programs that reduce either resource.
- [supported] Numerical tests only cover cases a classical computer can simulate, while a formal proof covers every input in the speci
- [supported] The paper uses proof checking to search beyond the scale of direct tests.
- [supported] In the workflow, researchers define correct behavior and how to count program cost; agents generate candidate programs a
- [supported] An accepted improvement must do the requested job with a lower proven cost.
- [supported] For inverse sine on 25-bit input on [−1, 1], the published piecewise-polynomial method (error about 10^−6) costs more th
- [supported] For inverse sine on 25-bit input on [−1, 1], the verified circuit (error at most 1.25 × 10^−7) costs about 370,000 in lo
- [supported] The verified inverse-sine design uses over 290 times less of the modeled resource while meeting a tighter error bound th
- [supported] For fusion stopping power, the verified circuit reduces cost from 5.42 × 10^15 to 4.59 × 10^14 (11.8×) in logical qubits
- [supported] For light-driven molecular dynamics, the verified circuit reduces cost from 4.98 × 10^15 to 6.06 × 10^14 (8.22×) versus 
- [supported] For cytochrome P450 energy estimation, the verified circuit reduces cost from 1.09 × 10^12 to 4.37 × 10^11 (2.49×) versu
- [supported] Each reported reduction compares two circuits for one modeled task under its specified error target.
- [supported] The proofs establish correctness under formal rules.
- [supported] The reported costs count logical resources.
- [supported] The scientific circuits still exceed projected early hardware capacity.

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
