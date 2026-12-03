import Mathlib

namespace UnitaryBalance

theorem odd_power_sum_prime_factor
    {x y exponent multiplier p : ℕ}
    (hx : 2 ≤ x) (hy : 0 < y) (hm : 0 < multiplier)
    (odd_exponent : Odd exponent) (prime : Nat.Prime p)
    (factorization : p = multiplier * (x ^ exponent + y ^ exponent)) :
    exponent = 1 ∧ multiplier = 1 ∧ p = x + y := by
  have sum_dvd : x + y ∣ x ^ exponent + y ^ exponent :=
    odd_exponent.nat_add_dvd_pow_add_pow x y
  have prime_dvd : x + y ∣ p := by
    rw [factorization]
    exact dvd_trans sum_dvd (dvd_mul_left _ _)
  have sum_eq : x + y = p :=
    (Nat.dvd_prime_two_le prime (by omega)).mp prime_dvd
  have exponent_pos : 0 < exponent := odd_exponent.pos
  have unscaled_le : x ^ exponent + y ^ exponent ≤ p := by
    rw [factorization]
    simpa using Nat.mul_le_mul_right (x ^ exponent + y ^ exponent) (show 1 ≤ multiplier by omega)
  have exponent_eq : exponent = 1 := by
    by_contra hn
    have x_lt : x < x ^ exponent := by
      simpa using (pow_lt_pow_right₀ (show 1 < x by omega) (show 1 < exponent by omega))
    have y_le : y ≤ y ^ exponent := by
      simpa using (pow_le_pow_right₀ (show 1 ≤ y by omega) (show 1 ≤ exponent by omega))
    omega
  have multiplier_eq : multiplier = 1 := by
    by_contra hne
    have bound := Nat.mul_le_mul_right (x + y) (show 2 ≤ multiplier by omega)
    simp only [exponent_eq, pow_one] at factorization
    omega
  exact ⟨exponent_eq, multiplier_eq, sum_eq.symm⟩

private theorem mod17_odd_power_one_small :
    ∀ (r : Fin 16) (z : ZMod 17), r.val % 2 = 1 → z ^ r.val = 1 → z = 1 := by
  decide

theorem mod17_odd_power_injective {exponent : ℕ} (odd_exponent : Odd exponent)
    {x y : ZMod 17} (power_eq : x ^ exponent = y ^ exponent) : x = y := by
  let _ : Fact (Nat.Prime 17) := ⟨by decide⟩
  have exponent_pos : 0 < exponent := odd_exponent.pos
  by_cases hy : y = 0
  · rw [hy, zero_pow exponent_pos.ne'] at power_eq
    by_cases hx : x = 0
    · exact hx.trans hy.symm
    · exact (pow_ne_zero _ hx power_eq).elim
  · let z := x / y
    have z_power : z ^ exponent = 1 := by
      dsimp [z]
      rw [div_pow, power_eq, div_self (pow_ne_zero _ hy)]
    have z_nonzero : z ≠ 0 := by
      intro hz
      rw [hz, zero_pow exponent_pos.ne'] at z_power
      exact zero_ne_one z_power
    have z_period : z ^ 16 = 1 := ZMod.pow_card_sub_one_eq_one z_nonzero
    let r : Fin 16 := ⟨exponent % 16, Nat.mod_lt _ (by decide)⟩
    have r_odd : r.val % 2 = 1 := by
      obtain ⟨k, hk⟩ := odd_exponent
      dsimp [r]
      omega
    have factor_exponent : exponent = r.val + 16 * (exponent / 16) := by
      dsimp [r]
      omega
    have reduced : z ^ r.val = 1 := by
      calc
        z ^ r.val = z ^ r.val * (z ^ 16) ^ (exponent / 16) := by rw [z_period, one_pow, mul_one]
        _ = z ^ exponent := by rw [← pow_mul, ← pow_add, ← factor_exponent]
        _ = 1 := z_power
    have hz : z = 1 := mod17_odd_power_one_small r z r_odd reduced
    exact (div_eq_one_iff_eq hy).mp hz

end UnitaryBalance

#print axioms UnitaryBalance.odd_power_sum_prime_factor
#print axioms UnitaryBalance.mod17_odd_power_injective
