import Mathlib.Tactic
namespace CubicParents1052

theorem cubic (b e : ℝ) (half : 1 ≤ 2*b) (cap : 1+e*b < 3) : e < 4 := by
  by_contra! h
  nlinarith

theorem noSeed (b h : ℝ) (half : 1 ≤ 2*b) (pays : b ≤ h)
    (cap : 1+h+3*b < 3) : False := by linarith

theorem degreeGap (b l D s : ℝ) (half : 1 ≤ 2*b) (pos : 0 < l)
    (budget : b+s*l < 1) (cover : b ≤ D*l) : s < D := by
  apply lt_of_mul_lt_mul_right _ pos.le
  linarith

theorem noLinear (d f D : ℝ) (sorted : d ≤ f)
    (gap : 1+d+f < D) (intersection : D ≤ 2*d) : False := by linarith

theorem unionBound (b l D L : ℝ) (half : 1 ≤ 2*b) (pos : 0 < l)
    (cover : b ≤ D*l) (cap : (L-1)*l+3*b < 3) : L < 3*D+1 := by
  by_contra! h
  nlinarith

#print axioms cubic
#print axioms noSeed
#print axioms degreeGap
#print axioms noLinear
#print axioms unionBound
end CubicParents1052
