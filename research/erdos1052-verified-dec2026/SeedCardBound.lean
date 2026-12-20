import Mathlib
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1

/-!
# Cardinality of a seed-prime layer for a power-of-two binary exponent

Bridge item 2 of `erdos1052-followup/README.md`: when `a = 2^s` and `S` is a
finset of distinct odd primes dividing `2^a + 1`, then `S.card ≤ a`.  The
argument uses only the merged order lemma
`...orderOf_two_mod_odd_prime_dvd` (each seed prime satisfies `p ≡ 1 mod 2a`)
and elementary product bounds: the product of distinct prime divisors divides
`2^a + 1`, while each factor is at least `2a + 1`.

Credit for the order lemma: @adammcarter et al. (via the merged reduction
`reductions/Erdos1052.erdos_1052.R2.H1.R1.H1.R1.H1.R1.lean`).
-/

open scoped BigOperators

namespace Erdos1052SeedCard

private theorem pow_two_factorization (s : ℕ) : (2 ^ s).factorization 2 = s := by
  rw [Nat.factorization_pow]
  simp [Nat.Prime.factorization_self Nat.prime_two]

private theorem pow_two_dvd_pred {s p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hd : p ∣ 2 ^ (2 ^ s) + 1) : 2 ^ (s + 1) ∣ p - 1 := by
  have h := (OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd
    hp hp2 hd).2.2.2.2
  simpa [pow_two_factorization, Nat.factorization_pow,
    Nat.Prime.factorization_self Nat.prime_two] using h

/-- The product of a finset of distinct primes dividing `N` itself divides `N`. -/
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

/-- At most `2^s` distinct odd primes can divide `2^(2^s) + 1`. -/
theorem seed_card_le_pow_two (S : Finset ℕ) (s : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1) : S.card ≤ 2 ^ s := by
  let t := 2 ^ s
  let N := 2 ^ t + 1
  have ht0 : 0 < t := by simp [t]
  have hS' : ∀ p ∈ S, p.Prime ∧ p ∣ N := fun p hp =>
    ⟨(hS p hp).1, by simpa [N, t] using (hS p hp).2.2⟩
  have hprod_dvd : (∏ p ∈ S, p) ∣ N := prod_primes_dvd N S hS'
  have hN0 : 0 < N := by simp [N]
  have hprod_le : (∏ p ∈ S, p) ≤ N := Nat.le_of_dvd hN0 hprod_dvd
  have hD : 2 * t = 2 ^ (s + 1) := by simp [t, pow_succ']
  have hp_ge : ∀ p ∈ S, 2 * t + 1 ≤ p := by
    intro p hp
    have hdvd := pow_two_dvd_pred (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2
    have hpos : 0 < p - 1 := by
      have hp2le : 2 ≤ p := (hS p hp).1.two_le
      omega
    have hDle : 2 * t ≤ p - 1 := Nat.le_of_dvd hpos (by simpa [hD] using hdvd)
    omega
  have hpow_le_prod : (2 * t + 1) ^ S.card ≤ ∏ p ∈ S, p := by
    calc
      (2 * t + 1) ^ S.card = ∏ _p ∈ S, (2 * t + 1) := (Finset.prod_const (2 * t + 1)).symm
      _ ≤ ∏ p ∈ S, p := Finset.prod_le_prod' hp_ge
  have hmain : (2 * t + 1) ^ S.card ≤ N := hpow_le_prod.trans hprod_le
  by_contra hnot
  have hcard : t + 1 ≤ S.card := by omega
  have hmono : (2 * t + 1) ^ (t + 1) ≤ (2 * t + 1) ^ S.card :=
    Nat.pow_le_pow_right (by omega : 0 < 2 * t + 1) hcard
  have hleN : (2 * t + 1) ^ (t + 1) ≤ N := hmono.trans hmain
  have hbase : 3 ≤ 2 * t + 1 := by omega
  have h3pow : 3 ^ (t + 1) ≤ (2 * t + 1) ^ (t + 1) :=
    Nat.pow_le_pow_left hbase (t + 1)
  have h2le3 : 2 ^ t ≤ 3 ^ t := Nat.pow_le_pow_left (by norm_num : 2 ≤ 3) t
  have hbig : N < 3 ^ (t + 1) := by
    rw [show 3 ^ (t + 1) = 3 * 3 ^ t by rw [pow_succ']]
    have h2pos : 0 < 2 ^ t := Nat.pow_pos (by norm_num : 0 < 2)
    simp only [N]
    nlinarith
  omega

end Erdos1052SeedCard

#print axioms Erdos1052SeedCard.seed_card_le_pow_two
