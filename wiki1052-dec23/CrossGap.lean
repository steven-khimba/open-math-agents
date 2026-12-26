import Mathlib.Tactic
namespace CrossGap1052

theorem odd_balance (A B x y : ℝ)
    (hx : A-B ≤ x) (hy : B-A ≤ y) (px : 0 ≤ x) (py : 0 ≤ y) :
    |A-B| ≤ x+y := by
  rw [abs_le]
  constructor <;> linarith

theorem odd_loss (A B x y : ℝ)
    (hx : A-B ≤ x) (hy : B-A/3 ≤ y) (px : 0 ≤ x) :
    (A+B)/3 ≤ x+y := by linarith

theorem even_loss (A B x y : ℝ)
    (hx : A ≤ x) (hy : 2*B/3-A ≤ y) (py : 0 ≤ y) :
    2*(A+B)/5 ≤ x+y := by linarith

theorem even_both (A B x y : ℝ)
    (hx : A ≤ x) (hy : 2*B/3-A/3 ≤ y) :
    2*(A+B)/3 ≤ x+y := by linarith

#print axioms odd_balance
#print axioms odd_loss
#print axioms even_loss
#print axioms even_both
end CrossGap1052
