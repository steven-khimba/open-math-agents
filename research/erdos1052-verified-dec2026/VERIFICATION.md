# Erdős 1052 — verified Lean artifacts, 19–20 December 2026

Goal: `Erdos1052.erdos_1052 : {n | Erdos1052.IsUnitaryPerfect n}.Finite`.

All files in this directory are standalone Lean 4 files verified with

```sh
PATH="$HOME/.elan/bin:$PATH" lake env lean <file>     # from open-math-agents/.oma/formal-conjectures
```

Each reported `depends on axioms: [propext, Classical.choice, Quot.sound]` —
no `sorry`, no extra axioms. Imports: `Mathlib`,
`FormalConjectures.ErdosProblems.«1052»`, and (where needed)
`OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1`.

## Verified results (kernel-accepted)

| File | Main theorem(s) | What it proves |
|---|---|---|
| `ThreePrimeReciprocal.lean` | `Erdos1052ThreePrime.*` | rank-compressed harmonic/reciprocal bounds, `(1+log t)/(2t) < 93/500` |
| `SeedIndexLayer.lean` | `seed_index_layer` | injective progression index `j` with `(2·2^s)(j p+1) ≤ p` for seed primes (`a=2^s`) |
| `SeedCardBound.lean` | `seed_card_le_pow_two` | at most `2^s` seed primes |
| `ComplementBound.lean` | `two_odd_primes_product_le`, `three_odd_primes_complement_le` | complement product `≤ 8/5`, `≤ (8/5)(1+1/B)` |
| `SeedAbundance.lean` | `seed_abundance_of_complement` | `93/500 < ∑_{p∈S} 1/p` from complement `≤ 8/5` |
| `AbundanceCorrected.lean` | `seed_abundance_of_complement_corrected`, `odd_product_lower_bound` | abundance with exact product `2 − 2^{1−a}` |
| `Abundance216.lean` | `seed_abundance_216` | `27/125 = 0.216 < ∑_{p∈S} 1/p` for `a≥48`, `B≥1023` |
| `Abundance216B511.lean` | `seed_abundance_216_B511` | same for `B≥511` |
| `V2Budget.lean` | `exists_large_X_of_v2_budget` | v₂ budget forces `X_q ≥ 31` |
| `V2Budget1023.lean` | `exists_large_X_of_v2_budget_1023` | forces `X_q ≥ 1023` for `a≥48` |
| `V2Budget511.lean` | `exists_large_X_of_v2_budget_511` | forces `X_q ≥ 511` for `a≥48`, `2\|S\|<a+1` |
| `BudgetIdentity.lean` | `unitary_v2_budget` | `∑_{odd p} v₂(1+p^{v_p(n)}) = v₂(n)+1` for unitary perfect n |
| `ReciprocalProduct.lean` | `unitary_reciprocal_product`, `unitary_odd_reciprocal_product`, `unitary_reciprocal_sum_ge_log_two` | exact rational unitary product identities |
| `ProductBound.lean` | `unitary_odd_product_lower_bound` | corrected product bound `2 − 2^{1−a}` from `IsUnitaryPerfect` |
| `SeedValuation.lean` | `valuation_one_of_mod_four`, `seed_valuations_eq_one`, `mod_four_eq_one_of_pow_two_dvd_pred` | `f_p = 1` on seed primes |
| `SeedSize.lean` | `seed_card_bound`, `prime_ge_33_of_pow_dvd_pred` | `5\|S\| < a+1`, `p ≥ 33` |
| `SeedGeneral.lean` | `seed_index_layer_general`, `pow_two_dvd_pred_general` | index layer for `a = 2^s·m`, any odd `m` |
| `CardBound.lean` | `card_complement_le_three`, `seed_complement_union` | `\|T\| ≤ 3`, `S∪T = U` |
| `GeneralizedBounds.lean` | `seed_card_bound_general`, `exponent_growth_restriction_general` | smaller `t` classes |
| `GrowthRestriction.lean` | `exponent_growth_restriction` | `log a > (54/125)t − 1` |
| `GrowthChain.lean` | `growth_chain` | chained restriction for `16\|a` |
| `GeneralChain.lean` | `growth_chain_k4`, `exists_large_X_of_v2_budget_k4` | `8\|a` class |
| `GeneralChainK2.lean` | `growth_chain_k2` | all even `a≥48` |
| `SeedLayerFinal.lean` | `power_of_two_seed_abundance_impossible` | seed layer cannot exceed `93/500` |
| `SeedLayerContradiction.lean` | `power_of_two_seed_contradiction` | conditional contradiction (`m=1`) |
| `ExactThreeFrontier.lean` | `power_of_two_seed_contradiction_structural` | conditional contradiction, arithmetic hypotheses |
| `ExactThreeInstantiation.lean` | `power_of_two_seed_contradiction_corrected` | corrected product version |
| `ExactThreeFromBudget.lean` | `power_of_two_seed_contradiction_from_budget` | contradiction from v₂-budget hypotheses |
| **`Glue.lean`** | `power_of_two_exact_three_impossible` | **subcase: no unitary perfect n with `v₂(n)=2^s≥16`, `ω(u)≤3`** |
| **`GlueGeneral.lean`** | `growth_restriction_of_unitary_perfect` | **`log a > (54/125)·2^s−1` from `IsUnitaryPerfect`, all `16\|a`, `a≥48`** |
| `BoundedExponent.lean` | `finite_unitary_perfect_of_bounded_exponent`, `finite_of_uniform_exponent_bound` | bounded-exponent classes finite; uniform exponent bound ⇒ root |
| `UniformOmega.lean` | `finite_of_uniform_omega` | uniform `ω(n)` bound ⇒ root |
| **`UniformEquivalence.lean`** | `root_iff_uniform_omega`, `uniform_exponent_iff_uniform_omega` | **root ⇔ `R48.H2` ⇔ frontier leaf** |
| `OddPartGrowth.lean` | `odd_part_growth` | odd part of exponent grows like `exp(0.432·2^s)` |

