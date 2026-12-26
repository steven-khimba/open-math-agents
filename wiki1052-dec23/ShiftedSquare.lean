import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Shifted1052

theorem eliminate (D F G X Y I J K M s : ℤ)
    (first : D*X = I+K*F) (second : F*Y = J+M*G)
    (update : K*J = I*(X+1)) :
    K*F*(Y+s) = D*X^2 + (D-K*F)*X + K*(M*G-(1-s)*F) := by
  linear_combination K*second + update - (X+1)*first

theorem nonzero (D F G X K M s : ℤ)
    (hd : D%2=1) (hx : X%2=1) (hk : K%2=0) :
    (D-K*F)*X + K*(M*G-(1-s)*F) ≠ 0 := by
  intro h
  have he := congrArg (fun z : ℤ => z%2) h
  dsimp at he
  rw [Int.add_emod, Int.mul_emod, Int.sub_emod, Int.mul_emod K F,
      Int.mul_emod K (M*G-(1-s)*F), hd, hx, hk] at he
  norm_num at he

theorem ordinary (b H f g u k e : ℝ)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (hk : 0 ≤ k) (he : 0 ≤ e)
    (height : b-f+k-1 ≤ H)
    (abc : 2*H ≤ 2*f+3*g+u+k+max H u+e) :
    b ≤ 3*f+3*g+u+1+e := by
  rcases le_total H u with h|h
  · rw [max_eq_right h] at abc
    linarith
  · rw [max_eq_left h] at abc
    linarith

#print axioms eliminate
#print axioms nonzero
#print axioms ordinary
end Shifted1052
