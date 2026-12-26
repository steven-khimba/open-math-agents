import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace TransferSpread1052

theorem positiveStep (a t d m x y E : ℝ)
    (ht : 0 ≤ d*t) (hm : a*m = d*t-x+y)
    (hx : x ≤ E) (hy : -E ≤ y) (small : 2*E < a) :
    -a < a*m := by linarith

theorem rounding (a c j l s e : ℝ) (hl : 0 < l)
    (h1 : a*c ≤ 2*l*s) (h2 : l*j ≤ s)
    (he : l*e ≤ a*c+l^2*j) : e ≤ 3*s := by
  apply le_of_mul_le_mul_left _ hl
  nlinarith [mul_le_mul_of_nonneg_left h2 hl.le]

theorem obstruction (d S E B : ℝ) (hs : 16*S < d) (hp : 0 < S)
    (he : E ≤ 3*S) (hb : 2*B ≤ d) :
    2*E < d ∧ E+B < d := by constructor <;> linarith

theorem largeCase (d S : ℝ) (hd : 1 ≤ d) (h : d ≤ 16*S) :
    d+1 ≤ 32*S := by linarith

#print axioms positiveStep
#print axioms rounding
#print axioms obstruction
#print axioms largeCase
end TransferSpread1052
