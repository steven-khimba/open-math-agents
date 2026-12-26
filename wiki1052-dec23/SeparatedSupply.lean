import Mathlib.Tactic
namespace SeparatedSupply1052

theorem pure_weight : (1 / Real.sqrt 2) / (1 - 1/4) < 1 := by
  have h : 4/3 < Real.sqrt 2 := by
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg 2]
  rw [div_lt_iff₀ (by norm_num : (0:ℝ) < 1-1/4)]
  rw [div_lt_iff₀ (by linarith : 0 < Real.sqrt 2)]
  linarith

theorem internal (x y : ℝ) (hx : 2 ≤ x) (hy : 1 ≤ y) :
    9 * (2*x+y) ≤ 5*(x+y)^2 := by
  nlinarith [sq_nonneg (x+y-3)]

theorem terminal (x y : ℝ) (hx : 1 ≤ x) (hy : 31/20 ≤ y) :
    9 * (2*x+y) < 5*(x+y)^2 := by
  nlinarith [sq_nonneg (x+y-51/20)]

theorem outside (y R : ℝ) (hy : y ≤ 31/20) (hR : R ≤ 1/100) :
    (7/11:ℝ)*y + (4/11:ℝ)*R ≤ 99/100 := by linarith

end SeparatedSupply1052
#print axioms SeparatedSupply1052.pure_weight
#print axioms SeparatedSupply1052.internal
#print axioms SeparatedSupply1052.terminal
#print axioms SeparatedSupply1052.outside
