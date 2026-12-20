import Mathlib

/-!
# `|T| ≤ 3` from the exact-card-three quotient

Instantiation piece for
`ExactThreeFromBudget.power_of_two_seed_contradiction_from_budget`: the
complement `T` of the seed primes among the odd prime factors injects into the
prime factors of the seed quotient `u = n / (2^a(2^a+1))`, so `|T| ≤ ω(u) ≤ 3`.

Pure divisibility/Finset arithmetic; no unitary-perfection-specific lemmas.
-/

namespace Erdos1052CardBound

/-- If `2^a(2^a+1) | n`, every odd prime `p | n` with `p ∤ 2^a+1` divides the
    quotient `u = n / (2^a(2^a+1))`; hence `T ⊆ u.primeFactors`. -/
theorem complement_subset_quotient_primeFactors (n a u : ℕ) (T : Finset ℕ)
    (h : 2 ^ a * (2 ^ a + 1) ∣ n)
    (hu : u = n / (2 ^ a * (2 ^ a + 1)))
    (hn0 : n ≠ 0)
    (hT : ∀ p ∈ T, p.Prime ∧ p ≠ 2 ∧ p ∣ n ∧ ¬ p ∣ 2 ^ a + 1) :
    T ⊆ u.primeFactors := by
  let d := 2 ^ a * (2 ^ a + 1)
  rcases h with ⟨k, hk⟩
  have hd0 : 0 < d := by simp [d]
  have hu_eq : u = k := by
    rw [hu, hk]
    exact Nat.mul_div_right k hd0
  intro p hp
  have hpp := hT p hp
  rw [Nat.mem_primeFactors]
  refine ⟨hpp.1, ?_, ?_⟩
  · rw [hu_eq]
    have hpd : ¬ p ∣ d := by
      intro hpd
      rcases (hpp.1.dvd_mul.mp (by simpa [d] using hpd)) with hpa | hpa
      · have hp2 : p ∣ 2 := hpp.1.dvd_of_dvd_pow hpa
        have hple : p ≤ 2 := Nat.le_of_dvd (by norm_num) hp2
        have hpge : 2 ≤ p := hpp.1.two_le
        omega
      · exact hpp.2.2.2 hpa
    have hn : p ∣ d * k := by rw [← hk]; exact hpp.2.2.1
    exact (hpp.1.dvd_mul.mp hn).resolve_left hpd
  · rw [hu_eq]
    intro hk0
    rw [hk0, mul_zero] at hk
    exact hn0 (by omega)

/-- The complement has at most three elements when the exact-card-three
    quotient has at most three distinct prime factors. -/
theorem card_complement_le_three (n a u : ℕ) (T : Finset ℕ)
    (h : 2 ^ a * (2 ^ a + 1) ∣ n)
    (hu : u = n / (2 ^ a * (2 ^ a + 1)))
    (hn0 : n ≠ 0)
    (hT : ∀ p ∈ T, p.Prime ∧ p ≠ 2 ∧ p ∣ n ∧ ¬ p ∣ 2 ^ a + 1)
    (hcard : u.primeFactors.card ≤ 3) :
    T.card ≤ 3 := by
  have hsub := complement_subset_quotient_primeFactors n a u T h hu hn0 hT
  exact (Finset.card_le_card hsub).trans hcard

/-- Structural identification: `S ∪ (U \ S) = U` and disjointness, for
    `U = n.primeFactors.erase 2`. -/
theorem seed_complement_union (U S : Finset ℕ) (hsub : S ⊆ U) :
    S ∪ (U \ S) = U ∧ Disjoint S (U \ S) := by
  exact ⟨Finset.union_sdiff_of_subset hsub, Finset.disjoint_sdiff⟩

end Erdos1052CardBound

#print axioms Erdos1052CardBound.complement_subset_quotient_primeFactors
#print axioms Erdos1052CardBound.card_complement_le_three
#print axioms Erdos1052CardBound.seed_complement_union
