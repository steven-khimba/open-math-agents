import Mathlib

/-!
# `5|S| < a+1` and the seed congruence bound

Instantiation pieces for
`ExactThreeFromBudget.power_of_two_seed_contradiction_from_budget`:
* the order congruence `2^(s+1) | p-1` (`s >= 4`) forces `p >= 33`;
* hence the product of the distinct seed primes is at least `33^|S| >= 2^(5|S|)`,
  while it divides `2^a+1 < 2^(a+1)`, giving `5|S| < a+1`.

`prod_primes_dvd` below is copied from `SeedCardBound.lean` (same author).
-/

open scoped BigOperators

namespace Erdos1052SeedSize

private theorem prod_primes_dvd (N : ℕ) (S : Finset ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ N) : (∏ p ∈ S, p) ∣ N := by
  classical
  revert hS
  induction S using Finset.induction_on with
  | empty =>
      intro hS
      simp
  | @insert a T haT ih =>
      intro hS
      rw [Finset.prod_insert haT]
      have haN : a ∣ N := (hS a (by simp)).2
      have hT : ∀ p ∈ T, p.Prime ∧ p ∣ N := fun p hp => hS p (by simp [hp])
      have hTN : (∏ p ∈ T, p) ∣ N := ih hT
      have hcop : a.Coprime (∏ p ∈ T, p) := by
        rw [Nat.coprime_prod_right_iff]
        intro p hp
        exact (Nat.coprime_primes (hS a (by simp)).1 (hT p hp).1).2 (by
          intro heq
          subst heq
          exact haT hp)
      exact hcop.mul_dvd_of_dvd_of_dvd haN hTN

/-- `2^(s+1) | p-1` with `s >= 4` and `p >= 2` forces `p >= 33`. -/
theorem prime_ge_33_of_pow_dvd_pred {s p : ℕ} (hs : 4 ≤ s) (hp : 2 ≤ p)
    (h : 2 ^ (s + 1) ∣ p - 1) : 33 ≤ p := by
  have hpos : 0 < p - 1 := by omega
  have hle : 2 ^ (s + 1) ≤ p - 1 := Nat.le_of_dvd hpos h
  have h32 : 2 ^ 5 ≤ 2 ^ (s + 1) := Nat.pow_le_pow_right (by norm_num : 0 < 2) (by omega)
  norm_num at h32
  omega

/-- `5|S| < a+1` for a set of distinct primes dividing `2^a+1`, all at least 33. -/
theorem seed_card_bound (S : Finset ℕ) (a : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ 2 ^ a + 1)
    (hlarge : ∀ p ∈ S, 33 ≤ p) (ha : 1 ≤ a) :
    5 * S.card < a + 1 := by
  have hprod_dvd : (∏ p ∈ S, p) ∣ 2 ^ a + 1 := prod_primes_dvd (2 ^ a + 1) S hS
  have hNpos : 0 < 2 ^ a + 1 := by positivity
  have hprod_le : (∏ p ∈ S, p) ≤ 2 ^ a + 1 := Nat.le_of_dvd hNpos hprod_dvd
  have h33pow : (33 : ℕ) ^ S.card ≤ ∏ p ∈ S, p := by
    calc
      (33 : ℕ) ^ S.card = ∏ _p ∈ S, 33 := (Finset.prod_const (33 : ℕ)).symm
      _ ≤ ∏ p ∈ S, p := Finset.prod_le_prod' hlarge
  have h32pow : (32 : ℕ) ^ S.card ≤ (33 : ℕ) ^ S.card :=
    Nat.pow_le_pow_left (by norm_num : (32 : ℕ) ≤ 33) S.card
  have h2pow : 2 ^ (5 * S.card) ≤ ∏ p ∈ S, p := by
    calc
      2 ^ (5 * S.card) = (32 : ℕ) ^ S.card := by
        rw [show (32 : ℕ) = 2 ^ 5 by norm_num, ← pow_mul]
      _ ≤ (33 : ℕ) ^ S.card := h32pow
      _ ≤ ∏ p ∈ S, p := h33pow
  have hlt : 2 ^ a + 1 < 2 ^ (a + 1) := by
    rw [pow_succ']
    have hpowgt1 : 1 < 2 ^ a := by
      have hmono := Nat.pow_le_pow_right (by norm_num : 0 < 2) ha
      norm_num at hmono
      omega
    nlinarith
  have h2pow_lt : 2 ^ (5 * S.card) < 2 ^ (a + 1) :=
    (h2pow.trans hprod_le).trans_lt hlt
  exact (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h2pow_lt

end Erdos1052SeedSize

#print axioms Erdos1052SeedSize.prime_ge_33_of_pow_dvd_pred
#print axioms Erdos1052SeedSize.seed_card_bound
