import Mathlib

namespace UnitaryBalance

private theorem odd_multiple_in_window (B d : ℕ) (hd : 0 < d) :
    ∃ j < 2 * d, ∃ m, Odd m ∧ B + j = d * m := by
  let q := B / (2 * d)
  let r := B % (2 * d)
  have hr : r < 2 * d := Nat.mod_lt _ (by omega)
  have hb : r + 2 * d * q = B := Nat.mod_add_div _ _
  by_cases h : r ≤ d
  · refine ⟨d - r, by omega, 2 * q + 1, ⟨q, rfl⟩, ?_⟩
    have := show B + (d - r) = 2 * d * q + d by omega
    rw [this]
    ring
  · refine ⟨3 * d - r, by omega, 2 * (q + 1) + 1, ⟨q + 1, rfl⟩, ?_⟩
    have := show B + (3 * d - r) = 2 * d * q + 3 * d by omega
    rw [this]
    ring

/-- A Fermat divisor of the normalized deficit plus one forces a composite
candidate in the first two-d labels of a neutral unit run. -/
theorem fermat_deficit_dvd_unit_rung {p B delta d : ℕ} (hpos : 0 < p) (hd : 0 < d)
    (hlabel : p + delta = 2 ^ B) (hdiv : 2 ^ d + 1 ∣ delta + 1) :
    ∃ j < 2 * d, 2 ^ d + 1 ∣ 1 + 2 ^ j * (p - 1) := by
  obtain ⟨j, hj, m, hm, hindex⟩ := odd_multiple_in_window B d hd
  refine ⟨j, hj, ?_⟩
  have hpow : 2 ^ d + 1 ∣ 1 + (2 : ℕ) ^ (B + j) := by
    rw [hindex, pow_mul]
    simpa [Nat.add_comm] using hm.nat_add_dvd_pow_add_pow (x := (2 : ℕ)^d) (y := 1)
  have hscaled : 2 ^ d + 1 ∣ (2 : ℕ) ^ j * (delta + 1) := hdiv.mul_left _
  apply (Nat.dvd_add_iff_left hscaled).mpr
  convert hpow using 1
  have hsum : (p - 1) + (delta + 1) = 2 ^ B := by omega
  calc
    1 + 2 ^ j * (p - 1) + 2 ^ j * (delta + 1) =
        1 + 2 ^ j * ((p - 1) + (delta + 1)) := by ring
    _ = 1 + 2 ^ (B + j) := by rw [hsum, pow_add, mul_comm ((2 : ℕ)^j)]

theorem no_prime_unit_tail_with_fermat_deficit {p B delta d h : ℕ}
    (hd : 0 < d) (hp : 2 ^ d + 1 < p) (hlabel : p + delta = 2 ^ B)
    (hdiv : 2 ^ d + 1 ∣ delta + 1) (hlen : 2 * d - 1 ≤ h) :
    ¬ ∀ j ≤ h, (1 + 2 ^ j * (p - 1)).Prime := by
  intro hall
  have hp0 : 0 < p := lt_trans (by positivity : 0 < (2 : ℕ)^d + 1) hp
  obtain ⟨j, hj, hfac⟩ := fermat_deficit_dvd_unit_rung hp0 hd hlabel hdiv
  have hprime := hall j (by omega)
  have htop : p ≤ 1 + 2 ^ j * (p - 1) := by
    have hone : 1 ≤ (2 : ℕ)^j := Nat.one_le_pow _ _ (by decide)
    have hgrow := Nat.mul_le_mul_right (p - 1) hone
    simp only [one_mul] at hgrow
    omega
  rcases hprime.eq_one_or_self_of_dvd _ hfac with hone | heq
  · have hpositive : 0 < (2 : ℕ) ^ d := by positivity
    omega
  · omega

end UnitaryBalance

#print axioms UnitaryBalance.no_prime_unit_tail_with_fermat_deficit
