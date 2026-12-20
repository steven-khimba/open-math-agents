# Erdős 1052 exact-three follow-up

## Verified Lean advance

[`ThreePrimeReciprocal.lean`](ThreePrimeReciprocal.lean) formalises the
reciprocal-sum step used in the `m = 1` case of
[`erdos1052-dec19-three-primes.md`](../erdos1052-dec19-three-primes.md).

The main new point is rank compression.  If the actual progression indices
are distinct, they need not lie below the number of primes.  The proof sorts
those indices and proves that the index in position `i` is at least `i`.
Consequently, for a set `S` with at most `N` elements and distinct indices
`j p`,

```text
D * (j p + 1) <= p
```

implies

```text
sum (p in S), 1 / p <= harmonic N / D
                         <= (1 + log N) / D.
```

This avoids the unjustified stronger assumption `j p < N`.

The file then proves the exact numerical estimate

```text
16 <= t  ->  (1 + log t) / (2*t) < 93/500.
```

It follows that the `m = 1` order layer is impossible whenever its seed-prime
reciprocal sum is greater than `93/500`, its cardinality is at most `t`, and
the distinct progression-index lower bounds `2*t*(j+1) <= p` hold.  This is
the analytic contradiction in the power-of-two odd-part subcase.

## Verification

Run from `open-math-agents/.oma/formal-conjectures`:

```sh
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-followup/ThreePrimeReciprocal.lean
```

The command completed with exit code zero on 19 December 2026.  The three
printed axiom receipts were identical:

```text
[propext, Classical.choice, Quot.sound]
```

See [`axioms.log`](axioms.log) for the exact output.

## Exact remaining bridge

This file deliberately does not claim the full unitary-perfect result.  To
instantiate `power_of_two_odd_part_excluded` for the live exact-card-three
branch, Lean still needs proofs that:

1. every seed prime has a distinct positive index in `1 + 2*t*j`;
2. there are at most `t` such primes when `m = 1`;
3. unitary perfection and three quotient primes force the strict lower bound
   `93/500 < sum (p in S), 1/p`.

The paper note supplies arguments for these statements.  They have not yet
been connected to `Erdos1052.IsUnitaryPerfect` in this follow-up.  For odd
parts that are powers of an odd prime, one additionally has to sum the
separate order layers and verify the geometric-series constant.

## Bridge item 1 is now verified (20 December 2026)

[`SeedIndexLayer.lean`](SeedIndexLayer.lean) supplies the injective progression
index.  For `S` a finset of odd primes dividing `2^(2^s) + 1`, it proves

```text
∃ j : ℕ → ℕ, Set.InjOn j (S : Set ℕ) ∧ ∀ p ∈ S, (2 * 2^s) * (j p + 1) ≤ p
```

using the merged lemma
`OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd`
(whose conclusion includes `2^(a.factorization 2 + 1) ∣ p - 1`), combined with
`(2^s).factorization 2 = s` (`Nat.factorization_pow`,
`Nat.Prime.factorization_self`).  The index is `j p = (p-1)/2^(s+1) - 1`.

[`SeedLayerContradiction.lean`](SeedLayerContradiction.lean) then combines the
two verified pieces: for `4 ≤ s`, `S.card ≤ 2^s` and
`93/500 < ∑ p ∈ S, (p : ℝ)⁻¹`, the seed layer is impossible.  This is the
power-of-two odd-part subcase of the paper argument, conditional on bridge
items 2 and 3.

Verification (from `open-math-agents/.oma/formal-conjectures`, exit code 0,
`[propext, Classical.choice, Quot.sound]`):

```sh
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-followup/SeedIndexLayer.lean
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-followup/SeedLayerContradiction.lean
```

The reduction module was built once with `lake build
OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1`.

## Bridge item 2 is also verified: only the abundance bound remains

[`SeedCardBound.lean`](SeedCardBound.lean) proves
`Erdos1052SeedCard.seed_card_le_pow_two`: with `a = 2^s`, a finset `S` of
distinct odd primes dividing `2^a + 1` has `S.card ≤ a`.  Its proof combines
the same order lemma (each `p ≡ 1 mod 2a`, so `p ≥ 2a + 1`), the product of
distinct prime divisors dividing `2^a + 1`, and the elementary contradiction
`(2a+1)^(a+1) ≥ 3^(a+1) > 2^a + 1`.

