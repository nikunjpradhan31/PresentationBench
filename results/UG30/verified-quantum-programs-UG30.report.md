# Evaluation Report — verified-quantum-programs-UG30

- paper_id: verified-quantum-programs
- profile_id: UG30
- git_sha: 40178f7 | timestamp: 2026-12-07T03:56:30.533935Z
- model: glm-5.3-flash | reference_hash: 56daa0f55546
- reference_status: verified | reviewer: verification_agent/40178f7

## Scientific scorecard

| Metric | Value |
|---|---|
| IWCC (importance-weighted claim coverage) | 0.760 |
| Essential claim recall | 0.700 |
| Unweighted required coverage | 0.737 |
| EG (evidence grounding, gated) | 0.522 |
| SF (scientific faithfulness) | 1.000 |
| Critical errors | 0 |
| Depth fit | 0.973 |
| PK (prerequisite coverage) | 1.000 |
| CR (content relevance) | 1.000 |
| LA (language accessibility) | 1.000 |
| Audience adaptation | 0.993 |
| Budget compliance | 1.000 |
| Weighted claim efficiency (w/slide) | 1.738 |
| Redundancy ratio (5-gram overlap) | 0.005 |
| Information density | 0.486 |
| Words / slide | 58.286 |
| Prerequisite ordering | 0.719 |
| Narrative flow | 1.000 |
| Visual quality | 1.000 |
| CA (comprehension answerability) | 0.625 |
| CA delta (deck - prior) | 0.375 |

- required claims: 19 | evidence claims: 9 | assertions: 23
- slides: 21 (max 25)
- target w/s: 120.0 | word_count: 1224.0

## Claim diagnostics

- C01: verdict=complete score=1.0 depth=1 slides=[3, 7, 13, 14] critical=False
  - missing: Formal proof as the alternative is present on slide 7
- C02: verdict=partial score=0.5 depth=1 slides=[7, 13, 14] critical=False
  - missing: Comparison to LLM progress in math/classical algorithms, Attribution that concurrent formalization work targeted known algorithms
- C03: verdict=partial score=0.5 depth=1 slides=[6, 8, 17] critical=False
  - missing: Quantum Hoare logic (QHL) as the library's foundation
- C04: verdict=partial score=0.5 depth=1 slides=[8, 10, 11] critical=False
  - missing: Gemini 4 Carbon models, Lean Comparator independent verifier, 'sorry' placeholder mechanism
- C05: verdict=partial score=0.5 depth=1 slides=[5, 9] critical=False
  - missing: Total Hoare triple / weakest-precondition formalism, Expected and worst-case cost bounds across branches and loops
- C06: verdict=complete score=1.0 depth=1 slides=[5] critical=False
  - missing: Toffoli = 4T convention and 2D surface-code lattice-surgery modeling assumptions not shown, but these are qualification-level details within the allowed depth
- C07: verdict=complete score=1.0 depth=2 slides=[16] critical=False
  - missing: m,k≥2 regime conditions and powers-of-two evaluation grid not shown, but slide's 'largest reported speedup' framing preserves meaning
- C08: verdict=complete score=1.0 depth=2 slides=[15] critical=False
  - missing: 3,698 T gates on 100 qubits decomposition and baseline lower-bound caveat not shown; secondary to the core proposition
- C09: verdict=complete score=1.0 depth=2 slides=[17] critical=False
  - missing: 4,338 (vs 5,650) logical qubit counts and averaging convention not shown; the core reduction comparison is fully represented
- C10: verdict=complete score=1.0 depth=2 slides=[17] critical=False
  - missing: Refined-baseline qualification (tighter QSP bound, Ref. 59) not shown; core numbers match
- C11: verdict=complete score=1.0 depth=2 slides=[17] critical=False
  - missing: 333 vs 481 qubit counts and fixed-DFTHC caveat not shown; core reduction comparison matches
- C12: verdict=partial score=0.5 depth=1 slides=[18, 19] critical=False
  - missing: Pauli-exclusion real-space mechanism and its gain decomposition, 12.8× walk-step and 10% T-gate-per-step figures, 42-qubit momentum register
