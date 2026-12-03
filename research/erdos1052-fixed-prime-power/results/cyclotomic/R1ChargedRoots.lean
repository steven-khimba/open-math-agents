import Mathlib

namespace Erdos1052

private def signedPower (q h : ℕ) : ZMod q :=
  if h % 4 = 0 then 2 ^ h else -(2 ^ h)

theorem r1_divided_minus_one_17 :
    ∀ h : Fin 8, (h.val % 4 = 0 ∨ h.val % 4 = 1) →
      let x := signedPower 17 h.val
      2 * x ^ 2 + 2 * x + 1 ≠ -5 := by
  decide

theorem r1_divided_minus_one_53 :
    ∀ h : Fin 52, (h.val % 4 = 0 ∨ h.val % 4 = 1) →
      (2 * h.val + 1) % 13 ≠ 0 →
      let x := signedPower 53 h.val
      2 * x ^ 2 + 2 * x + 1 ≠ -5 := by
  decide

theorem r1_exponent_lift_starts :
    (2 : ℕ) ^ 8 % 17 ^ 2 = 256 ∧ (2 : ℕ) ^ 52 % 53 ^ 2 = 1909 := by
  decide

end Erdos1052

#print axioms Erdos1052.r1_divided_minus_one_17
#print axioms Erdos1052.r1_divided_minus_one_53
#print axioms Erdos1052.r1_exponent_lift_starts
