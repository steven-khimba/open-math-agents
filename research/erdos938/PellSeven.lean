import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace E938
def p7 (t : ℤ) := 8*t^7-28*t^5+28*t^3-7*t
def intruder (t : ℤ) := (8*t^4-16*t^2+1)^2*(t^2-1)^3
/-- The extra square times cube is strictly between the last two terms. -/
theorem extra_term (t : ℤ) (ht : 2 ≤ t) :
    (p7 t-1)^2 < intruder t ∧ intruder t < (p7 t)^2-2 := by
  let u := t-2
  have hu : 0 ≤ u := sub_nonneg.mpr ht
  have h : t = u+2 := by dsimp [u]; ring
  rw [h]
  unfold p7 intruder
  constructor
  · apply sub_pos.mp
    ring_nf
    positivity
  · apply sub_pos.mp
    ring_nf
    positivity
#print axioms extra_term
end E938
