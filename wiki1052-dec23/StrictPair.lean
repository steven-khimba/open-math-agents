import Mathlib.Tactic
namespace StrictPair1052

theorem seedTransfer (D d h m : ℝ) (pos : 0 < m)
    (roots : D ≤ 2*d) (first : h ≤ D/m) : h ≤ 2*(d/m) := by
  rw [← mul_div_assoc]
  exact first.trans (div_le_div_of_nonneg_right roots pos.le)

theorem reserve (s t b R : ℝ) (cap : R ≤ 3) (extra : 0 < b)
    (budget : s+b ≤ R-2) (concentration : t = 1) : s < t := by linarith

theorem seeded (R h H b : ℝ) (half : 1 ≤ 2*b)
    (power : 3*b ≤ H) (strict : b < h) (bound : 1+h+H ≤ R) :
    3 < R := by linarith

theorem unseeded (R H b D L l : ℝ) (half : 1 ≤ 2*b)
    (power : 3*b ≤ H) (cover : b < D*l) (pos : 0 < l)
    (roots : 2*D+2 ≤ L) (bound : 1+(L-2)*l+H-b ≤ R) :
    3 < R := by
  have := mul_nonneg (sub_nonneg.mpr roots) pos.le
  linarith

#print axioms seedTransfer
#print axioms reserve
#print axioms seeded
#print axioms unseeded
end StrictPair1052
