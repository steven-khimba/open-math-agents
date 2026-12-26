import Mathlib.Tactic
namespace ReturnSurface1052

-- Expansion for the divisor nZ+T used in the Riemann-Roch argument.
theorem positive_square {zz zt tt n : ℝ} (hz : 0 ≤ zz)
    (ht : 0 < 2*n*zt+tt) : 0 < n^2*zz+2*n*zt+tt := by
  linarith [mul_nonneg (sq_nonneg n) hz]

theorem rr_growth {zz kz n : ℝ} (hz : 0 ≤ zz) (hk : kz < 0)
    (hn : 0 < n) : 0 < (n^2*zz-n*kz)/2 := by
  have h := mul_neg_of_pos_of_neg hn hk
  linarith [mul_nonneg (sq_nonneg n) hz]

-- The constant in front of the archimedean contribution is positive.
theorem negative_canonical {k d m : ℝ} (hm : 0 < m)
    (ht : k+d=1) (hd : 1+1/m ≤ d) : k < 0 := by
  linarith [one_div_pos.mpr hm]

-- Bounded fixed part against a negative definite quadratic form.
theorem pole_bound {u L gap : ℝ} (hu : 0 ≤ u) (hl : 0 ≤ L)
    (hg : 0 < gap) (hi : 0 ≤ L*u-gap*u^2) : u ≤ L/gap := by
  apply (le_div_iff₀ hg).2
  rcases hu.eq_or_lt with he|he
  · rw [← he, zero_mul]
    exact hl
  apply le_of_mul_le_mul_right _ he
  nlinarith

-- Stability of the order at a tangent component after logarithmic differentiation.
theorem log_term (n x a b : ℚ) :
    n*x*a + x*b = x*(n*a+b) := by ring

-- The shift of a polynomial in a single Euler eigenvector.
theorem euler_shift (i j m : ℚ) : (i+j)-m=(i-m)+j := by ring

-- A bounded number of negligible payments cannot exhaust the binary valuation.
theorem unpaid {a m c s r : ℝ} (ha : 0 < a) (hm : m*c ≤ 1/2)
    (hs : s ≤ m*(c*a)) (hr : s+r=a+1) : a/2 < r := by
  nlinarith [mul_le_mul_of_nonneg_right hm ha.le]

#print axioms positive_square
#print axioms rr_growth
#print axioms negative_canonical
#print axioms pole_bound
#print axioms log_term
#print axioms euler_shift
#print axioms unpaid
end ReturnSurface1052
