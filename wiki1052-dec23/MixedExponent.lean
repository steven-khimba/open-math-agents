import Mathlib.Tactic
namespace MixedExponent1052

theorem smaller (r s : ℤ) (hs : s ≤ r-2) (hr : 5 ≤ r) :
    (r+1)*(s-1) < 2*(r-1)^2 := by
  nlinarith [mul_nonneg (show 0 ≤ r+1 by omega) (show 0 ≤ r-2-s by omega)]

theorem seven (x : ZMod 7) (h : x^2-x+1 = 0) :
    (x^3)^2-x^3+1 = 3 := by
  have hx : x^3 = -1 := by linear_combination (x+1)*h
  rw [hx]
  ring

theorem cost (i : ℕ) (hi : 1 ≤ i) : 2 ≤ i+1 := by omega

#print axioms MixedExponent1052.seven
end MixedExponent1052
