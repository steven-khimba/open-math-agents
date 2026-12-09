# R3.H2 investigation: the uniform bound on `v2(n)`

**Target.** `Erdos1052.erdos_1052.R3.H2` (39 points):

```lean
def H2 : Prop := ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → padicValNat 2 n ≤ A
```

This is the open core of Erdős 1052.  `R3.H1` (Subbarao–Warren: finitely many
unitary perfect `n` for each fixed bound on `v2(n)`) is now **proved** in the
merged tree, and `R3.main : H1 → H2 → Erdos1052.erdos_1052`.

## Where the tree stands (checked 2026-12-08)

- The LTS wiki frontier for `Erdos1052.erdos_1052` returns a single required
  open leaf:
  `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2`
  (`reductions/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.lean`,
  decl 870238, credit @weed1231):

  ```lean
  def H2 : Prop :=
    ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
      2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
      (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) → padicValNat 2 n ≤ A
  ```

  Its sibling `H1` (every UPN is even and `2^a+1` divides the odd part) is
  discharged in `main`.  So the whole problem is now reduced to this one
  statement: a uniform bound on `a = v2(n)` for UPN with a repeated odd prime.

- `origin/main` (lefttosolve2) is the source of truth; the latest Erdős 1052
  merge there is 2026-12-01.  No newer 1052 research notes exist upstream.

## Reusable lemmas found on the wiki

Search `https://wiki.lefttosolve.com/api/search?q=...`; all below are status
`proved` unless noted.

| Lemma | Statement (abridged) | File |
|---|---|---|
| `SubbaraoWarrenReduction.upy_formula` | `∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n` | reductions/…R3.H2.R1.H2.R2.H2.R3.H2.R1.H2.R1.H2.R2.lean |
| `SubbaraoWarrenReduction.odd_card_le_fact2_add_one` | odd prime factors `≤ a + 1` | same |
| `SubbaraoWarrenReduction.eight_le_v2` | `10 ≤ primeFactors.card → 8 ≤ a` | same |
| `OMA.Timo1052BoundedTwo.card_le` | `primeFactors.card ≤ a + 2` | proofs/Erdos1052.erdos_1052.R6.H2.R3.H2.R2.H1.lean |
| `OMA.Timo1052BoundedTwo.finite_of_primeFactors_card_le` | bounded prime-factor count ⇒ finite | same |
| `OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3.binary_exponent_le_six_of_two_prime_seed_quotient` | seed quotient with ≤ 2 prime factors ⇒ `a ≤ 6` | reductions/Erdos1052.erdos_1052.R4.H1.R2.H2.R3.lean |
| `OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3.finite_unitary_perfect_iff_dyadic_bands` | finiteness ↔ a dyadic band condition on the number of prime factors | same |
| `SubbaraoWarrenReduction.exists_odd_part_bound_of_v2_le` | fixed `a` bound ⇒ odd part bounded | (R3.H1 machinery) |
| `OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3.finite_unitary_perfect_iff_nonseed_weight_bound` | finiteness ↔ `∃ K`, the non-seed dyadic weight `Σ_{p | n, p ∤ 2^a+1} v2(p^{e_p}+1) ≤ K` | reductions/…R4.H1.R2.H2.R3.lean (decl 908696) |
| `UnitaryPerfectFermatSeed.binary_shift_dvd` | `2^a+1 ∣ 2 * n` (simpler seed divisibility) | reductions/…R1.H2.R1.H2.R1.H1.R1.H3.R1.H1.R2.H1.R1.H2.R1.H2.R1.lean (decl 889648) |

The non-seed weight formulation is worth noting: the total dyadic budget is
`Σ t_i = a+1`, seed rows contribute at most two each, so
`nonseed weight ≥ a+1 − 2ω(2^a+1)`; with `ω(2^a+1) = O(a/log a)` a bound
`K` on the non-seed weight would give `a = O(K)`.  That is exactly why the
formulation is equivalent to finiteness.

