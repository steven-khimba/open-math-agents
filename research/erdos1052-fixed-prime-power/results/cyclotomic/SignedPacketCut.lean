import Mathlib

namespace UnitaryBalance

/-- Exact change of the integer cut defect when a new prime
consumes the terminals with the indicated child product. -/
theorem signed_packet_cut_step {a children untouched oldNumerator multiplier p : ℤ}
    (hp : p = multiplier * children - 1) :
    a * p * untouched - multiplier * oldNumerator =
      multiplier * (a * children * untouched - oldNumerator) - a * untouched := by
  rw [hp]
  ring

/-- At an overshoot the positive defect cannot be smaller than its
least residue when the untouched odd product is below the shift. -/
theorem signed_packet_overshoot_lower {a untouched oddMultiplier oldDefect d : ℤ} {b : ℕ}
    (hd : d = a * untouched - ((2 : ℤ) ^ b) * (oddMultiplier * oldDefect))
    (hpos : 0 < d) (hsmall : a * untouched < (2 : ℤ) ^ b) :
    a * untouched ≤ d := by
  by_contra! h
  have hpow : 0 < (2 : ℤ) ^ b := by positivity
  have hprod : 0 < (2 : ℤ) ^ b * (oddMultiplier * oldDefect) := by linarith
  have hodd : 1 ≤ oddMultiplier * oldDefect := by
    by_contra! h'
    have hn : oddMultiplier * oldDefect ≤ 0 := by omega
    exact (not_le_of_gt hprod) (mul_nonpos_of_nonneg_of_nonpos hpow.le hn)
  have hshift := mul_le_mul_of_nonneg_left hodd hpow.le
  rw [mul_one] at hshift
  linarith

end UnitaryBalance

#print axioms UnitaryBalance.signed_packet_cut_step
#print axioms UnitaryBalance.signed_packet_overshoot_lower
