import Mathlib

open scoped BigOperators

namespace Erdos1052

/-- The largest ordinary prime in a finite nonempty prime support remains a
factor of any denominator for its abundance. No smaller odd shift supplies it. -/
theorem largest_prime_dvd_abundance_denominator {S : Finset ℕ}
    (hne : S.Nonempty) (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2) {N D : ℕ}
    (h : D * (∏ p ∈ S, (p + 1)) = N * ∏ p ∈ S, p) :
    S.max' hne ∣ D := by
  let r := S.max' hne
  have hrMem : r ∈ S := Finset.max'_mem S hne
  have hr := (hS r hrMem).1
  have hr2 : 2 < r := lt_of_le_of_ne hr.two_le (Ne.symm (hS r hrMem).2)
  have hrRight : r ∣ N * ∏ p ∈ S, p :=
    dvd_mul_of_dvd_right (Finset.dvd_prod_of_mem id hrMem) N
  rw [← h] at hrRight
  rcases hr.dvd_mul.mp hrRight with hrD | hrProd
  · exact hrD
  · obtain ⟨p, hp, hd⟩ := (hr.prime.dvd_finsetProd_iff (fun p => p + 1)).mp hrProd
    have hle : p ≤ r := Finset.le_max' S p hp
    obtain ⟨k, hk⟩ := hd
    have hprod : r * k < r * 2 := by omega
    have hkl : k < 2 := (Nat.mul_lt_mul_left hr.pos).mp hprod
    have hkp : 0 < k := by
      by_contra hn
      have hk0 : k = 0 := by omega
      simp [hk0] at hk
    have hk1 : k = 1 := by omega
    have hOddP : Odd p := (hS p hp).1.odd_of_ne_two (hS p hp).2
    have hOddR : Odd r := hr.odd_of_ne_two (hS r hrMem).2
    rcases hOddP with ⟨a, ha⟩
    rcases hOddR with ⟨b, hb⟩
    rw [hk1, mul_one] at hk
    omega

end Erdos1052

#print axioms Erdos1052.largest_prime_dvd_abundance_denominator
