# Erdős 1052 — experimental program

**Date:** 2026-12-07
**Problem:** Are there only finitely many unitary perfect numbers? (Erdős #1052)
**Current route:** prove a uniform bound on `a = v₂(n)` (left-to-solve target
`Erdos1052.erdos_1052.R3.H2`), combine with Subbarao–Warren finiteness at
fixed `a`.

**State of the proof.** The fixed-width part is bounded through width 8.
Width 9 is partially excluded. The remaining open frontier is:

- the `K = 3` boundary shapes in
  `erdos1052-boundary-three-layer-saturation-new.md` (one-layer exponents
  with one repeated base; the coupled system (13)–(16) with two repeated
  bases);
- the remaining width-9 fixed-set topologies;
- unrestricted/growing width and growing transfer;
- the remaining compatible equal-cost classes in the two-tail argument
  (`erdos1052-two-prime-tail-equality-tie-new.md`).

The experiments below are ordered by expected value per unit of work. Each
has a falsifier: a result that would force a change of strategy, not just a
missing lemma.

---

## Portfolio at a glance

| # | Experiment | Bottleneck attacked | Payoff | Cost | Risk |
|---|---|---|---|---|---|
| 1 | **K3-Close** — exact closure of boundary width 3 | K=3 frontier | High | 1–2 wks | Medium |
| 2 | **W9-SAT** — finite constraint closure at width 9 | width-9 gap | High | 1–2 wks | Medium |
| 3 | **W8-Audit** — independent replay of width ≤ 8 | trust in the base case | High | 3–5 days | Low |
| 4 | **UPN-ILP** — exact sixth-solution search, `a ≤ 30` | direct discovery | Very high | 2–4 wks | High |
| 5 | **EXCHANGE** — local moves and parameterized families | construction/discovery | Very high | 1–2 wks | High |
| 6 | **ONE-REPEAT** — classify the one-repeated-base fibre | low-mass structure | Medium-high | 1–2 wks | Medium |
| 7 | **TWO-TAIL** — remaining equal-cost classes | two-tail lemma | Medium | 1 wk | Medium |
| 8 | **CORE-ABLATE** — minimal unsatisfiable core of the constraints | strategy test | High (meta) | 1–2 wks | Medium |
| 9 | **CYCLO-DIOPH** — solve the K=3 exponential equations | K=3 core | High | 1–2 wks | Low-medium |
| 10 | **LEAN-CORE** — formalize the per-column and K=3 lemmas | durability | Medium | 3–6 wks | Low |

**If only three can run:** 1, 3, and 4. They cover the immediate frontier,
the soundness of the existing base, and the only experiment that can produce
a genuinely new mathematical object.

---

## Tier 1 — close the frontier

### E1. K3-Close: exact closure of boundary width three

**Question.** Are there any unitary perfect numbers with
`K = |R| + |T| = 3` beyond the known examples?

**Why now.** The boundary-three note reduces the problem to two concrete
shapes and explicitly leaves them open. Closing `K = 3` is the next step in
the boundary induction and is small enough to finish.

**Method.**

1. **`(|R|,|T|) = (1,2)` shapes.** One repeated base `p^e`, one-layer
   exponents `f = 2^s` or `f = L` odd prime. Enumerate `p^e` up to a
   declared bound; compute the primitive layers of `p^e + 1`; for each
   eligible `f` use equations (18)/(19):
   - `q^{2^s} + 1 = 2 p^A`,
   - `q + 1 = 2^c`, `(q^L + 1)/(q + 1) = p^A`.
   Test exact primality and prime-power conditions; use modular filters to
   push the bound. A survivor must still satisfy the full support and
   abundance identities.
2. **`(|R|,|T|) = (2,1)` shape.** Encode the coupled system (13)–(16) in
   CP-SAT: integer variables for the exponents and transfer multiplicities,
   linear valuation equations at the fixed bases, and the closure
   inequality. Enumerate the two bases in a bounded box; for each SAT model,
   rebuild the local number and test whether it glues to a global solution.
3. **Unbounded tail.** For the surviving exponent shapes, look for a
   parameterized family. If the equations reduce to a known Diophantine
   problem, hand the core to E9.

**Deliverable.** `k3-candidates.json` with every survivor, a written
exclusion for the bounded range, and a proof or a precise conjecture for the
unbounded tail.

**Falsifier.** A survivor that passes all local checks and closes globally
is a sixth unitary perfect number — stop the case analysis and rebuild around
it.

**Effort.** 1–2 weeks for the bounded range; the unbounded tail may need E9.

---

### E2. W9-SAT: finite constraint closure at width nine

**Question.** Are the remaining width-9 fixed-set topologies realizable?

**Why now.** Width 8 is closed; width 9 is the first unbounded-width case.
The width-9 note already reduces it to exactly five fixed rows and four
growing rows, with a finite list of topologies. This is a natural SAT/CP
target.

**Method.**

- For each topology, fix the five constant rows `S` and their successor
  factorizations.
- Encode the closed-set identity `A_S D_S = 2^{C_S}` as linear equations in
  the prime valuations at the bases in `S`, with the receiving capacities
  `e_r - supply_S(r)`, the least-base bound, and the closure of `S`.
- Since `S` and its successors are fixed, the only unknowns are the incoming
  transfer multiplicities and the exponents; this is integer linear
  arithmetic, not nonlinear search.
- Enumerate topologies up to isomorphism; run CP-SAT on each. Emit UNSAT
  certificates where possible.

**Deliverable.** A coverage matrix over all width-9 topologies, UNSAT
certificates, and any SAT model.

**Falsifier.** A SAT model that survives the full global closure becomes the
new frontier case. An UNSAT for all topologies closes width 9 and moves the
boundary to width 10.

**Effort.** 1–2 weeks, mostly encoding and certifying the topology list.

---

### E3. W8-Audit: independent replay of width ≤ 8

**Question.** Is the width-8 exclusion complete and correct?

**Why now.** The entire fixed-width base rests on a long prose case analysis.
A missed topology or an inequality used outside its range would invalidate
the strongest existing result. Independent replay is cheap relative to the
risk.

**Method.**

- Implement the raw identities from scratch in a small exact-arithmetic
  library, not from the prose.
- Enumerate all residual-row topologies with at most 8 rows, and all
  fixed/growing splits.
- For each claimed exclusion, check the exact hypothesis numerically (and
  symbolically where the claim is an inequality).
- Use a SAT/CP solver to verify that the case split covers every topology.
- Fuzz the boundary inequalities with random parameter values near equality,
  looking for a counterexample to a lemma.

**Deliverable.** An audit report: coverage matrix, list of verified lemmas,
any gap.

**Falsifier.** A concrete topology or parameter value that violates a claimed
exclusion. That gap becomes the top-priority repair and may reopen the width
argument.

**Effort.** 3–5 days.

---

## Tier 2 — search for a sixth solution

### E4. UPN-ILP: exact search for `a ≤ 30`

**Question.** Is there a sixth unitary perfect number with binary exponent at
most 30?

**Why now.** The known five have `a = 1, 2, 1, 6, 18`. The ILP formulation is
already built and validated at `B = 50, a = 1` (it recovers 6 and 90). A
systematic run beyond `a = 18` is the most direct discovery experiment
available.

**Method.**

- Start from `erdos1052-lattice-ilp/B50_a1.lp` and its generator.
- For each `a`, generate candidate prime powers by closure rather than a
  fixed box: start from the seed primes of `2^a + 1`, close under
  `q | p^e + 1`, and add the repeated-base capacity rows.
- Solve the binary ILP with CP-SAT or SCIP; add the exact product identity as
  a final filter (valuation equality is sufficient under closure).
- Report the candidate bound `B(a)` explicitly. A run within a fixed `B` is
  a bounded search, not an exhaustion of all supports; state that clearly.
- Validate the harness by rediscovering the five known solutions.

**Deliverable.** `upn-search-a19-30.json`, a per-`a` report (solution found /
no solution within `B(a)`), and the generator.

**Falsifier.** A new solution is a landmark and immediately changes the
experimental landscape. No solution is evidence, not proof, for finiteness.

**Effort.** 2–4 weeks; compute-heavy but embarrassingly parallel across `a`.

---

### E5. EXCHANGE: local moves, exchanges, and parameterized families

**Question.** Are the five known solutions isolated, or can an
abundance-preserving exchange generate new ones — possibly an infinite
family?

**Why now.** The known solution set is small enough to study its local
neighbourhood exactly. A single exchange family would settle the problem
negatively; even a negative result sharpens the rigidity picture.

**Method.**

- Define the exact abundance `A(n) = σ*(n)/n` of a block.
- Enumerate `k`-row exchanges (`k ≤ 4`) among the five known solutions and
  their closures: replace a block `X` by a block `Y` with
  `A(Y) = A(X)` and compatible valuations, then solve the remaining binary
  row.
- Search for parameterized exchanges, e.g. families of prime powers
  `(p_i^{e_i})` whose abundance product is constant.
- Run a stochastic local search over supports for `a ≥ 19`, scoring
  `|log(A(n)/2)|`, repairing candidates by closure. Use the exact arithmetic
  harness to filter.

**Deliverable.** An exchange graph of the known solutions, any new
candidates, and a local-isolation statement.

**Falsifier.** A parameterized exchange family producing infinitely many
unitary perfect numbers solves Erdős 1052 in the negative. A sixth isolated
solution is a major discovery.

**Effort.** 1–2 weeks for the exchange enumeration; the stochastic search can
run in the background.

---

### E6. ONE-REPEAT: classify the one-repeated-base fibre

**Question.** Which unitary perfect numbers have at most one repeated odd
base?

**Why now.** The low-mass replacement note proves that any nontrivial integer
with dyadic unitary abundance and at most one repeated odd base has abundance
exactly 2. The classification of that fibre is a clean sub-theorem and a
direct test of the replacement machinery.

**Method.**

- Use the abundance-2 theorem to restrict to a sole repeated base `r^e`.
- Enumerate `r, e` using the low-mass bounds (`G(W) < 82/75`, support tests).
- For each case, apply the deterministic squarefree replacement; if the
  closure is collision-free, the replacement theorem excludes it.
- For the surviving collisions, solve the exact valuation system.

**Deliverable.** A theorem of the form “the only unitary perfect numbers with
at most one repeated odd base are 90 and Wall's fifth” (or a counterexample).

**Falsifier.** A new one-repeat solution is a sixth unitary perfect number.

**Effort.** 1–2 weeks.

---

## Tier 3 — test the strategy

### E7. TWO-TAIL: the remaining equal-cost classes

**Question.** Are the remaining compatible equal-cost two-tail states
impossible?

**Why now.** The two-tail note improves the event-density bound in several
residue classes but leaves two compatible classes. Closing them would
complete the two-tail irrationality route.

**Method.**

- Use the exact recurrences `q' = 2^u q - 1` and the tied-cost congruences
  (5)–(8).
- Search for equality states up to a large height; prune with modular
  arithmetic in the surviving residue classes.
- Apply LLL/PSLQ to the residual linear form
  `D = 2^e q_1 q_2 - J 2^T`; look for a persistent family or a gap.
- If a family appears, test whether it can be completed to a unitary perfect
  number.

**Deliverable.** An exclusion of the remaining classes, or an explicit
persistent family.

**Falsifier.** A persistent family would refute the two-tail irrationality
lemma and force a revision of that route.

**Effort.** 1 week.

---

### E8. CORE-ABLATE: minimal unsatisfiable core of the constraint system

**Question.** Which necessary conditions actually force a uniform bound on
`a`?

**Why now.** The proof uses dozens of constraints, and the abstract
feasibility construction shows the single-prime constraints cannot bound
`a`. A systematic ablation tells us whether the current toolkit can ever
succeed, and where the essential new ingredient must come from.

**Method.**

- Build a hierarchy of constraint sets:
  1. single-prime production at a primitive seed (the known SAT model);
  2. add production rows at all support primes;
  3. add successor closure and support membership;
  4. add primitive-layer and Zsigmondy constraints;
  5. add the fixed-width/terminal-count bounds used in the proof.
- For each prime `a` and each level, ask an SMT solver for a model.
- Find the first level that becomes UNSAT; extract a minimal unsatisfiable
  core over the added constraints.
- Use the core to state a candidate lemma and test it on the known examples.

**Deliverable.** An ablation matrix (`a` × constraint level), the minimal
core, and a candidate new lemma.

**Falsifier.** If every level below the full system is SAT for unbounded `a`,
then no combination of the currently used constraints can prove a uniform
bound; the strategy must add a genuinely new global input.

**Effort.** 1–2 weeks; conceptually the highest-leverage meta-experiment.

---

### E9. CYCLO-DIOPH: solve the K=3 exponential equations

**Question.** What are the odd-prime solutions of
`q^{2^s} + 1 = 2 p^A` and `(q^L + 1)/(q + 1) = p^A`?

**Why now.** These are the exact equations left by the `(1,2)` shape of K=3.
They are classical exponential Diophantine equations and may be solvable
with known results plus a finite computation.

**Method.**

- For `q^{2^s} + 1 = 2 p^A`, use the factorization of Fermat-like numbers,
  primitive divisors, and known results on perfect powers.
- For `(q^L + 1)/(q + 1) = p^A` with `L` odd prime, use Zsigmondy, the theory
  of perfect powers in Lucas sequences, and the Bilu–Hanrot–Voutier
  machinery.
- Compute small cases exactly with SymPy/PARI; use the literature for the
  general tail.
- Record every solution with its `(q, f, p, A)` data and feed it to E1.

**Deliverable.** A classification table and a proof for the unbounded range.

**Falsifier.** A large family of solutions would reopen the K=3 one-layer
case; a finite list closes it.

**Effort.** 1–2 weeks; low-medium risk.

---

## Tier 4 — durable formalization

### E10. LEAN-CORE: formalize the per-column and K=3 lemmas

**Question.** Can the cleanest new lemmas be machine-checked?

**Why now.** The per-column lemma (lifted primitive prime forces a new
repeated prime) and the K=3 one-repeat exponent bound are small, reusable,
and close to the existing Lean skeleton. Formalizing them catches hidden
assumptions and produces a submission-ready artifact.

**Method.**

- Define `σ*` via `Nat.factorization` as in
  `erdos1052-lattice-ilp/Erdos1052Skeleton.lean`.
- Prove Lemma 2.1 of the per-column note: for a primitive prime `r` of
  `p^e + 1`, `e_r = s_r + A_r + Pay(r) ≥ 2` when `A_r ≥ 2`.
- Prove the one-repeat K=3 exponent bound from the boundary note.
- Use Lean 4.33.1 and the pinned Mathlib; keep statements existential to
  avoid closed-form bounds.
- Audit axioms; no `sorry`.

**Deliverable.** A Lean file with the per-column lemma and the K=3 bound,
standard axioms only.

**Falsifier.** A failed formalization exposes a hidden hypothesis in the
prose; fix the statement before building on it.

**Effort.** 3–6 weeks.

---

## Sequencing

**Days 1–3 (infrastructure + audit).**
Build the shared exact-arithmetic harness and certificate schema. Start E3
on a small subset to validate it. Begin E1’s `(1,2)` enumeration at
`p^e ≤ 10^7`.

**Week 1.**
E1 (K=3), E3 (width-8 audit), E9 (cyclotomic equations) in parallel.
E8 design the constraint hierarchy.

**Week 2.**
E2 (width 9), E6 (one-repeat), E7 (two-tail). E4 starts generating ILP
instances for `a = 19..24`.

**Weeks 3–4.**
E4 full run, E5 exchange search, E8 ablation matrix. E10 begins the Lean
API and the per-column lemma.

**Background jobs.** E4 and E5 are embarrassingly parallel and can run on
spare cores. E10 is long-running and should not block the others.

---

## Shared infrastructure

A single `experiments/` package, independent of the prose:

- `upn.py` — exact `σ*`, abundance, support closure, valuation rows,
  reconstruction from a support.
- `certificate.py` — JSON schema for a claimed exclusion: hypotheses,
  bounds, solver version, hash of inputs, result.
- `topologies.py` — canonical enumeration of residual-row topologies up to
  isomorphism.
- `solvers/` — CP-SAT encoders for K=3, width 9, and the ILP; a thin
  exact-arithmetic checker that validates every SAT model.
- `reports/` — generated tables and coverage matrices.

Every experiment must emit a certificate that a second script can replay
without trusting the solver. A SAT model is a candidate, never a proof of a
unitary perfect number.

---

## Guardrails

1. **Local ≠ global.** A configuration satisfying the local equations is not
   a unitary perfect number. Every survivor must be reconstructed and checked
   with exact integer arithmetic (`σ*(n) = 2n`).
2. **Bounded ≠ exhaustive.** Any search with a prime-power cutoff must state
   the cutoff and the residual gap. Do not report “no solution” as
   “exhausted” unless the bound is justified.
3. **Prose lemmas need proofs.** A numerical check of an inequality at
   sampled points is evidence, not a proof, unless the inequality is monotone
   or the range is finite and enumerated.
4. **Record negative results.** A failed route (e.g., a countermodel showing
   the current constraints cannot bound `a`) is as valuable as a successful
   exclusion; write it down with the exact hypotheses it refutes.
5. **One artifact per experiment.** No result lives only in a chat log.

---

## Decision tree

- **E1 or E2 closes K=3 / width 9.** Move the boundary induction to the next
  width; look for a uniform absorption argument rather than repeating the
  case analysis forever.
- **E3 finds a gap in width 8.** Repair it first; everything downstream
  depends on it.
- **E4 or E5 finds a new unitary perfect number.** Rebuild the experimental
  baseline around six examples; check whether the new example violates any
  claimed exclusion and turn the violation into a lemma.
- **E5 finds an infinite family.** The answer to Erdős 1052 is “no” (there
  are infinitely many); the uniform-bound route is dead.
- **E8 shows the current constraints cannot bound `a`.** Stop adding case
  lemmas; search for a new analytic input (a gap theorem, a transcendence
  bound, or a global closure identity not yet used).
- **E9 classifies the cyclotomic equations.** Feed the result into E1 and
  formalize the finite list.

---

## First concrete step

Write `experiments/upn.py` and `experiments/certificate.py`, then rerun the
`B = 50, a = 1` ILP case to confirm the harness recovers exactly 6 and 90.
That single check validates the arithmetic, the closure, and the certificate
format before any of the ten experiments commits compute.
