import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SharedPrime1052
theorem loss (b H f g u k e : ℝ)
    (hf : 0 ≤ f) (hg : 0 ≤ g) (hk : 0 ≤ k) (he : 0 ≤ e)
    (height : b-f+k-1 ≤ H)
    (abc : 2*H ≤ k+f+3*g+u+max H u+e) :
    b ≤ 2*f+3*g+u+1+e := by
  rcases le_total H u with h|h
  · rw [max_eq_right h] at abc
    linarith
  · rw [max_eq_left h] at abc
    linarith

theorem charge (exceptional : Bool) :
    (if exceptional then 1 else 2 : ℕ) +
    (if exceptional then 6 else 4 : ℕ) + 4 ≤ 11 := by
  cases exceptional <;> decide
#print axioms loss
#print axioms charge
end SharedPrime1052
