import Mathlib.Tactic
namespace HalfTransfer1052

theorem cancellation (g : ℝ) (hg : 0 ≤ g)
    (abc : 1-g ≤ (1/2-g)+(1/2-g)) : g = 0 := by linarith

theorem cut (A J B o j Y Q R : ℝ) (old : J*Q = A*Y-B)
    (step : j*(R+1) = o*Q) :
    (j*J)*R = (o*A)*Y - (o*B+j*J) := by
  linear_combination o * old + J * step

theorem surface (h ε b : ℝ) (pos : 0 < b)
    (bound : h ≤ 1/2+ε+h-(1/2+ε+b)) : False := by linarith

-- Rational lower bound using 7/10,7/10,1 as weights.
theorem degree (x y z d : ℝ) (hx : 0 < x) (hy : 0 < y)
    (hz : 0 < z) (hd : 2 ≤ d) (rh : x+y+z ≤ 2*d+1)
    (localBound : 1/(2*x)+1/(2*y)+1/z ≤ 2/d) : False := by
  have dp : 0 < d := by linarith
  have t : 0 < 2*d+1 := by linarith
  have lower (a b : ℝ) (ha : 0 < a) :
      2*b*(2*d+1)*(12/5) - a*(12/5)^2 ≤ (b^2/a)*(2*d+1)^2 := by
    field_simp
    nlinarith [sq_nonneg (b*(2*d+1)-a*(12/5))]
  have l : (7/10)^2/x+(7/10)^2/y+1^2/z ≤ 2/d := by
    apply le_trans _ localBound
    field_simp
    nlinarith
  have m := mul_le_mul_of_nonneg_right l (sq_nonneg (2*d+1))
  have q : (12/5)^2*(2*d+1) ≤ 2/d*(2*d+1)^2 := by
    linarith [lower x (7/10) hx, lower y (7/10) hy, lower z 1 hz]
  field_simp at q
  nlinarith

#print axioms cancellation
#print axioms cut
#print axioms surface
#print axioms degree
end HalfTransfer1052