## Exact remaining obstruction

`Erdos1052UniformEquivalence.root_iff_uniform_omega` proves

```
{n | IsUnitaryPerfect n}.Finite ↔ (∃ k, ∀ n, IsUnitaryPerfect n → n.primeFactors.card ≤ k)
```

and `uniform_exponent_iff_uniform_omega` identifies this with the single
frontier leaf `...R1.H2.R2.H4` (uniform bound on `padicValNat 2 n`). Proving
that uniform bound is an open research problem (the open content of Erdős
1052); it is not derivable from the verified lemmas above.

| `LargestPrime.lean` | `finite_of_uniform_largest_prime`, `finite_of_uniform_odd_largest_prime` | uniform largest-prime bound ⇒ uniform ω ⇒ root (desk largest-prime step suffices) |
| `FrontierLeafCloses.lean` | `frontier_leaf_closes_root` | kernel-checked confirmation that the effective frontier leaf (`...R1.H2.R2.H4`) plus the solved squarefree case close the root |
| `FrontierEquivalence.lean` | `root_implies_frontier_leaf`, `root_iff_frontier_leaf` | with the solved squarefree case, the effective frontier leaf is **equivalent** to the root (`openNeeded: 1` confirmed) |
| `GotoBound.lean` | `goto_bound`, `finite_of_uniform_omega_goto` | Goto's sharp bound `n < 2^(2^(k+1))` for `(n.primeFactors.erase 2).card ≤ k`; uniform ω ⇒ explicit `n < 2^(2^(K+2))` ⇒ root |
| `TwoPartBound.lean` | `two_part_bound` | combining Goto's bound with the growth restriction: `(2^s : ℝ) < (125/54)(2^(K+2)·log 2 + 1)` — the 2-part of the exponent is explicitly bounded once `ω(n)` is |
| `EquivalenceSummary.lean` | `root_implies_uniform_largest_prime`, `all_bounds_equivalent` | one certificate: the root is equivalent to uniform bounds on `v₂(n)`, `ω(n)`, largest prime factor, and (with the solved squarefree case) the effective frontier leaf |
| `LeafAbundance.lean` | `simple_reciprocal_product_lt_two` | the frontier leaf's abundance hypothesis `∏_{simple odd}(1+1/p) < 2` is automatic from the unitary product identity — only the uniform `v₂(n)` bound is genuinely open |
| `LeafAuxiliary.lean` | `repeated_filter_condition`, `factorization_two_p_plus_one`, `leaf_auxiliary_conditions`, `leaf_case_split` | the leaf's remaining auxiliary hypotheses (exponent ≥ 2 in the repeated filter; `p≡7 mod 8 ⇒ 3 ≤ (p+1).factorization 2`) are automatic, and its `4 ≤ a` hypothesis is a harmless case split — isolating the uniform `v₂(n)` bound as the sole open content |
| `LeafAbundanceNat.lean` | `leaf_abundance_hypothesis` | the literal ℕ-form leaf hypothesis `∏(p+1) < 2∏p` is automatic from the unitary product identity (exact rational-to-natural conversion) |
| `OddPrimeLowerBound.lean` | `odd_prime_factors_ge_two` | unconditional: every unitary perfect n with `v₂(n) ≥ 2` has at least two distinct odd prime factors (from `∏(1+1/p^{e_p}) ≥ 8/5` and each factor `≤ 4/3`) |
| `OddPrimeLowerBound3.lean` | `odd_prime_factors_ge_three` | strengthening for the leaf's `4 ≤ a` case: unitary perfect n with `v₂(n) ≥ 4` has at least three distinct odd prime factors (`∏ ≥ 32/17 > (4/3)²`) |
| `OddPrimeLowerGeneral.lean` | `odd_prime_factors_lower_general` | general mechanism: `(4/3)^r <` exact odd product ⇒ more than `r` distinct odd primes (subsumes both specific bounds) |
| `OmegaGrowth.lean` | `omega_grows_with_size` | Goto contrapositive: `n ≥ 2^(2^(k+2))` ⇒ at least `k+1` odd prime factors; unbounded unitary perfect numbers force unbounded `ω(n)` |
| `SharpEquivalence.lean` | `root_iff_uniform_odd_omega` | sharp equivalence: root ⇔ uniform bound on the number of odd prime factors, with Goto's explicit `2^(2^(K+1))` constant |
| `OmegaUpperBound.lean` | `odd_omega_le_log_two` | upper bound `ω_odd ≤ log₂ n` for any `n ≠ 0` (`3^m ≤ ∏_{odd p} p ≤ n`); with `omega_grows_with_size` sandwiches `ω_odd` between `~log₂log₂ n` and `log₂ n` |
| `OmegaUnbounded.lean` | `omega_unbounded_of_infinite` | infinitely many unitary perfect numbers ⇒ `ω(n)` unbounded — kernel-checked statement of the exact obstruction |