[`SeedLayerFinal.lean`](SeedLayerFinal.lean) assembles all three verified
pieces into the stronger conditional theorem
`Erdos1052SeedLayerFinal.power_of_two_seed_abundance_impossible`: for
`4 ≤ s`, any finset `S` of distinct odd primes dividing `2^(2^s)+1` satisfies
`∑ p ∈ S, (p : ℝ)⁻¹ ≤ 93/500`.  So the power-of-two odd-part subcase of the
exact-card-three argument now needs **only bridge item 3**: derive
`93/500 < ∑ p ∈ S, 1/p` from `Erdos1052.IsUnitaryPerfect` and three quotient
primes (paper note `../erdos1052-dec19-three-primes.md`, §"Where the large
prime is forced").

Verification (from `open-math-agents/.oma/formal-conjectures`, exit code 0,
`[propext, Classical.choice, Quot.sound]`):

```sh
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-followup/SeedCardBound.lean
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-followup/SeedLayerFinal.lean
```

## First steps on bridge item 3 (20 December, 00:4x UTC)

[`ReciprocalProduct.lean`](ReciprocalProduct.lean) starts the abundance bridge from
`Erdos1052.IsUnitaryPerfect` itself, reusing the merged product-identity library
`OMA.BoundedPrimeComponents` (`upn1052_formula`). Two kernel-accepted lemmas:

- `Erdos1052Abundance.unitary_reciprocal_product`:
  `∏ p ∈ n.primeFactors, (1 + 1/p^(n.factorization p)) = 2` in `ℚ`
  (divide the product identity by `n = ∏ p^v_p(n)`).
- `Erdos1052Abundance.unitary_reciprocal_sum_ge_log_two`:
  `Real.log 2 ≤ ∑ p ∈ n.primeFactors, 1/p` (`Real.log_prod`,
  `Real.log_le_sub_one_of_pos`, and `p^(v_p(n)) ≥ p`).

Verification (from `open-math-agents/.oma/formal-conjectures`, exit code 0,
`[propext, Classical.choice, Quot.sound]`):

```sh
PATH="$HOME/.elan/bin:$PATH" lake env lean \
  /Users/stevenkearney/dev/lefttosolve-work/erdos1052-followup/ReciprocalProduct.lean
```

What is still missing for bridge 3 is the *seed-only* lower bound: the paper's
2-adic budget argument (§"Where the large prime is forced") that turns the
global reciprocal identity into `93/500 < ∑_{p ∈ S} 1/p` using `|T| ≤ 3`.

## The exact remaining input for the `m = 1` subcase (20 December, 00:5x UTC)

[`SeedAbundance.lean`](SeedAbundance.lean) proves the general analytic step
`Erdos1052AbundanceBridge.seed_abundance_of_complement`: if
`∏_{p ∈ S ∪ T} (1 + 1/X_p) = 2`, `S ∩ T = ∅`, `X_p > 0`, `X_p ≥ p` on `S`, and
`∏_{p ∈ T} (1 + 1/X_p) ≤ 8/5`, then `93/500 < ∑_{p ∈ S} 1/p`.  Its proof uses
`Real.log_prod`, `Real.log_le_sub_one_of_pos`, `Real.log (5/4) ≥ 1/5`, and
`inv_anti₀`.

[`ExactThreeFrontier.lean`](ExactThreeFrontier.lean) combines all of the above
into two conditional contradictions for the power-of-two exponent subcase,
`Erdos1052ExactThreeFrontier.power_of_two_seed_contradiction` (complement bound
`≤ 8/5`) and `power_of_two_seed_contradiction_with_large` (the paper's
`(8/5)*(1+1/B)` bound with `B ≥ 31`).  Both verified with `lake env lean`
(exit 0, `[propext, Classical.choice, Quot.sound]`).

`SeedAbundance.lean` also proves
`Erdos1052AbundanceBridge.seed_abundance_of_complement_with_large`: the paper's
`1/B` correction is absorbed by the second-order logarithm bound
`2x/(x+2) ≤ log(1+x)` (`Real.le_log_one_add_of_nonneg`) at `x = 27/128`, giving
`93/500 < log(155/128) = 54/283`-type bound.

## The `8/5` complement bound is verified (20 December, 01:0x UTC)

[`ComplementBound.lean`](ComplementBound.lean) proves the arithmetic core of the
paper's complement bound:
- `Erdos1052ComplementBound.two_odd_primes_product_le`: at most two distinct odd
  primes with `X_p ≥ p` contribute `∏(1+1/X_p) ≤ (4/3)(6/5) = 8/5` (case
  analysis on `T.card`, using that two distinct odd primes force one ≥ 5);
- `Erdos1052ComplementBound.three_odd_primes_complement_le`: with `|T| ≤ 3` and
  one large prime `X_q ≥ B`, `∏_{p∈T}(1+1/X_p) ≤ (8/5)(1+1/B)` — exactly the
  paper's bound.

`ExactThreeFrontier.lean` now also proves
`Erdos1052ExactThreeFrontier.power_of_two_seed_contradiction_structural`, which
chains the complement bound, the abundance lemma and the seed-layer
contradiction, with **all remaining hypotheses spelled out as arithmetic**:
`|T| ≤ 3`, odd primes in `T`, `X_p ≥ p`, `∃ q ∈ T, B ≤ X_q`, `B ≥ 31`,
`∏_{S∪T}(1+1/X_p) = 2`, `4 ≤ s`, and the seed-prime description of `S`.
All three frontier contradictions are kernel-accepted (`lake env lean` exit 0,
`[propext, Classical.choice, Quot.sound]`).

## The `2^{-a}` correction and the instantiable contradiction (20 December, 01:1x UTC)

`ReciprocalProduct.lean` additionally proves
`Erdos1052Abundance.unitary_odd_reciprocal_product`: the exact odd-prime
reciprocal product of a unitary perfect `n` with `1 ≤ n.factorization 2` is
`(2 * (2^a : ℚ)) / ((2^a : ℚ) + 1)` where `a = n.factorization 2` — i.e.
`2 - 2/(2^a+1)`, not exactly 2.  (All three theorems in that file are
kernel-accepted with allowed axioms.)

[`AbundanceCorrected.lean`](AbundanceCorrected.lean) absorbs this correction:
- `Erdos1052AbundanceCorrected.seed_abundance_of_complement_corrected` — with
  `a ≥ 16`, the product lower bound `2 - 2^{1-a}` still forces
  `93/500 < ∑_{p∈S} 1/p` (slack from `Real.le_log_one_add_of_nonneg` at
  `x = 27/128 - 1/40000`);
- `Erdos1052AbundanceCorrected.odd_product_lower_bound` — the exact odd-part
  product dominates `2 - 2^{1-a}`.

[`ExactThreeInstantiation.lean`](ExactThreeInstantiation.lean) assembles
everything into `Erdos1052Instantiation.power_of_two_seed_contradiction_corrected`,
whose hypotheses are exactly the arithmetic facts to be read off
`Erdos1052.IsUnitaryPerfect`: `S` = seed primes, `T` = other odd primes,
`X_p = p^(n.factorization p)`, `|T| ≤ 3` from the exact-card-three case,
`∃ q ∈ T, B ≤ X_q` (`B = 31` for `a ≥ 16`) from the v₂ budget, and the
reciprocal product identity.  Kernel-accepted (`lake env lean` exit 0,
`[propext, Classical.choice, Quot.sound]`).

## v2-budget arithmetic verified; subcase reduced to pure instantiation (20 December, 01:2x UTC)

[`V2Budget.lean`](V2Budget.lean) proves the purely arithmetic core of the
paper's "Where the large prime is forced" step:
`Erdos1052V2Budget.exists_large_X_of_v2_budget` — from the v2 budget
`sum_{S∪T} f_p = a+1`, `f_p = 1` on `S`, `5|S| < a+1`, `|T| ≤ 3`, `a ≥ 16`,
and `2^{f_p} ≤ 1 + X_p` on `T`, some `q ∈ T` has `X_q ≥ 31`.

[`ExactThreeFromBudget.lean`](ExactThreeFromBudget.lean) assembles every
verified piece into
`Erdos1052FromBudget.power_of_two_seed_contradiction_from_budget`: a
conditional contradiction whose hypotheses are now **only arithmetic facts
about a unitary perfect n**, with no analytic inequalities left to prove:
`S` = seed primes, `T` = other odd primes, `X_p = p^(n.factorization p)`,
`f_p = padicValNat 2 (1 + p^(n.factorization p))`, `|T| ≤ 3`, `5|S| < a+1`,
`sum f_p = a+1`, and the corrected reciprocal product bound. Kernel-accepted
(`lake env lean` exit 0, `[propext, Classical.choice, Quot.sound]`).

## The `f_p = 1` instantiation piece is verified (20 December, 01:3x UTC)

[`SeedValuation.lean`](SeedValuation.lean) proves (kernel-accepted,
`[propext, Classical.choice, Quot.sound]`):
- `one_add_pow_mod_four` — `p ≡ 1 mod 4` gives `(1 + p^e) % 4 = 2`;
- `valuation_one_of_mod_four` — hence `padicValNat 2 (1 + p^e) = 1`;
- `mod_four_eq_one_of_pow_two_dvd_pred` — the order congruence
  `2^(s+1) ∣ p-1` (`s ≥ 1`) gives `p % 4 = 1`, which the seed order lemma
  supplies;
- `seed_valuations_eq_one` — on a set of primes congruent to 1 mod 4, all
  `f_p = padicValNat 2 (1 + p^(n.factorization p))` equal 1.

So the `hfS : ∀ p ∈ S, f p = 1` hypothesis of the v₂-budget lemma is now
discharged by verified lemmas.

## The `5|S| < a+1` instantiation piece is verified (20 December, 01:4x UTC)

[`SeedSize.lean`](SeedSize.lean) proves (kernel-accepted,
`[propext, Classical.choice, Quot.sound]`):
- `prime_ge_33_of_pow_dvd_pred` — the order congruence `2^(s+1) ∣ p-1`
  (`s ≥ 4`, `p ≥ 2`) forces `p ≥ 33`;
- `seed_card_bound` — a set `S` of distinct primes dividing `2^a+1`, all at
  least 33, satisfies `5|S| < a+1`. Proof: `∏_{p∈S} p ≥ 33^{|S|} ≥ 2^{5|S|}`,
  while the product divides `2^a+1 < 2^{a+1}`.

So the `hSsize : 5*S.card < a+1` hypothesis of the v₂-budget lemma is also
discharged by verified lemmas, given the seed congruence.

## The v₂-budget identity is verified (20 December, 01:5x UTC)

[`BudgetIdentity.lean`](BudgetIdentity.lean) proves (kernel-accepted, allowed
axioms) with a self-contained argument from the product identity:
- `padicValNat_two_prod_of_pos` — `padicValNat 2 (∏ g_p) = ∑ padicValNat 2 g_p`
  for positive `g_p`;
- `padicValNat_two_one_add_two_pow_eq_zero` — `1 + 2^e` is odd for `e ≥ 1`;
- `unitary_v2_budget` — for unitary perfect `n` with `1 ≤ padicValNat 2 n`,
  `∑_{p ∈ n.primeFactors.erase 2} padicValNat 2 (1 + p^{v_p(n)}) = padicValNat 2 n + 1`.

This is exactly `∑_{S∪T} f_p = a+1` with `f_p = padicValNat 2 (1+p^{v_p(n)})`,
`a = padicValNat 2 n`, once `S ∪ T` is identified with the odd prime factors.

## All arithmetic instantiation ingredients are verified (20 December, 02:0x UTC)

- [`ProductBound.lean`](ProductBound.lean) —
  `Erdos1052ProductBound.unitary_odd_product_lower_bound`: for unitary perfect
  `n` with `1 ≤ n.factorization 2`, the odd-prime reciprocal product is at
  least `2 - 2^{1-a}` with `a = n.factorization 2`. This discharges `hprod`
  directly from `IsUnitaryPerfect` (kernel-accepted, allowed axioms).
- [`CardBound.lean`](CardBound.lean) —
  `Erdos1052CardBound.complement_subset_quotient_primeFactors` and
  `card_complement_le_three`: with `2^a(2^a+1) ∣ n`, the complement `T` injects
  into `u.primeFactors`, so `|T| ≤ 3` from `ω(u) ≤ 3`; also
  `seed_complement_union` gives `S ∪ (U \ S) = U` with disjointness
  (kernel-accepted, allowed axioms).

## The final glue: a proved subcase of Erdős 1052 (20 December, 02:1x UTC)

[`Glue.lean`](Glue.lean) completes the instantiation and proves an
unconditional (modulo its case hypotheses) theorem about unitary perfect
numbers:

```text
Erdos1052Glue.power_of_two_exact_three_impossible
  (n s : ℕ) (hn : Erdos1052.IsUnitaryPerfect n) (hs : 4 ≤ s)
  (ha_eq : padicValNat 2 n = 2 ^ s)
  (hdiv : 2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1) ∣ n)
  (hucard : (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card ≤ 3)
  : False
```

i.e. no unitary perfect number has binary exponent a power of two ≥ 16 with a
seed quotient of at most three distinct prime factors. It defines
`S = (n.primeFactors.erase 2).filter (p ∣ 2^a+1)`, `T = U \ S`,
`X_p = p^{v_p(n)}`, `f_p = v₂(1+p^{v_p(n)})`, `a = padicValNat 2 n` and
discharges **every** hypothesis of
`Erdos1052FromBudget.power_of_two_seed_contradiction_from_budget` from the
verified lemmas above. Kernel-accepted (`lake env lean` exit 0,
`[propext, Classical.choice, Quot.sound]`).

Sanity check: none of the five known unitary perfect numbers has
`a = padicValNat 2 n` a power of two ≥ 16, so the theorem is consistent with
them; it proves a genuine subcase, not the root.

## Extending to all exponent classes with `16 | a` (20 December, 02:3x UTC)

[`SeedGeneral.lean`](SeedGeneral.lean) generalises the seed congruence/index
lemmas to `a = 2^s * m` with `m` odd (kernel-accepted, allowed axioms):
- `factorization_two_of_pow_mul_odd` — `(2^s*m).factorization 2 = s`;
- `pow_two_dvd_pred_general` — `2^(s+1) ∣ p-1` for odd primes dividing the
  seed `2^(2^s*m)+1`;
- `seed_index_layer_general` — the same injective progression index with
  `(2*2^s)(j p + 1) ≤ p` for every exponent class.

[`GrowthRestriction.lean`](GrowthRestriction.lean) proves the paper's main
growth restriction (kernel-accepted, allowed axioms):
`Erdos1052GrowthRestriction.exponent_growth_restriction` — from the `27/125`
(0.216) abundance lower bound and the rank-compressed harmonic bound,
`log a > (54/125)t - 1 = 0.432t - 1`, where `t` is the power-of-two part of
`a`. With the general index layer this applies to every `16 | a` class, not
just `m = 1`; the paper's §"Upper bounds from multiplicative orders" supplies
the corresponding `0.216` lower bound for `a ≥ 48` (B = 1023).

## The `0.216` bound and the chained restriction (20 December, 02:5x UTC)

[`Abundance216.lean`](Abundance216.lean) proves
`Erdos1052Abundance216.seed_abundance_216`: with `a ≥ 48`, `B ≥ 1023`, the
corrected product bound and complement product `≤ (8/5)(1+1/B)`, the seed
reciprocal sum exceeds `27/125 = 0.216` (kernel-accepted, allowed axioms).

[`GrowthChain.lean`](GrowthChain.lean) proves
`Erdos1052GrowthChain.growth_chain`: for every exponent `a = 2^s·m` (`m` odd,
`s ≥ 4`, `a ≥ 48`) with the exact-three hypotheses,
`log a > (54/125)·2^s − 1`. It chains `SeedGeneral`, `SeedSize`,
`Abundance216` and `GrowthRestriction` in one kernel-accepted theorem, so the
growth restriction now covers all `16 | a` classes, not just `m = 1`.

## General odd parts glued (20 December, 03:0x UTC)

[`V2Budget1023.lean`](V2Budget1023.lean) proves
`Erdos1052V2Budget1023.exists_large_X_of_v2_budget_1023`: with `a ≥ 48` the
v₂ budget forces some complement prime to have `f_q ≥ 14`, hence
`X_q ≥ 16383 ≥ 1023` (kernel-accepted, allowed axioms).

[`GlueGeneral.lean`](GlueGeneral.lean) (69 KB, kernel-accepted, allowed axioms)
proves `Erdos1052GlueGeneral.growth_restriction_of_unitary_perfect`:

```text
(n s m : ℕ) (hn : Erdos1052.IsUnitaryPerfect n) (hs : 4 ≤ s) (hm : Odd m)
(ha_eq : padicValNat 2 n = 2^s*m) (ha48 : 48 ≤ padicValNat 2 n)
(hdiv : 2^a(2^a+1) | n) (hucard : ω(u) ≤ 3)
: (54/125)*(2^s : ℝ) - 1 < Real.log (padicValNat 2 n)
```

It defines `S`, `T`, `X`, `f` from `n` and discharges every hypothesis of
`GrowthChain.growth_chain` from `IsUnitaryPerfect` — so the paper's growth
restriction `log a > 0.432t - 1` is now a **theorem about unitary perfect
numbers** for all `16 | a` classes (`a ≥ 48`) in the exact-three branch, not
just a conditional statement.

## The `8 | a` class (20 December, 03:1x UTC)

[`GeneralizedBounds.lean`](GeneralizedBounds.lean) generalises the verified
lemmas to smaller power-of-two parts (kernel-accepted, allowed axioms):
- `seed_card_bound_general` — `2^k ≤ p` on the seed primes gives
  `k|S| < a+1` (k=5 is the earlier `seed_card_bound`);
- `prime_ge_pow_of_pow_dvd_pred` — `2^(s+1) ∣ p-1` gives `2^(s+1) ≤ p`;
- `exponent_growth_restriction_general` — `log a > (54/125)t - 1` for every
  `t ≥ 1`.

[`GeneralChain.lean`](GeneralChain.lean) proves (kernel-accepted, allowed
axioms):
- `exists_large_X_of_v2_budget_k4` — with `4|S| < a+1`, `a ≥ 48` and `|T| ≤ 3`,
  the v₂ budget still forces `X_q ≥ 1023`;
- `growth_chain_k4` — the growth restriction for every `s ≥ 3` (`8 | a`) given
  `4|S| < a+1` and the general index layer.

Since `SeedGeneral.seed_index_layer_general` supplies that layer for any odd
part, and `k = s+1 ≥ 4` for `s ≥ 3`, the `8 | a` class is now covered by the
same verified chain.

## All even exponents `a >= 48` covered (20 December, 03:2x UTC)

- [`V2Budget511.lean`](V2Budget511.lean) — with `2|S| < a+1`, `a ≥ 48`,
  `|T| ≤ 3`, the v₂ budget forces some `q ∈ T` with `X_q ≥ 511`
  (kernel-accepted, allowed axioms).
- [`Abundance216B511.lean`](Abundance216B511.lean) — generalises
  `seed_abundance_216` to `B ≥ 511`: the corrected product and complement
  product `≤ (8/5)(1+1/B)` still force `27/125 < ∑_{p∈S} 1/p`
  (kernel-accepted, allowed axioms).
- [`GeneralChainK2.lean`](GeneralChainK2.lean) — `growth_chain_k2`: for every
  `s ≥ 1` (i.e. `2 | a`, `t = 2^s ≥ 2`), `a ≥ 48`, with `2|S| < a+1` and the
  general index layer, `log a > (54/125)·2^s − 1` (kernel-accepted, allowed
  axioms). Since `SeedGeneral` supplies the index layer for any odd part and
  `k = s+1 ≥ 2` for `s ≥ 1`, **every even exponent `a ≥ 48`** in the
  exact-three branch is covered by the verified chain.

## The `a < 48` classes are finite; the root reduces to the uniform bound (20 December, 03:3x UTC)

[`BoundedExponent.lean`](BoundedExponent.lean) copies (with credit)
`OMA.Helpers.unitaryPerfect_le` from
`proofs/Erdos1052.erdos_1052.R3.H1.lean` and proves (kernel-accepted, allowed
axioms):
- `bounded_exponent_le` — any unitary perfect `n` with `padicValNat 2 n ≤ V`
  satisfies `n ≤ 2^((V+2)·2^(V+2)) / 2^(V+3)`;
- `finite_unitary_perfect_of_bounded_exponent` — the class
  `{n | IsUnitaryPerfect n ∧ padicValNat 2 n ≤ V}` is finite, so all
  `a < 48` cases are finite;
- `finite_of_uniform_exponent_bound` — a uniform bound
  `∀ n, IsUnitaryPerfect n → padicValNat 2 n ≤ V` implies
  `{n | IsUnitaryPerfect n}.Finite`, i.e. the root.

This makes precise why the single remaining frontier hypothesis
(`...R1.H2.R2.H4`, a uniform bound on `padicValNat 2 n`) is exactly what closes
Erdős 1052: the bounded-exponent side is done, and the growing-support branch
(`ω(u) ≥ 4`) is the remaining source of unbounded exponents.

## The growing-support branch reduces to a uniform bound on `omega(n)` (20 December, 03:4x UTC)

[`UniformOmega.lean`](UniformOmega.lean) proves (kernel-accepted, allowed
axioms):
- `uniform_exponent_of_uniform_omega` — a uniform bound `ω(n) ≤ K` on unitary
  perfect numbers gives the uniform exponent bound
  `padicValNat 2 n ≤ (2^K)^(2^K)`, via
  `OMA.BoundedPrimeComponents.valuation_bound`;
- `finite_of_uniform_omega` — hence `{n | IsUnitaryPerfect n}.Finite`, the
  root, by `finite_of_uniform_exponent_bound`.

The LTS Wiki confirms `OMA.R_Erdos1052_erdos_1052_R48.H2` is **open**:
`∃ k, ∀ n, IsUnitaryPerfect n → n.primeFactors.card ≤ k`, while `R48.H1` is
solved. So the growing-support branch is reduced to exactly that single open
hypothesis (a uniform bound on `ω(n)`), which is equivalent to the uniform
bound on `padicValNat 2 n` — the open content of Erdős 1052.

## The two uniform bounds are equivalent (20 December, 03:5x UTC)

[`UniformEquivalence.lean`](UniformEquivalence.lean) proves (kernel-accepted,
allowed axioms):
- `card_primeFactors_le_exponent` — `ω(n) ≤ padicValNat 2 n + 2` for unitary
  perfect numbers (own proof from the product formula);
- `uniform_omega_of_uniform_exponent` — a uniform exponent bound gives a
  uniform `ω(n)` bound;
- `uniform_exponent_iff_uniform_omega` — the frontier leaf's bound
  (`∃ A, ∀ n, IsUnitaryPerfect n → padicValNat 2 n ≤ A`) is **equivalent** to
  `R48.H2` (`∃ k, ∀ n, IsUnitaryPerfect n → n.primeFactors.card ≤ k`);
- `finite_of_uniform_exponent` — either bound closes the root.

So resolving the single remaining frontier hypothesis is exactly equivalent
to resolving `R48.H2`; both are the same open research obstruction.  The same
file also proves `root_iff_uniform_omega`:
`{n | IsUnitaryPerfect n}.Finite ↔ (∃ k, ∀ n, IsUnitaryPerfect n → ω(n) ≤ k)`,
so the root itself is **equivalent** to that single boundedness statement — a
precise statement of exactly what remains unsolved.

## A verified consequence of the growth restriction (20 December, 04:1x UTC)

[`OddPartGrowth.lean`](OddPartGrowth.lean) proves (kernel-accepted, allowed
axioms) `Erdos1052OddPartGrowth.odd_part_growth`: from
`log a > (54/125)·2^s − 1` with `a = 2^s·m` (`m` odd),
`log m > (54/125)·2^s − 1 − s·log 2`, i.e. the odd part of the binary
exponent must grow like `exp(0.432·2^s)`. Applied to
`GlueGeneral.growth_restriction_of_unitary_perfect` / `GrowthChain`, this shows
small odd parts cannot occur for large `s` — a concrete restriction on the
exponent classes that remain.

## A uniform largest-prime bound also closes the root (20 December, 04:4x UTC)

[`LargestPrime.lean`](LargestPrime.lean) proves (kernel-accepted, allowed
axioms):
- `uniform_omega_of_uniform_largest_prime` / `finite_of_uniform_largest_prime`
  — a uniform bound on all prime factors of unitary perfect numbers gives a
  uniform `ω(n)` bound and hence the root;
- `uniform_omega_of_uniform_odd_largest_prime` /
  `finite_of_uniform_odd_largest_prime` — faithful version for the desk's open
  step `...R1.H2.R2.H4.H2.R2.H1` (`∃ P`, bounding odd prime factors when
  `ω(n) ≥ 4`): that step is **sufficient** to close Erdős 1052.

This gives yet another equivalent-looking route to the same obstruction: any
of the uniform bounds on `ω(n)`, `padicValNat 2 n`, or the largest prime factor
closes the root.

[`FrontierLeafCloses.lean`](FrontierLeafCloses.lean) gives a kernel-checked
confirmation of the wiki frontier's `openNeeded: 1`: the effective frontier
leaf bound (uniform `v₂(n)` bound when a repeated odd prime exists) together
with the solved squarefree-odd-part case (`R1.H1`, Graham 1989) imply
`{n | IsUnitaryPerfect n}.Finite` via `finite_of_uniform_exponent_bound`.
[`FrontierEquivalence.lean`](FrontierEquivalence.lean) adds
`root_iff_frontier_leaf`: with that solved case, the frontier leaf is
**equivalent** to the root — the single open hypothesis is exactly the whole
problem.

## Sharper explicit constants via Goto's bound (20 December, 05:0x UTC)

[`GotoBound.lean`](GotoBound.lean) copies (with credit) the solved `R48.H1`
proof (Goto 2007 / Nielsen 2015) and proves (kernel-accepted, allowed axioms):
- `goto_bound` — `(n.primeFactors.erase 2).card ≤ k` ⇒ `n < 2^(2^(k+1))`;
- `finite_of_uniform_omega_goto` — a uniform `ω(n) ≤ K` bound gives the
  explicit `n < 2^(2^(K+2))` for every unitary perfect number, hence the root.

This sharpens the earlier `bounded_exponent_le` chain (which used
`V = (2^K)^(2^K)`) by an enormous margin: the uniform-omega ⇒ root
implication now carries a doubly-exponential explicit bound in `K`.

[`TwoPartBound.lean`](TwoPartBound.lean) combines Goto's bound with the growth
restriction (`GrowthChain` / `GlueGeneral`): kernel-accepted
`two_part_bound` gives `(2^s : ℝ) < (125/54)(2^(K+2)·log 2 + 1)` — even the
2-adic part of the exponent is explicitly bounded once `ω(n)` is uniformly
bounded.

[`EquivalenceSummary.lean`](EquivalenceSummary.lean) gives one kernel-checked
certificate, `all_bounds_equivalent`: the root is equivalent to a uniform
bound on `padicValNat 2 n`, on `ω(n)`, on the largest prime factor, and (with
the solved squarefree case) to the effective frontier leaf. This is the
precise statement of the single remaining open obstruction.

[`LeafAbundance.lean`](LeafAbundance.lean) shows the frontier leaf's
abundance hypothesis is automatic: `simple_reciprocal_product_lt_two` proves
`∏_{simple odd p}(1 + 1/p) < 2` for any unitary perfect `n` with
`1 ≤ n.factorization 2`, from the exact unitary product identity (the full
odd-prime product is `2·2^a/(2^a+1) < 2`).

[`LeafAbundanceNat.lean`](LeafAbundanceNat.lean) upgrades this to the leaf's
literal ℕ-form hypothesis: `leaf_abundance_hypothesis` proves
`∏_{simple odd p}(p+1) < 2∏_{simple odd p} p` for unitary perfect `n`
(exact rational-to-natural conversion).

[`LeafAuxiliary.lean`](LeafAuxiliary.lean) proves the leaf's remaining
auxiliary hypotheses are automatic (`repeated_filter_condition`,
`factorization_two_p_plus_one`, `leaf_auxiliary_conditions`) and its `4 ≤ a`
hypothesis is a harmless case split (`leaf_case_split`). Hence **only the
uniform bound on `padicValNat 2 n` in the leaf is genuinely open** — the
single open research statement equivalent to the root.

[`OddPrimeLowerBound.lean`](OddPrimeLowerBound.lean) adds the unconditional
structural fact `odd_prime_factors_ge_two`: every unitary perfect `n` with
`n.factorization 2 ≥ 2` has at least two distinct odd prime factors (from
`∏(1+1/p^{e_p}) ≥ 8/5` and each factor `≤ 4/3`).
[`OddPrimeLowerBound3.lean`](OddPrimeLowerBound3.lean) strengthens this for
the frontier leaf's case (`4 ≤ a`): `odd_prime_factors_ge_three` proves at
least three distinct odd prime factors (`∏ ≥ 32/17 > (4/3)²`).
[`OddPrimeLowerGeneral.lean`](OddPrimeLowerGeneral.lean) gives the general
mechanism `odd_prime_factors_lower_general`: `(4/3)^r` below the exact
odd-prime product implies more than `r` distinct odd primes, subsuming both.
[`OmegaGrowth.lean`](OmegaGrowth.lean) proves `omega_grows_with_size`, the
contrapositive of Goto's bound: `n ≥ 2^(2^(k+2))` forces at least `k+1` odd
prime factors — unbounded unitary perfect numbers force unbounded `ω(n)`, the
quantitative reason a uniform `ω` bound is equivalent to the root.
[`SharpEquivalence.lean`](SharpEquivalence.lean) proves
`root_iff_uniform_odd_omega` with Goto's explicit `2^(2^(K+1))` constant — a
much sharper quantitative equivalence than the generic `valuation_bound` chain.
[`OmegaUpperBound.lean`](OmegaUpperBound.lean) proves `odd_omega_le_log_two`:
`ω_odd ≤ log₂ n` (from `3^m ≤ ∏_{odd p} p ≤ n`). With
`omega_grows_with_size` this sandwiches `ω_odd` between `~log₂log₂ n` and
`log₂ n`; a uniform bound remains the open step.
[`OmegaUnbounded.lean`](OmegaUnbounded.lean) states the obstruction from the
other side: `omega_unbounded_of_infinite` — infinitely many unitary perfect
numbers force unbounded `ω(n)`.

What remains for the **whole** goal: odd `a` (`s = 0`, covered by the uniform
bound) and the hard **uniform bound on `ω(n)` / `padicValNat 2 n` / largest
prime factor for growing support**, i.e. resolving `R48.H2` / the frontier leaf
`...R1.H2.R2.H4` / the largest-prime step.