- C13: verdict=partial score=0.5 depth=1 slides=[18] critical=False
  - missing: Piecewise Bernstein-polynomial 1/r via comparisons/table lookup, Nuclear charges assigned via Boolean logic on uniform superposition, Routing cost figures
- C14: verdict=missing score=0.0 depth=0 slides=[] critical=False
  - missing: One-hot register mechanism, >95% share of T-gate saving, Relation to prior one-hot results
- C15: verdict=partial score=0.5 depth=1 slides=[12, 19] critical=False
  - missing: 61% within-team share, 15% wiki and 24% conference shares, Cross-team range 13–63%
- C16: verdict=complete score=1.0 depth=1 slides=[8, 11] critical=False
  - missing: Sandbox replay mechanics and allowed-axioms list (propext, Quot.sound, Classical.choice) not shown; consistent with depth range
- C17: verdict=complete score=1.0 depth=1 slides=[20] critical=False
  - missing: Explicit 'orders of magnitude' framing and teraquop/FASQ anchor points not shown, but qualitative message is present
- C18: verdict=partial score=0.5 depth=1 slides=[8, 9, 11] critical=False
  - missing: Non-BO spec requiring correctness on unphysical states, Fixed DFTHC factorization excluding representation advances
- C19: verdict=complete score=1.0 depth=1 slides=[8, 12, 21] critical=False
  - missing: 'Researchers interpret verified solutions' aspect only lightly implied by takeaaway framing

## Evidence diagnostics

- C07: P=1.0 R=1.0 A=0.0 I=1.0 -> e=0.00 slides=[16]
- C08: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[15]
- C09: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C10: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C11: P=1.0 R=1.0 A=1.0 I=1.0 -> e=1.00 slides=[17]
- C12: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C13: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[18]
- C14: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[]
- C15: P=0.0 R=0.0 A=0.0 I=0.0 -> e=0.00 slides=[12, 19]

## Faithfulness diagnostics

- [supported] Large quantum programs overwhelm direct classical simulation, motivating precise tasks with checked proofs.
- [supported] Useful quantum simulations can need more resources than current machines have.
- [supported] A classical computer cannot directly simulate every large quantum program.
- [supported] The authors looked for a way to judge new quantum programs before suitable hardware exists.
- [supported] A resource estimate can count memory and selected gates without executing the program.
- [supported] The paper multiplies logical qubits by the count of T gates as the cost measure for four tasks.
- [supported] A checked proof can cover cases that are too large to simulate.
- [supported] Formal proof checking covers every input in the stated specification, while numerical tests only cover classically simul
- [supported] An accepted improvement must do the requested job with a lower proven cost, with candidates accepted only if the indepen
- [supported] The task has two parts: correctness (approximating the requested physical evolution closely enough) and cost (quantum me
- [supported] A candidate that uses fewer resources still has to meet the accuracy requirement.
- [supported] The agent submits the program, a proof, and a cost bound; the lower cost bound matters only after independent verificati
- [supported] The separate checker uses a frozen version of the task to confirm definitions and proof rules remain intact, reducing ri
- [supported] Teams share verified solutions, proof steps, and dead ends via a shared wiki and online conferences; only verified submi
- [supported] One task computes the inverse sine function across allowed inputs; agents first explored a classically testable family a
- [supported] For 25-bit input inverse sine on [−1, 1], the published piecewise-polynomial method (error about 10^−6) costs more than 
- [supported] The verified inverse-sine design uses over 290 times less of the modeled resource while meeting a tighter error bound.
- [supported] For large lists, the largest reported speedup over the strongest published protocol tested is 1.22× for finding one mark
- [supported] The best round-count gains occur in different settings; the speedups measure rounds, not seconds.
- [supported] Verified circuit costs versus task-specific baselines (logical qubits × T gates): fusion stopping power 5.42 × 10^15 → 4
- [supported] In the molecular dynamics example, the published method moves two particles' coordinates to designated spots and back, w
- [supported] In the fusion simulation example, spare workspace usage dropped from 288 qubits (initial shared idea) to 231 (after wiki
- [supported] The proofs establish correctness under formal rules; reported costs count logical resources; the scientific circuits sti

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
