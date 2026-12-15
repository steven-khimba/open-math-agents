import Mathlib.Tactic

namespace Erdos1052CarrierCongruence

/-- The elementary congruence behind a carrier split of a binary transfer. -/
theorem carrier_congruence {b C a D G D0 : ℕ}
    (hb : 1 ≤ b) (hC : 1 ≤ C) (ha : a = b + C - 1)
    (hbinary : 2 ^ b = D + G) (hD0D : D0 ∣ D)
    (hD0seed : D0 ∣ 2 ^ a + 1) :
    D0 ∣ 2 ^ (C - 1) * G + 1 := by
  have hsplit : 2 ^ a + 1 =
      (2 ^ (C - 1) * D) + (2 ^ (C - 1) * G + 1) := by
    rw [ha]
    have hsum : b + C - 1 = (C - 1) + b := by omega
    rw [hsum, pow_add, hbinary]
    ring
  have hcarrier : D0 ∣ 2 ^ (C - 1) * D :=
    dvd_mul_of_dvd_right hD0D _
  rw [hsplit] at hD0seed
  exact (Nat.dvd_add_iff_right (m := 2 ^ (C - 1) * D)
    (n := 2 ^ (C - 1) * G + 1) hcarrier).mpr hD0seed

/-- A positive carrier divisor is bounded by twice the carried remainder. -/
theorem carrier_le {b C a D G D0 : ℕ}
    (hb : 1 ≤ b) (hC : 1 ≤ C) (ha : a = b + C - 1)
    (hbinary : 2 ^ b = D + G) (hD0D : D0 ∣ D)
    (hD0seed : D0 ∣ 2 ^ a + 1) (_hD0 : 0 < D0) (hG : 0 < G) :
    D0 ≤ 2 ^ C * G := by
  have hcongr := carrier_congruence hb hC ha hbinary hD0D hD0seed
  have hbound : D0 ≤ 2 ^ (C - 1) * G + 1 :=
    Nat.le_of_dvd (by omega) hcongr
  have hCsplit : C = (C - 1) + 1 := by omega
  have htwice : 2 ^ C * G = 2 * (2 ^ (C - 1) * G) := by
    have hpow : 2 ^ C = 2 ^ ((C - 1) + 1) := congrArg (2 ^ ·) hCsplit
    rw [hpow, pow_succ]
    ring
  rw [htwice]
  have hpositive : 1 ≤ 2 ^ (C - 1) * G :=
    Nat.succ_le_iff.mpr (Nat.mul_pos (pow_pos (by norm_num) _) hG)
  omega

end Erdos1052CarrierCongruence
