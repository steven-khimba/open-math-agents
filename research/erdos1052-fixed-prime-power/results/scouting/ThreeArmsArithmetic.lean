import Mathlib

/-! The exact parity calculation for a three-arm signed-word lift. -/

namespace Erdos1052

/-- At the next binary position, the change in the product of three odd
prefixes depends only on the sum of the three new bits. -/
theorem three_word_lift {s a b c : ℕ} (u v w : ℕ)
    (hs : Even s) (ha : Odd a) (hb : Odd b) (hc : Odd c) :
    (a + s*u) * (b + s*v) * (c + s*w) ≡
      a*b*c + s*(u+v+w) [MOD 2*s] := by
  obtain ⟨k, rfl⟩ := hs
  obtain ⟨x, rfl⟩ := ha
  obtain ⟨y, rfl⟩ := hb
  obtain ⟨z, rfl⟩ := hc
  let base := (2*x+1)*(2*y+1)*(2*z+1) + (k+k)*(u+v+w)
  let error := u*(2*y*z+y+z) + v*(2*x*z+x+z) + w*(2*x*y+x+y) +
    k*(u*v*(2*z+1) + u*w*(2*y+1) + v*w*(2*x+1) + (k+k)*u*v*w)
  have heq : (2*x+1+(k+k)*u) * (2*y+1+(k+k)*v) * (2*z+1+(k+k)*w) =
      base + (2*(k+k))*error := by
    dsimp [base, error]
    ring
  change _ ≡ base [MOD 2*(k+k)]
  rw [heq]
  exact Nat.add_modEq_left_iff.mpr (dvd_mul_right _ _)

end Erdos1052

#print axioms Erdos1052.three_word_lift
