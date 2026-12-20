import Mathlib
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1

/-!
# Seed-prime progression indices for a power-of-two binary exponent

This is a verified Lean step towards the exact-card-three branch of Erdős 1052
(`erdos1052-dec19-three-primes.md`, `erdos1052-followup/README.md`).  There,
`a = t*m` with `t` the power of two dividing `a`; for `m = 1` the primes of the
seed `2^a + 1 = 2^t + 1` have order `2t`, hence satisfy `p ≡ 1 mod 2t`.  The
reciprocal-sum lemma `Erdos1052ThreePrime.power_of_two_odd_part_excluded` needs
an injective index function `j` with `2t*(j p + 1) ≤ p`, and a cardinality bound
`S.card ≤ t`.  This file supplies the index function (bridge item 1 of the
follow-up README) from the merged order lemma
`OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd`.

Credit for the order lemma: @adammcarter et al. (via the merged reduction
`reductions/Erdos1052.erdos_1052.R2.H1.R1.H1.R1.H1.R1.lean`).
-/

open scoped BigOperators

namespace Erdos1052SeedIndex

private theorem pow_two_factorization (s : ℕ) : (2 ^ s).factorization 2 = s := by
  rw [Nat.factorization_pow]
  simp [Nat.Prime.factorization_self Nat.prime_two]

/-- For an odd prime `p ∣ 2^(2^s) + 1`, `2^(s+1) = 2*2^s` divides `p - 1`. -/
private theorem pow_two_dvd_pred {s p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hd : p ∣ 2 ^ (2 ^ s) + 1) : 2 ^ (s + 1) ∣ p - 1 := by
  have h := (OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd
    hp hp2 hd).2.2.2.2
  simpa [pow_two_factorization, Nat.factorization_pow,
    Nat.Prime.factorization_self Nat.prime_two] using h

/-- Every seed prime has a distinct positive index in the progression
`1 + (2*2^s)*j`, and `2*(2^s)*(j p + 1) ≤ p`. -/
theorem seed_index_layer (S : Finset ℕ) (s : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1) :
    ∃ j : ℕ → ℕ, Set.InjOn j (S : Set ℕ) ∧
      ∀ p ∈ S, (2 * 2 ^ s) * (j p + 1) ≤ p := by
  let D := 2 ^ (s + 1)
  have hD : D = 2 * 2 ^ s := by simp [D, pow_succ']
  have hD0 : 0 < D := by simp [D]
  let j : ℕ → ℕ := fun p => (p - 1) / D - 1
  have hDvd : ∀ p ∈ S, D ∣ p - 1 := by
    intro p hp
    simpa [D] using pow_two_dvd_pred (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2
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

end Erdos1052SeedIndex

#print axioms Erdos1052SeedIndex.seed_index_layer
