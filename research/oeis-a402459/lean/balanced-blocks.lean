import Mathlib

namespace TernaryBalancedBlocks

/-- An odd valuation in the difference of two squares cannot have
its full prime power divide either square. -/
theorem odd_valuation_survives {p r b y : ℕ} (hp : p.Prime)
    (hr : r ≠ 0) (hb : b ≠ 0) (hy : y ≠ 0)
    (hshift : y^2 = b^2+r) (hodd : Odd (r.factorization p)) :
    ¬ p^(r.factorization p) ∣ b^2 := by
  intro hdiv
  let e := r.factorization p
  have he : e % 2 = 1 := Nat.odd_iff.mp hodd
  have hrdiv : p^e ∣ r :=
    (hp.pow_dvd_iff_le_factorization hr).mpr (by rfl)
  have hydiv : p^e ∣ y^2 := by
    rw [hshift]
    exact dvd_add hdiv hrdiv
  have hbe := (hp.pow_dvd_iff_le_factorization (pow_ne_zero 2 hb)).mp hdiv
  have hye := (hp.pow_dvd_iff_le_factorization (pow_ne_zero 2 hy)).mp hydiv
  simp only [Nat.factorization_pow, Finsupp.smul_apply, nsmul_eq_mul] at hbe hye
  have hbnext : p^(e+1) ∣ b^2 := by
    apply (hp.pow_dvd_iff_le_factorization (pow_ne_zero 2 hb)).mpr
    simp only [Nat.factorization_pow, Finsupp.smul_apply, nsmul_eq_mul]
    change e ≤ 2 * b.factorization p at hbe
    omega
  have hynext : p^(e+1) ∣ y^2 := by
    apply (hp.pow_dvd_iff_le_factorization (pow_ne_zero 2 hy)).mpr
    simp only [Nat.factorization_pow, Finsupp.smul_apply, nsmul_eq_mul]
    omega
  have hnext := Nat.dvd_sub hynext hbnext
  rw [hshift, Nat.add_sub_cancel_left] at hnext
  have hcontra := (hp.pow_dvd_iff_le_factorization hr).mp hnext
  change e+1 ≤ e at hcontra
  omega

private def repunit (t : ℕ) : ℕ := (3^t-1)/2

set_option maxRecDepth 10000 in
set_option maxHeartbeats 1000000 in
private theorem check_small_blocks :
    ∀ t : Fin 6,
      (t.val = 1 ∨ t.val = 2 ∨ t.val = 5) →
      ∀ b : Fin 172,
      3^(2*t.val-1) ≤ b.val^2 →
      b.val^2 ≤ repunit (2*t.val) →
      repunit t.val ∣ b.val^2 →
      ∀ y : Fin 244, y.val^2 ≠ b.val^2 + repunit (2*t.val) := by
  decide

/-- The three block lengths left by the odd-part classification
are impossible even when only the size and divisibility are used. -/
theorem small_block_width_excluded {t b y : ℕ}
    (ht : t = 1 ∨ t = 2 ∨ t = 5)
    (hlow : 3^(2*t-1) ≤ b^2) (hhigh : b^2 ≤ (3^(2*t)-1)/2)
    (hdiv : (3^t-1)/2 ∣ b^2) (hshift : y^2 = b^2 + (3^(2*t)-1)/2) :
    False := by
  have ht6 : t < 6 := by omega
  have hrepbound : (3^(2*t)-1)/2 < 172^2 := by
    rcases ht with rfl | rfl | rfl <;> decide
  have hb172 : b < 172 := by
    by_contra! h
    have hsq := Nat.pow_le_pow_left h 2
    omega
  have hy244 : y < 244 := by
    by_contra! h
    have hsq := Nat.pow_le_pow_left h 2
    omega
  exact check_small_blocks ⟨t, ht6⟩ ht ⟨b, hb172⟩ hlow hhigh hdiv ⟨y, hy244⟩ hshift

end TernaryBalancedBlocks

#print axioms TernaryBalancedBlocks.odd_valuation_survives
#print axioms TernaryBalancedBlocks.small_block_width_excluded