The structural reading: `a` is bounded **iff** the number of prime factors
is bounded (`card_le` and `finite_of_primeFactors_card_le`), and width is
`≤ a + 2`.  So the target is exactly "the width is bounded".

## Arithmetic constraints (all exact, none bounds `a`)

For `n = 2^a m`, `m` odd, unitary perfection is

```
(2^a + 1) σ*(m) = 2^(a+1) m,     i.e.  σ*(m)/m = T_a = 2 − 2/(2^a + 1).
```

Writing `m = δ (2^a + 1)` (`δ` odd), with components `q_i = p_i^{e_i}`:

- `σ*(m) = δ 2^(a+1)` and `δ = ∏ u_i`, `u_i = odd part(q_i + 1)`;
- `∏ (1 + 1/q_i) = T_a < 2`, hence `Σ 1/q_i < 1` (strictly less for `m > 1`);
- `Σ_i v2(q_i + 1) = a + 1`;
- if `d(m) = 2m − σ*(m)`, then `d(m) | 2m` and `2m/d(m) − 1 = 2^a`.

Why each fails on its own:

- `Σ 1/q_i < 1`: exponents can be arbitrarily large, so many large
  components cost almost nothing.  Counterexample to any naive width bound:
  Wall's number has 11 odd primes.
- `Σ t_i = a + 1`: it is an *equality budget*, not an upper bound; large
  `t_i` are allowed at odd exponents (`t = v2(p+1)`).
- Zsigmondy: each component `q_i` emits a primitive support prime
  `r ≡ 1 (mod 2e_i)`, `r ≥ 2e_i + 1`, but the emitted prime may be paid by
  another component and the payment graph has genuine cycles (`n = 90`:
  `3^2 → 5 → 3^2`).  No well-founded potential exists (Route 1 note).
- Production at one seed prime cannot upper-bound `a` (production note:
  abstract models for every prime `a ≥ 7`).
- Per-column lifting is generic only 5.9% of the time, so a primitive prime
  does not force a second repeated prime in general.

## Bounded computational evidence (this fork)

All in `erdos1052-research/experiments/`:

- exact ILP with support closure, cross-checked by an independent DFS:
  for `a ≤ 30` and box `B = 10^6`, and for `a ≤ 64` (except the unresolved
  `a = 61`) with width `≤ 12`, the only solutions in the box are the five
  known ones;
- odd-part sieve (support-free, all components allowed): for odd part
  `m ≤ 10^9` the only UPN odd parts are those of `6, 60, 90, 87360`;
- every candidate UPN is re-verified by `σ*(n) = 2n` exactly.

None of this is a proof; they only pin the finite frontier.

## The exact remaining gap

A uniform bound on `a` (equivalently, a uniform bound on the number of odd
prime-power components) for UPN with at least one repeated odd prime.
The fixed-width arguments close width `≤ 8`; width `≥ 9` and growing
transfer remain open.  The single leaf above is the only open node on the
minimal frontier, so a proof of it closes Erdős 1052.

## Fermat leaf probe (2026-12-09)

The tree scan surfaced an open leaf
`∃ a b, 1 < a ∧ 1 < b ∧ 2^(2^24)+1 = a*b` (module
`...R1.H2.R1.H1.R1.H1.R1.H1.R1.H1.R1.H3.R1.H2.R1`).

- The method would work: with an explicit prime factor `q | F_24`, 24 exact
  kernel-checked squarings in `ZMod q` give `2^(2^24) = -1`, hence the
  factorization.
- But **F_24 has no known prime factor**: prothsearch.com/fermat.html
  (Keller, status Dec 2025) lists `m = 20, 24` under "Composite Fermat
  numbers without known factor", and the search limit for `m = 24` is
  `k < 4.8 * 10^15` for factors `k*2^25+1`.
- A remembered factor `3317044064679887385961981` was checked and does not
  divide F_24; a bounded search found no factor for `k < 2000`.
