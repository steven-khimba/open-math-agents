# Borrowable lemmas from unrelated problems (2026-12-09)

Searched the LTS wiki for lemmas from other problems that apply to the
two-repeated-primes work (strategy A).  Three are directly reusable.

## 1. The emission lemma already exists

`OMA.R_oeis_a376337_R1_H2_R1_H2_R1_H1_R1.prime_factor_mod_four` (decl
1261190, proved, file `reductions/oeis-a376337.R1.H2.R1.H2.R1.H1.R1.lean`):

```lean
{p a m q : ℕ} (ha : Even a) (hm : 2*m = p^a+1) (hOdd : Odd m) (hq : q ∈ m.primeFactors) : q % 4 = 1
```

This is exactly the statement needed for strategy A: if a component `p^a`
has `a` even, every odd prime factor of `p^a + 1` is `1 mod 4`.  Its proof
uses the Mathlib lemma `ZMod.mod_four_ne_three_of_sq_eq_neg_sq'`:
`y ≠ 0 → x ^ 2 = -y ^ 2 → p % 4 ≠ 3`.

`experiments/lean/Erdos1052SquareEmission.lean` re-proves it in that style
(no `sorry`, axioms `propext, Classical.choice, Quot.sound`) and adds the
corollary that matters here:

```lean
theorem cost_one_of_dvd_even_pow_add_one {p a q b : ℕ} (ha : Even a)
    (hqP : q.Prime) (hq2 : 2 < q) (hdvd : q ∣ p ^ a + 1) :
    padicValNat 2 (q ^ b + 1) = 1
```

so an even-exponent component emits only to components of dyadic cost one.

## 2. LTE for odd exponents

`OMA.R_oeis_a395746_R1.padicValNat_odd_pow_add_one` (decl 1055101, proved):

```lean
{p Q : ℕ} (hp : p.Prime) (hp2 : 2 < p) (hQ : p ∣ Q + 1) :
  ∀ d : ℕ, Odd d → padicValNat p (Q ^ d + 1) ≤ padicValNat p (Q + 1) + padicValNat p d
```

This is the valuation input for the production identity
`e_p = v_p(2^a+1) + sum_q v_p(q^{e_q}+1)` when `e_q` is odd: the supply into
`p` from an odd-exponent component is bounded by `v_p(q+1) + v_p(e_q)`.
It is the missing piece for bounding the "odd-exponent supply" in the
`R49.H3` leaves.

## 3. A `3 mod 4` factor with odd multiplicity (already in the 1052 tree)

`OMA.R_Erdos1052_erdos_1052_R1_H2_R1_H1_R1_H3_R1_H1_R3_H1_R1.odd_factor_mod_four`
(decl 877763, proved):

```lean
{L : ℕ} (hL : L % 4 = 3) : ∃ w ∈ L.primeFactors, w % 4 = 3 ∧ Odd (L.factorization w)
```

Useful for the A/B split (primes `1 mod 4` versus `3 mod 4`): a number that
is `3 mod 4` must contain a `3 mod 4` prime to odd multiplicity.

## 4. Same technique elsewhere

`OMA.R_arxiv_2604_17847_R1_H1_R2.odd_factor_mod_four` (decl 992015) proves
the analogous fact for `Nat.fib (2 * index + 1)`; it is a second instance of
the same `x^2 = -y^2` argument.

## How to use them

Per the wiki rules a proof file may import only Mathlib plus its own target
module, so these must be **copied** with their credit lines, not imported.
The credit line for each is recorded above from the wiki's `credit` field.
