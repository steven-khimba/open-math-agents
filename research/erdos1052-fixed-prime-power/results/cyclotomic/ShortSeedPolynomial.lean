import Mathlib

open Polynomial

namespace Erdos1052

/-- Either remainder of the exponent can be used to find a sparse
binomial that vanishes at the power-of-two coordinate. -/
theorem complementary_seed_binomials {R : Type*} [CommRing R]
    (x : R) (B k r : ℕ) (hr : r ≤ B) (h : x ^ (B * k + r) = -1) :
    x ^ r * (x ^ B) ^ k + 1 = 0 ∧
      (x ^ B) ^ (k + 1) + x ^ (B - r) = 0 := by
  constructor
  · rw [mul_comm, ← pow_mul, ← pow_add, h]
    simp
  · have he : B * (k + 1) = B * k + r + (B - r) := by
      rw [Nat.mul_succ]
      omega
    rw [← pow_mul, he, pow_add, h]
    ring

/-- A polynomial with a positive real root cannot divide a binomial
whose coefficients are both strictly positive. -/
theorem positive_root_excludes_binomial_factor
    (P : ℝ[X]) {x a b : ℝ} (k : ℕ)
    (hx : 0 < x) (hP : P.eval x = 0) (ha : 0 < a) (hb : 0 < b) :
    ¬ P ∣ C a * X ^ k + C b := by
  rintro ⟨Q, hQ⟩
  have h : a * x ^ k + b = 0 := by
    simpa [hP] using congrArg (eval x) hQ
  exact (by positivity : 0 < a * x ^ k + b).ne' h

end Erdos1052

#print axioms Erdos1052.complementary_seed_binomials
#print axioms Erdos1052.positive_root_excludes_binomial_factor
