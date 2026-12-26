import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SquareGap1052

theorem eliminate (D F G X Y I J K M : ℤ)
    (first : D*X = I+K*F) (second : F*Y = J+M*G)
    (update : K*J = I*(X+1)) :
    K*F*Y = D*X^2 + (D-K*F)*X + K*(M*G-F) := by
  linear_combination K*second + update - (X+1)*first

theorem nextBase (b h r j f g W : ℝ)
    (hb : 0 < b) (hr : r ≤ 557/1000*b)
    (cost : 2*f+g ≤ 4/10*b) (hj : j ≤ f)
    (hw : W ≤ b/1000)
    (abc : 995/1000*b ≤ r+h+f+g) : j+W < h := by linarith

theorem impossible (b H f g e : ℝ) (hb : 0 < b)
    (cost : 4*f+2*g ≤ 8/10*b)
    (height : b-f-1 ≤ H) (hf : 0 ≤ f)
    (error : e+1 ≤ b/100)
    (abc : 998/1000*H ≤ 3*f+2*g+e) : False := by linarith

#print axioms eliminate
#print axioms nextBase
#print axioms impossible
end SquareGap1052
