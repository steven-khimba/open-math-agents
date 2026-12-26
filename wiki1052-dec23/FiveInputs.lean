import Mathlib.Tactic
namespace FiveInputs1052

theorem suffix (x y t w b ε : ℝ)
    (large : max (t-x) (2*t-y) < w)
    (outside : ε+w ≤ t) (split : w ≤ b) :
    t+ε < min y (x+ε+b) := by
  rw [max_lt_iff] at large
  rw [lt_min_iff]
  constructor <;> linarith

theorem threshold (x y t w : ℝ)
    (large : max (t-x) (2*t-y) < w)
    (ht : 0 ≤ t) (tail : w ≤ t/2) : t/2 < x ∧ t < y := by
  rw [max_lt_iff] at large
  constructor <;> linarith

theorem nonbranch (x y t w B : ℝ)
    (large : max (t-x) (2*t-y) < w)
    (outside : B+w ≤ t) (old : y ≤ t+B) : False := by
  rw [max_lt_iff] at large
  linarith

theorem terminal (x y t w : ℝ)
    (large : max (t-x) (2*t-y) < w)
    (same : x+w ≤ t) : False := by
  rw [max_lt_iff] at large
  linarith

#print axioms suffix
#print axioms threshold
#print axioms nonbranch
#print axioms terminal
end FiveInputs1052
