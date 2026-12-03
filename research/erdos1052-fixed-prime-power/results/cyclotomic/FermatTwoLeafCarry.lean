import Mathlib

namespace UnitaryBalance

/-- Two last gaps of the same size cannot add three bits of cancellation
when their preceding arm deficits are 1 or 3 modulo eight. -/
theorem two_leaf_equal_gap_no_three_bit_carry {x y : ℤ} {g : ℕ} (hg : 3 ≤ g)
    (hx : x % 8 = 1 ∨ x % 8 = 3) (hy : y % 8 = 1 ∨ y % 8 = 3) :
    ¬ (2 ^ (g + 3) : ℤ) ∣ (1 + 2 ^ g * x) * (1 + 2 ^ g * y) - 1 := by
  rintro ⟨z, hz⟩
  have hcancel :
      (2 : ℤ)^g * (x + y + 2 ^ g * x * y) = 2 ^ g * (8 * z) := by
    calc
      _ = (1 + 2 ^ g * x) * (1 + 2 ^ g * y) - 1 := by ring
      _ = 2 ^ (g + 3) * z := hz
      _ = _ := by rw [pow_add]; norm_num; ring
  have hsum : (8 : ℤ) ∣ x + y := by
    have hwhole : (8 : ℤ) ∣ x + y + 2 ^ g * x * y :=
      ⟨z, mul_left_cancel₀ (by positivity) hcancel⟩
    have hpow : (8 : ℤ) ∣ 2 ^ g := by
      refine ⟨2 ^ (g - 3), ?_⟩
      change (2 : ℤ) ^ g = 2 ^ (3 : ℕ) * 2 ^ (g - 3)
      rw [← pow_add, Nat.add_sub_of_le hg]
    have hterm : (8 : ℤ) ∣ 2 ^ g * x * y :=
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_left hpow x) y
    have hidentity : x + y = x + y + 2 ^ g * x * y - 2 ^ g * x * y := by ring
    rw [hidentity]
    exact dvd_sub hwhole hterm
  have hzero := Int.dvd_iff_emod_eq_zero.mp hsum
  rw [Int.add_emod] at hzero
  rcases hx with hx | hx <;> rcases hy with hy | hy <;> norm_num [hx, hy] at hzero

end UnitaryBalance

#print axioms UnitaryBalance.two_leaf_equal_gap_no_three_bit_carry