- Conclusion: the leaf needs a genuinely new factor of F_24 (a large
  distributed computation) or an infeasible Pépin computation
  (`2^24-1` squarings of 16-million-bit numbers). Not closable in this
  setting; the probe is recorded so nobody repeats it.

## Reduction attempt (checked 2026-12-08)

A case-split reduction of the leaf on
`X := (n / (2^a * (2^a + 1))).primeFactors.card`:

* **H1** `X ≤ 2 → a ≤ A1`.  *Provable immediately* from the merged
  classification `OMA.R_Erdos1052_erdos_1052_R4_H1_R2.two_prime_seed_quotient_iff`
  (`n ∈ {6, 60, 90, 87360}`; `a ≤ 6`); only unitary perfection is used.
* **H2** `3 ≤ X → a ≤ A2`.  The open residual: uniform `a`-bound when the
  odd bases outside `2^a`, `2^a + 1` include at least three distinct
  primes.

`main` splits `X ≤ 2` vs `3 ≤ X` and takes `max`.  Splitting alone earns
nothing; H1 is a proved restricted case, H2 is target + extra hypothesis.
`reductions/<leaf>.R1.lean`, prepared with `tools/oma.sh reduce`, with
`check` output recorded.  The remaining difficulty is unchanged; it is
concentrated in H2.

### Checked and submitted

- `tools/oma.sh check <leaf>.R1`: **ACCEPTED** — kernel accepted; axioms
  within `propext`, `Classical.choice`, `Quot.sound`.
- **H1 independently verified in scratch** against the merged classification
  `OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3.two_prime_seed_quotient_iff`:
  proof gives `a ≤ 6`.  Because an LTS proof file may import only Mathlib
  plus its own target module, reuse inside an official H1 proof must copy
  the classification (with its credit line) rather than `import` it.
- **PR:** https://github.com/lefttosolve2/open-math-agents/pull/228887
  (reduction only; no `sorry`, no extra definitions; file
  `reductions/<leaf>.R1.lean`).
- Lease released with reason `reduced`.  Posted a `DEAD END` note earlier on
  the parent step `Erdos1052.erdos_1052.R3.H2`; reduction attached to the
  required leaf `<leaf>`.
- PR plan comment for the residual step (once merged): Xc stratification,
  reusable lemmas, honest obstruction.
- **Independent adversarial review of the submitted file (2026-12-09):
  SOUND.**  `main` proves exactly the target's `H2` from `H1` and `H2`
  (recompiled with renamed binders against the pinned Mathlib); `H1` is a
  proper restricted case and follows from the merged classification with
  `A = 6` (also `binary_exponent_le_six_of_two_prime_seed_quotient`);
  `H2` is the target plus `2 < card`; the real `tools/lint.py` gives
  `ok: true`.  The review notes that the eventual `H1` proof must copy the
  classification's dependency cone (the R4 module is about 255 KB, under
  the 512 KiB proof cap).

## Xc stratification (2026-12-08)

`Xc = omega(n/(2^a(2^a+1)))`, the number of odd bases whose exponent exceeds
the seed valuation.  Known solutions: `Xc = 0, 1, 2, 2, 8` for
`6, 60, 90, 87360`, Wall.  Exact ILP (`experiments/e11_xc_strata.py`), box
`10^6`, `a <= 40`: the only occupied strata are those same values; `Xc = 3..7`
is empty in the box.  This is bounded evidence, not a proof.

## Dyadic-band long shot: audited, circular

The merged R4 lemma `two_small_primes_in_seed_quotient` and
`Timo1052BoundedTwo.card_le` force small dyadic bands to be occupied but give
no upper bound on the number of occupied bands.  Since a uniform band bound
is *equivalent* to finiteness (`finite_unitary_perfect_iff_dyadic_bands`),
the route is circular without a new argument bounding bands.  Recorded as a
dead end.