## Full re-verification totals (20 December 2026, 06:1x–06:5x UTC)

A second full `lake env lean` pass over all files then present completed with

```
TOTAL files=46 failures=0
```

Every file `rc=0 errors=0` with at least one `depends on axioms` receipt, all
`[propext, Classical.choice, Quot.sound]`. (Files added after the pass —
`OmegaGrowth.lean`, `SharpEquivalence.lean`, `OmegaUpperBound.lean`,
`OmegaUnbounded.lean` — were each individually kernel-checked with the same
command and receipts.)

## Full re-verification (20 December 2026, 04:1x–04:3x UTC)

`lake env lean` was run on **all 34 `.lean` files** in this directory; every one
returned `rc=0`, `errors=0`, and at least one `depends on axioms` receipt, all
`[propext, Classical.choice, Quot.sound]`. Summary lines:

```
Abundance216.lean rc=0 errors=0 axioms=1      Glue.lean rc=0 errors=0 axioms=1
Abundance216B511.lean rc=0 errors=0 axioms=1  GlueGeneral.lean rc=0 errors=0 axioms=1
AbundanceCorrected.lean rc=0 errors=0 axioms=2  ... (34 files, all rc=0 errors=0)
UniformEquivalence.lean rc=0 errors=0 axioms=5  V2Budget511.lean rc=0 errors=0 axioms=1
```

`UniformEquivalence.lean` additionally proves `root_iff_uniform_exponent`:
`{n | IsUnitaryPerfect n}.Finite ↔ (∃ A, ∀ n, IsUnitaryPerfect n →
padicValNat 2 n ≤ A)` — the frontier leaf is exactly the root.

## Desk / upstream state (20 December 2026)

- PRs 324964, 325141, 325142: `check pass`, still OPEN in the ~2-day merger
  verdict queue; reduction files 404 on main.
- Automation `aut_290c5ad27001iAzcNUh2LAqqu6` (every 30 min, expires
  2026-12-25) guards five prepared fork branches and files each one-file PR as
  soon as its parent reduction reaches main. Logs only `WAIT` so far.
