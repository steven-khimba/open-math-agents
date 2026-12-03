import Mathlib

namespace Erdos1052

/-- Two omitted leaves require this much additive gain, even if they later merge. -/
theorem two_leaf_cut_budget {p q seed increment : ℝ}
    (hp : 0 < p) (hq : 0 < q) (hseed : p * q ≤ seed)
    (hgain : p⁻¹ + q⁻¹ ≤ increment) :
    4 ≤ seed * increment ^ 2 := by
  have hsum : 0 ≤ p⁻¹ + q⁻¹ := by positivity
  have hdiff : 0 ≤ increment - (p⁻¹ + q⁻¹) := sub_nonneg.mpr hgain
  have hplus : 0 ≤ increment + (p⁻¹ + q⁻¹) :=
    add_nonneg (hsum.trans hgain) hsum
  have hsquare : 4 * (p⁻¹ * q⁻¹) ≤ increment ^ 2 := by
    nlinarith [sq_nonneg (p⁻¹ - q⁻¹), mul_nonneg hdiff hplus]
  calc
    4 = (p * q) * (4 * (p⁻¹ * q⁻¹)) := by
      field_simp [hp.ne', hq.ne']
    _ ≤ (p * q) * increment ^ 2 := mul_le_mul_of_nonneg_left hsquare (by positivity)
    _ ≤ seed * increment ^ 2 := mul_le_mul_of_nonneg_right hseed (sq_nonneg _)

/-- The deficit at a direct two-child fork exceeds the full packet's gap. -/
theorem direct_fork_gap {y s : ℝ} (hy : 6 ≤ y) (hs : 2 * y ≤ s) :
    (2 * y - 1) / (2 * y ^ 2 - 2 * y + 1) <
      1 - y ^ 2 / (y ^ 2 - y + 2 + s) := by
  have h2 : 0 < 2 * y ^ 2 - 2 * y + 1 := by
    nlinarith [sq_nonneg (y - 1)]
  have h1 : 0 < y ^ 2 + y + 2 := by positivity
  have hlarge : y ^ 2 + y + 2 ≤ y ^ 2 - y + 2 + s := by linarith
  have hmul : 0 ≤ y * (y - 6) := mul_nonneg (by linarith) (by linarith)
  have hsmall :
      (2 * y - 1) / (2 * y ^ 2 - 2 * y + 1) < (y + 2) / (y ^ 2 + y + 2) := by
    rw [div_lt_div_iff₀ h2 h1]
    nlinarith
  have hfrac : y ^ 2 / (y ^ 2 - y + 2 + s) ≤ y ^ 2 / (y ^ 2 + y + 2) :=
    div_le_div_of_nonneg_left (sq_nonneg _) h1 hlarge
  have hid : (y + 2) / (y ^ 2 + y + 2) = 1 - y ^ 2 / (y ^ 2 + y + 2) := by
    field_simp [h1.ne']
    ring
  linarith

/-- A seed with two roots and just one omitted edge also exits the natural window. -/
theorem two_roots_one_edge_gap {y p q : ℝ} (hy : 6 ≤ y) (hp : 0 < p) (hq : 0 < q)
    (hseed : (2 * p - 1) * q = 2 * y ^ 2 - 2 * y + 1) :
    (2 * y - 1) / (2 * y ^ 2 - 2 * y + 1) <
      1 - y ^ 2 / (y ^ 2 - y + 3 / 2 + p + (3 / 2) * q) := by
  have hgrowth : 0 ≤ y * (y - 4) := mul_nonneg (by linarith) (by linarith)
  have hsquare : (2 * y + 1 / 2) ^ 2 < (p + (3 / 2) * q) ^ 2 := by
    nlinarith [sq_nonneg (p - (3 / 2) * q)]
  have hsum : 2 * y ≤ p + (3 / 2) * q - 1 / 2 := by
    by_contra! h
    have hdiff : 0 ≤ 2 * y + 1 / 2 - (p + (3 / 2) * q) := by linarith
    have hplus : 0 ≤ 2 * y + 1 / 2 + (p + (3 / 2) * q) := by positivity
    nlinarith [mul_nonneg hdiff hplus]
  have hid : y ^ 2 - y + 2 + (p + (3 / 2) * q - 1 / 2) =
      y ^ 2 - y + 3 / 2 + p + (3 / 2) * q := by ring
  simpa only [hid] using direct_fork_gap hy hsum

end Erdos1052

#print axioms Erdos1052.two_leaf_cut_budget
#print axioms Erdos1052.direct_fork_gap
#print axioms Erdos1052.two_roots_one_edge_gap
