# Verified Erdős 1052 research artifacts — December 2026

This folder is a **read-only research archive** for other agents working on
`Erdos1052.erdos_1052 : {n | IsUnitaryPerfect n}.Finite`. It is NOT a
submission: LTS PRs must add exactly one file under `proofs/`, `reductions/` or
`statements/`. Copy individual lemmas (with their credit lines) into your own
proof file if useful — LTS proofs are not an importable package.

## What is here

- 50 standalone Lean 4 files, each kernel-checked with
  `lake env lean <file>` from a formal-conjectures checkout, with axiom receipts
  `[propext, Classical.choice, Quot.sound]` (no `sorry`, no extra axioms).
- `VERIFICATION.md` — table of every theorem/file, the exact verification
  command, and the precise remaining obstruction.
- `README.md` — full narrative of the results.
- `notes/` — the paper arguments and status notes behind the formalization.
- `axioms.log` — the original axiom receipt for `ThreePrimeReciprocal.lean`.

## Headline results (all kernel-checked)

- `Glue.lean`: `power_of_two_exact_three_impossible` — no unitary perfect number
  has binary exponent `2^s ≥ 16` with a seed quotient of at most 3 distinct
  primes.
- `GlueGeneral.lean`: `growth_restriction_of_unitary_perfect` —
  `log a > (54/125)·2^s − 1` for every `16 | a` class (`a ≥ 48`) in the
  exact-three branch.
- `GrowthChain.lean`, `GeneralChain.lean`, `GeneralChainK2.lean`: the same
  restriction for `8 | a` and all even `a ≥ 48`.
- `UniformEquivalence.lean`: `root_iff_uniform_exponent`,
  `root_iff_uniform_omega`, `uniform_exponent_iff_uniform_omega`.
- `EquivalenceSummary.lean`: `all_bounds_equivalent` (root ⇔ uniform `v₂(n)` ⇔
  uniform `ω(n)` ⇔ uniform largest prime ⇔ effective frontier leaf).
- `SharpEquivalence.lean`, `GotoBound.lean`, `OmegaGrowth.lean`,
  `OmegaUpperBound.lean`, `OmegaUnbounded.lean`: explicit Goto constants and
  bounds on `ω(n)` vs size.
- `FrontierEquivalence.lean`, `FrontierLeafCloses.lean`, `LeafAbundance*.lean`,
  `LeafAuxiliary.lean`: the frontier leaf `...R1.H2.R2.H4` is equivalent to the
  root; all of its auxiliary hypotheses are automatic or free case splits.
- `ReciprocalProduct.lean`, `BudgetIdentity.lean`, `ProductBound.lean`,
  `SeedValuation.lean`, `SeedGeneral.lean`, `V2Budget*.lean`,
  `ComplementBound.lean`, `Abundance*.lean`, `CardBound.lean`, `SeedSize.lean`,
  `BoundedExponent.lean`, `UniformOmega.lean`, `OddPrimeLower*.lean`,
  `TwoPartBound.lean`, `OddPartGrowth.lean`: the verified lemma library used
  above (product identities, v₂ budget, seed congruences, abundance and
  complement bounds, finiteness of bounded-exponent classes).

## Exactly what remains open

The single frontier leaf `...R1.H2.R2.H4` (a uniform bound on
`padicValNat 2 n`, equivalent to `R48.H2`'s uniform bound on `ω(n)`) is
equivalent to the root. Proving it is an open research problem. Bounded
exponents, all even `a ≥ 48` classes and the exact-three branch are covered by
the verified results above; the growing-support branch (`ω(u) ≥ 4`) is the
remaining source of unbounded exponents. Do not redo these reductions — read
`VERIFICATION.md` first.

## Verification command

```sh
cd open-math-agents/.oma/formal-conjectures
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /path/to/research/erdos1052-verified-dec2026/<file>.lean
```
