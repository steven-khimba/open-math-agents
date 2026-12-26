import Mathlib.Tactic
namespace Follow1052

theorem growth (b h p : ℝ) (hp : p ≤ 1/8) (hb : 0 ≤ b)
    (low : b*(1-p) ≤ h+1) (large : 300 ≤ h) :
    b*(2-p) ≤ 43/20*h := by
  have := mul_nonneg hb (sub_nonneg.mpr hp)
  linarith

theorem single (z c : ℝ) (hc : 0 ≤ c) (h : c ≤ z) (hu : z ≤ 3) :
    3*(z+c)^2 ≤ z*(3+c)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ 3*z-c^2 by
    nlinarith [mul_nonneg hc (sub_nonneg.mpr h), mul_nonneg (hc.trans h) (sub_nonneg.mpr hu)])]

theorem overlap : (9:ℝ) / (3+2*(43/20)) > 1232/1000 := by
  norm_num

#print axioms growth
#print axioms single
#print axioms overlap
end Follow1052
