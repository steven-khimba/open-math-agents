import Mathlib.Tactic
namespace TwoReturns1052

-- A branch with b vertices and at most two selected payments.
theorem vertices (b marks loss : ℕ) (hm : marks ≤ 2)
    (hu : b ≤ marks+loss) (hl : 1 ≤ loss) : b ≤ 3*loss := by omega

-- A marked exponent contributes once to every surviving monomial or not at all.
theorem subset_error {ι : Type*} (s : Finset ι) (h n : ι → ℝ)
    (d N : ℝ) :
    |d*(∑ i ∈ s, h i) - N*(∑ i ∈ s, n i)| ≤
      ∑ i ∈ s, |d*h i - N*n i| := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  exact Finset.abs_sum_le_sum_abs _ _

-- The two-term exponent in the local estimate implies the cube-root loss.
theorem cube (x loss C : ℝ) (hx : 0 < x)
    (h : x^3 / 2 ≤ C*x^2*loss) : x ≤ 2*C*loss := by
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hx)
  nlinarith

#print axioms vertices
#print axioms subset_error
#print axioms cube
end TwoReturns1052
