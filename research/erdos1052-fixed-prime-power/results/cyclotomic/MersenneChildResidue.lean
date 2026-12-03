import Mathlib

namespace UnitaryBalance

private theorem eq_zero_of_dvd_between {m n : ℤ} (hm : 0 < m) (h : m ∣ n)
    (hlo : -m < n) (hhi : n < m) : n = 0 := by
  obtain ⟨z, rfl⟩ := h
  by_cases hz : 0 ≤ z
  · have hz' : z < 1 := by
      by_contra! h
      have := mul_le_mul_of_nonneg_left h hm.le
      linarith
    have : z = 0 := by omega
    simp [this]
  · have hz' : z ≤ -1 := by omega
    have := mul_le_mul_of_nonneg_left hz' hm.le
    linarith

/-- An odd lift of either sign of a small even residue stays away from zero. -/
theorem odd_lift_abs_ge {m v u L : ℤ} (hm : 0 < m) (hv : 0 ≤ v)
    (hsize : L + v ≤ m) (hv_even : Even v) (hu : Odd u)
    (hdiv : m ∣ u - v ∨ m ∣ u + v) : L ≤ |u| := by
  by_contra! h
  obtain ⟨hlo, hhi⟩ := abs_lt.mp h
  have heven : Even u := by
    rcases hdiv with hsub | hadd
    · have hzero := eq_zero_of_dvd_between hm hsub (by linarith) (by linarith)
      rw [show u = v by linarith]
      exact hv_even
    · have hzero := eq_zero_of_dvd_between hm hadd (by linarith) (by linarith)
      rw [show u = -v by linarith]
      exact hv_even.neg
  obtain ⟨a, ha⟩ := hu
  obtain ⟨b, hb⟩ := heven
  omega

/-- The residue lower bound used after removing the most recent Mersenne child. -/
theorem mersenne_odd_lift_abs_ge {k b : ℕ} {u : ℤ} (hk : 3 ≤ k)
    (hb : 1 ≤ b) (hbk : b < k) (hu : Odd u)
    (hdiv : (2 ^ k - 1 : ℤ) ∣ u - 2 ^ b ∨ (2 ^ k - 1 : ℤ) ∣ u + 2 ^ b) :
    (2 : ℤ) ^ (k - 2) ≤ |u| := by
  have hlarge : (2 : ℤ) ≤ 2 ^ (k - 2) := by
    exact le_trans (by norm_num : (2 : ℤ) ≤ 2 ^ (1 : ℕ))
      (pow_le_pow_right₀ (by norm_num) (by omega))
  have hsmall : (2 : ℤ) ^ b ≤ 2 ^ (k - 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hk1 : k - 1 = k - 2 + 1 := by omega
  have hk2 : k = k - 2 + 2 := by omega
  have hone : (2 : ℤ) ^ (k - 1) = 2 ^ (k - 2) * 2 := by rw [hk1, pow_succ]
  have htwo : (2 : ℤ) ^ k = 2 ^ (k - 2) * 4 := by
    calc
      2 ^ k = 2 ^ ((k - 2) + 2) := congrArg (fun n : ℕ => (2 : ℤ) ^ n) hk2
      _ = 2 ^ (k - 2) * 4 := by rw [pow_add]; norm_num
  have heven : Even ((2 : ℤ) ^ b) := (by decide : Even (2 : ℤ)).pow_of_ne_zero (by omega)
  exact odd_lift_abs_ge (by linarith) (by positivity) (by linarith) heven hu hdiv

/-- An odd carry from a nonzero exponent class cannot be short. -/
theorem mersenne_carry_abs_ge {k K b n : ℕ} {u : ℤ} (hk : 3 ≤ k)
    (hb : 1 ≤ b) (hbk : b < k) (hwrap : K + b = k * n) (hu : Odd u)
    (hdiv : (2 ^ k - 1 : ℤ) ∣ 2 ^ K * u - 1 ∨ (2 ^ k - 1 : ℤ) ∣ 2 ^ K * u + 1) :
    (2 : ℤ) ^ (k - 2) ≤ |u| := by
  have hcycle : (2 ^ k - 1 : ℤ) ∣ 2 ^ (K + b) - 1 := by
    rw [hwrap, pow_mul]
    simpa using sub_dvd_pow_sub_pow ((2 : ℤ) ^ k) 1 n
  have hlift (c : ℤ) (h : (2 ^ k - 1 : ℤ) ∣ 2 ^ K * u - c) :
      (2 ^ k - 1 : ℤ) ∣ u - 2 ^ b * c := by
    have h₁ := dvd_mul_of_dvd_right h ((2 : ℤ) ^ b)
    have h₂ := dvd_mul_of_dvd_left hcycle u
    have hidentity :
        u - 2 ^ b * c = 2 ^ b * (2 ^ K * u - c) - (2 ^ (K + b) - 1) * u := by
      rw [pow_add]
      ring
    rw [hidentity]
    exact dvd_sub h₁ h₂
  apply mersenne_odd_lift_abs_ge hk hb hbk hu
  rcases hdiv with hsub | hadd
  · exact Or.inl (by simpa using hlift 1 hsub)
  · exact Or.inr (by simpa using hlift (-1) (by simpa using hadd))

end UnitaryBalance

#print axioms UnitaryBalance.mersenne_carry_abs_ge
