import Mathlib

namespace UnitaryBalance

/-- A positive difference on a rational grid is at least one grid step. -/
theorem rationalGrid_pos_lower {x : ℚ} {D : ℕ} (hD : 0 < D) (hx : 0 < x)
    (hgrid : ∃ n : ℤ, x * (D : ℚ) = n) :
    1 / (D : ℚ) ≤ x := by
  have hd : 0 < (D : ℚ) := by exact_mod_cast hD
  obtain ⟨n, hn⟩ := hgrid
  have hnp : (0 : ℚ) < n := by
    rw [← hn]
    exact mul_pos hx hd
  have hn' : 0 < n := by exact_mod_cast hnp
  have h1 : (1 : ℤ) ≤ n := by omega
  apply (div_le_iff₀ hd).mpr
  rw [hn]
  exact_mod_cast h1

/-- A truncation on a rational grid that falls strictly below an integer
differs from it by at least the reciprocal of the grid denominator. -/
theorem integer_sub_truncation_grid {x : ℚ} {D : ℕ} {a : ℤ}
    (hD : 0 < D) (hpos : x < (a : ℚ))
    (hgrid : ∃ n : ℤ, x * (D : ℚ) = n) :
    1 / (D : ℚ) ≤ (a : ℚ) - x := by
  apply rationalGrid_pos_lower hD (sub_pos.mpr hpos)
  obtain ⟨n, hn⟩ := hgrid
  refine ⟨a * (D : ℤ) - n, ?_⟩
  rw [sub_mul, hn]
  push_cast
  ring

end UnitaryBalance

#print axioms UnitaryBalance.integer_sub_truncation_grid
