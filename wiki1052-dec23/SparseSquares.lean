import Mathlib.Tactic
namespace SparseSquares1052

theorem positive_multiplier {U v G c z : ℕ} (hc : 0 < c) (hg : 2 ≤ G)
    (hu : U = v+c^2) (hz : z*c=U*G) : 2*c ≤ z := by
  apply Nat.le_of_mul_le_mul_right _ hc
  rw [hz,hu]
  nlinarith [Nat.mul_le_mul_left (v+c^2) hg]

theorem size_lower {p c z d : ℕ} (h : p+c=2*d*z)
    (hc : 2*c ≤ z) (hd : 1 ≤ d) : d*z ≤ p := by
  nlinarith [Nat.mul_le_mul_right z hd]

theorem reciprocal_count {z d : ℝ} (hd : 0<d) (hz : 0<z) :
    (z/2)*(1/(d*z))=1/(2*d) := by field_simp

theorem geometric_ratio : (1:ℚ)/4 < (3/4)^3 := by norm_num

theorem tail_bound : (8:ℚ)*(1/2)^170/(1-3/4) = (1/2)^165 := by norm_num

theorem positive_gap : (1:ℚ)/2^165 < 3/10^12 := by norm_num

#print axioms positive_multiplier
#print axioms size_lower
#print axioms reciprocal_count
#print axioms geometric_ratio
#print axioms tail_bound
#print axioms positive_gap
end SparseSquares1052
