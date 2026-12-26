import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SeedChildren1052

theorem odd_two (w r : ℕ) (hw : 3 ≤ w) (hr : 81 ≤ 4*r) :
    81 ≤ w^2*r := by
  have a : 4 ≤ w^2 := by nlinarith
  exact le_trans hr (Nat.mul_le_mul_right _ a)

theorem odd_one (w r : ℕ) (hw : 1 ≤ w) (hr : 81 ≤ 4*r) :
    81 ≤ 4*w^2*r := by
  have a : 1 ≤ w^2 := by nlinarith
  nlinarith [Nat.mul_le_mul_right r a]

theorem singleton (x : ℕ) (hx : x % 8 = 7) : 7 ≤ x := by omega

theorem forbid (j : ℕ) (hj : j % 7 = 4) :
    (12*j+1) % 7 = 0 := by omega

theorem charge (w : ℕ) (hw : 3 ≤ w) :
    81 ≤ w^2 * 9 := by nlinarith

#print axioms odd_two
#print axioms odd_one
#print axioms singleton
#print axioms forbid
#print axioms charge
end SeedChildren1052
