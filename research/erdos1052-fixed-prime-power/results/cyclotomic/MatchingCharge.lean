import Mathlib

namespace Erdos1052

/-- Two seed-closure identities combine to an exact balance when their
charges fill the available exponent and the abundance lies between 1 and 4. -/
theorem matching_charge_balance
    {q r a b c J j binaryNumerator coreNumerator B C : ℕ}
    (hBinary : binaryNumerator = 2 ^ b * q ^ J * B)
    (hCore : coreNumerator = 2 ^ c * q ^ j * C)
    (hCharge : J + j = r)
    (hLower : 2 ^ a * (q ^ r * B * C) < binaryNumerator * coreNumerator)
    (hUpper : binaryNumerator * coreNumerator < 4 * (2 ^ a * (q ^ r * B * C))) :
    binaryNumerator * coreNumerator = 2 ^ (a + 1) * (q ^ r * B * C) := by
  let M := q ^ r * B * C
  have hProduct : binaryNumerator * coreNumerator = 2 ^ (b + c) * M := by
    dsimp [M]
    rw [hBinary, hCore, ← hCharge, pow_add, pow_add]
    ac_rfl
  change 2 ^ a * M < binaryNumerator * coreNumerator at hLower
  change binaryNumerator * coreNumerator < 4 * (2 ^ a * M) at hUpper
  rw [hProduct] at hLower hUpper ⊢
  have hlo : a < b + c := by
    by_contra hn
    have hle : b + c ≤ a := by omega
    exact (not_le_of_gt hLower)
      (Nat.mul_le_mul_right M (Nat.pow_le_pow_right (by decide) hle))
  have hhi : b + c < a + 2 := by
    by_contra hn
    have hle : a + 2 ≤ b + c := by omega
    have hge := Nat.mul_le_mul_right M (Nat.pow_le_pow_right (by decide : 0 < 2) hle)
    rw [pow_add] at hge
    norm_num at hge
    exact (not_le_of_gt hUpper) (by simpa [mul_assoc, mul_comm, mul_left_comm] using hge)
  rw [show b + c = a + 1 by omega]

end Erdos1052

#print axioms Erdos1052.matching_charge_balance
