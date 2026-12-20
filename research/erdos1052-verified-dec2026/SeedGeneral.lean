import Mathlib
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1

/-!
# Seed congruences for a general binary exponent `a = 2^s * m` (`m` odd)

Extends the power-of-two-exponent lemmas of `SeedIndexLayer.lean` to every
exponent class: for seed primes `p | 2^a+1`, the order lemma
`...orderOf_two_mod_odd_prime_dvd` gives `2^(a.factorization 2 + 1) | p-1`,
and `a.factorization 2 = s` when `m` is odd.  Hence `2^(s+1) | p-1`, so the
same injective progression index `j` with `(2*2^s)(j p + 1) <= p` exists.
Combined with `SeedSize.seed_card_bound` (which is already general in `a`)
this gives `5|S| < a+1` for every `16 | a` (i.e. `s >= 4`).

Credit for the order lemma: @adammcarter et al.
-/

open scoped BigOperators

namespace Erdos1052SeedGeneral

/-- The 2-adic valuation of the exponent `2^s * m` is `s` for odd `m`. -/
theorem factorization_two_of_pow_mul_odd (s m : ℕ) (hm : Odd m) :
    (2 ^ s * m).factorization 2 = s := by
  rcases hm with ⟨k, hk⟩
  have hm0 : m ≠ 0 := by omega
  have hnot : ¬ 2 ∣ m := by
    intro hd
    rcases hd with ⟨c, hc⟩
    omega
  rw [Nat.factorization_mul (by positivity) hm0, Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd hnot]
  simp [Nat.factorization_pow, Nat.Prime.factorization_self Nat.prime_two]

/-- `2^(s+1) | p-1` for an odd prime divisor of `2^(2^s*m)+1` with `m` odd. -/
theorem pow_two_dvd_pred_general {s m p : ℕ} (hm : Odd m) (hp : p.Prime)
    (hp2 : p ≠ 2) (hd : p ∣ 2 ^ (2 ^ s * m) + 1) :
    2 ^ (s + 1) ∣ p - 1 := by
  have h := (OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd
    hp hp2 hd).2.2.2.2
  simpa [factorization_two_of_pow_mul_odd s m hm] using h

/-- Injective progression indices for the seed layer of a general exponent. -/
theorem seed_index_layer_general (S : Finset ℕ) (s m : ℕ) (hm : Odd m)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s * m) + 1) :
    ∃ j : ℕ → ℕ, Set.InjOn j (S : Set ℕ) ∧
      ∀ p ∈ S, (2 * 2 ^ s) * (j p + 1) ≤ p := by
  let D := 2 ^ (s + 1)
  have hD : D = 2 * 2 ^ s := by simp [D, pow_succ']
  have hD0 : 0 < D := by simp [D]
  let j : ℕ → ℕ := fun p => (p - 1) / D - 1
  have hDvd : ∀ p ∈ S, D ∣ p - 1 := by
    intro p hp
    simpa [D] using pow_two_dvd_pred_general hm (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2
  have hpos : ∀ p ∈ S, 0 < p - 1 := by
    intro p hp
    have hp2le : 2 ≤ p := (hS p hp).1.two_le
    omega
  have hDle : ∀ p ∈ S, D ≤ p - 1 := by
    intro p hp
    exact Nat.le_of_dvd (hpos p hp) (hDvd p hp)
  have hdiv : ∀ p ∈ S, (p - 1) / D * D = p - 1 := by
    intro p hp
    exact Nat.div_mul_cancel (hDvd p hp)
  have hquot : ∀ p ∈ S, 1 ≤ (p - 1) / D := by
    intro p hp
    exact (Nat.le_div_iff_mul_le hD0).2 (by simpa using hDle p hp)
  have hj : ∀ p ∈ S, j p + 1 = (p - 1) / D := by
    intro p hp
    have hq := hquot p hp
    dsimp [j]
    omega
  refine ⟨j, ?_, ?_⟩
  · intro p hp q hq heq
    have hpge : 2 ≤ p := (hS p hp).1.two_le
    have hqge : 2 ≤ q := (hS q hq).1.two_le
    have hquot_eq : (p - 1) / D = (q - 1) / D := by
      rw [← hj p hp, ← hj q hq, heq]
    have hsub : p - 1 = q - 1 := by
      calc
        p - 1 = (p - 1) / D * D := (hdiv p hp).symm
        _ = (q - 1) / D * D := by rw [hquot_eq]
        _ = q - 1 := hdiv q hq
    omega
  · intro p hp
    have heq : D * (j p + 1) = p - 1 := by
      rw [hj p hp]
      simpa [Nat.mul_comm] using (hdiv p hp)
    rw [← hD, heq]
    omega

end Erdos1052SeedGeneral

#print axioms Erdos1052SeedGeneral.factorization_two_of_pow_mul_odd
#print axioms Erdos1052SeedGeneral.pow_two_dvd_pred_general
#print axioms Erdos1052SeedGeneral.seed_index_layer_general
