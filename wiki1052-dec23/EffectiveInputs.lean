import Mathlib.Tactic
namespace EffectiveInputs1052

theorem side (x y b ε h D v : ℝ)
    (abc : D ≥ x+y) (big : b > 1-x-y) (cut : v ≤ 1-b) :
    v < D ∧ ¬ (h ≤ 1-x+ε+h-(y+ε+b)) := by
  constructor <;> linarith

theorem smallDegree (d x y z : ℕ) (hd : d=2 ∨ d=3)
    (hx : 1 ≤ x) (hy : 1 ≤ y) (hz : 1 ≤ z)
    (ux : x ≤ d) (uy : y ≤ d) (uz : z ≤ d)
    (rh : x+y+z ≤ 2*d+1) :
    6*x*y*z ≤ d*(y*z+x*z+3*x*y) := by
  rcases hd with h|h <;> subst d <;> interval_cases x <;>
    interval_cases y <;> interval_cases z <;> norm_num at *

theorem largeDegree (x y z d : ℝ) (hx : 0 < x) (hy : 0 < y)
    (hz : 0 < z) (hd : 4 ≤ d) (rh : x+y+z ≤ 2*d+1)
    (bound : 1/(3*x)+1/(3*y)+1/z ≤ 2/d) : False := by
  have dp : 0 < d := by linarith
  have t : 0 < 2*d+1 := by linarith
  have lower (a b : ℝ) (ha : 0 < a) :
      2*b*(2*d+1)*(15/7) - a*(15/7)^2 ≤ (b^2/a)*(2*d+1)^2 := by
    field_simp
    nlinarith [sq_nonneg (b*(2*d+1)-a*(15/7))]
  have l : (4/7)^2/x+(4/7)^2/y+1^2/z ≤ 2/d := by
    apply le_trans _ bound
    field_simp
    nlinarith
  have m := mul_le_mul_of_nonneg_right l (sq_nonneg (2*d+1))
  have q : (15/7)^2*(2*d+1) ≤ 2/d*(2*d+1)^2 := by
    linarith [lower x (4/7) hx, lower y (4/7) hy, lower z 1 hz]
  field_simp at q
  nlinarith

theorem margin : (8586/10000 : ℚ)^10 * (459/100) < 1 ∧
    (875/1000 : ℚ)^10 * (379/100) < 1 := by norm_num

#print axioms side
#print axioms smallDegree
#print axioms largeDegree
#print axioms margin
end EffectiveInputs1052
