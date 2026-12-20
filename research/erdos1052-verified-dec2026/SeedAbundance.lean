import Mathlib

/-!
# Seed-only abundance from a small complement product

Towards bridge item 3 of `erdos1052-followup/README.md` (the `m = 1` subcase of
`../erdos1052-dec19-three-primes.md`).  The unitary reciprocal identity
`∏_{p | n} (1 + 1/X_p) = 2` (`ReciprocalProduct.lean`) is split into a seed
part `S` and a complement `T` of at most three primes.  If the complement's
product is at most `8/5`, the seed part must exceed `5/4`; logarithms then give
`∑_{p∈S} 1/X_p ≥ log(5/4) ≥ 1/5 > 93/500`, and `X_p ≥ p` upgrades this to
`∑_{p∈S} 1/p > 93/500` — exactly the abundance hypothesis of
`SeedLayerFinal.power_of_two_seed_abundance_impossible`.

The remaining arithmetic input is the `8/5` bound on the complement from the
2-adic budget and `|T| ≤ 3`.
-/

open scoped BigOperators

namespace Erdos1052AbundanceBridge

/-- `1/5 ≤ log(5/4)` from `log x ≤ x - 1` at `x = 4/5`. -/
theorem log_five_four_ge_one_fifth : (1 / 5 : ℝ) ≤ Real.log (5 / 4) := by
  have h := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < (4 / 5 : ℝ))
  rw [show (4 / 5 : ℝ) = (5 / 4 : ℝ)⁻¹ by norm_num, Real.log_inv] at h
  linarith

/-- If the full reciprocal product is 2 and the complement product is at most
`8/5`, the seed part exceeds the `93/500` abundance threshold. -/
theorem seed_abundance_of_complement
    (S T : Finset ℕ) (X : ℕ → ℝ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2)
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ 8 / 5) :
    (93 / 500 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹) := by
  have hXpS : ∀ p ∈ S, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inl hp))
  have hXpT : ∀ p ∈ T, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inr hp))
  have hSprod_pos : 0 < ∏ p ∈ S, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpS p hp
    positivity
  have hTprod_pos : 0 < ∏ p ∈ T, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpT p hp
    positivity
  rw [Finset.prod_union hdisj] at hprod
  have hSge : (5 / 4 : ℝ) ≤ ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hlog_lower : Real.log (5 / 4) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (5 / 4) ≤ Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) :=
        Real.log_le_log (by norm_num) hSge
      _ = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
        apply Real.log_prod
        intro p hp
        have hx := hXpS p hp
        positivity
      _ ≤ ∑ p ∈ S, (X p)⁻¹ := by
        apply Finset.sum_le_sum
        intro p hp
        have hx := hXpS p hp
        have h := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (X p)⁻¹)
        linarith
  have hsumX : (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := by
    linarith [log_five_four_ge_one_fifth, hlog_lower]
  calc
    (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

/-- `93/500 < log(155/128)` from the second-order logarithm bound
`2x/(x+2) <= log(1+x)` at `x = 27/128`. -/
theorem log_155_div_128_gt : (93 / 500 : ℝ) < Real.log (155 / 128) := by
  have h := Real.le_log_one_add_of_nonneg (show (0 : ℝ) ≤ 27 / 128 by norm_num)
  norm_num at h
  have hnum : (93 / 500 : ℝ) < 54 / 283 := by norm_num
  linarith

/-- Version matching the paper's `1/B` correction: the complement product may
be as large as `(8/5)*(1 + 1/B)` with `B >= 31`. -/
theorem seed_abundance_of_complement_with_large
    (S T : Finset ℕ) (X : ℕ → ℝ) (B : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2)
    (hB : 31 ≤ B)
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹)) :
    (93 / 500 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹) := by
  have hXpS : ∀ p ∈ S, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inl hp))
  have hXpT : ∀ p ∈ T, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inr hp))
  have hSprod_pos : 0 < ∏ p ∈ S, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpS p hp
    positivity
  have hTprod_pos : 0 < ∏ p ∈ T, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpT p hp
    positivity
  have hbinv : (B : ℝ)⁻¹ ≤ (31 : ℝ)⁻¹ := by
    apply inv_anti₀ (by norm_num : (0 : ℝ) < 31)
    exact_mod_cast hB
  have hT' : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (256 / 155 : ℝ) := by
    calc
      ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := hT
      _ ≤ (8 / 5) * (1 + (31 : ℝ)⁻¹) := by nlinarith
      _ = 256 / 155 := by norm_num
  rw [Finset.prod_union hdisj] at hprod
  have hSge : (155 / 128 : ℝ) ≤ ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hlog_lower : Real.log (155 / 128) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (155 / 128) ≤ Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) :=
        Real.log_le_log (by norm_num) hSge
      _ = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
        apply Real.log_prod
        intro p hp
        have hx := hXpS p hp
        positivity
      _ ≤ ∑ p ∈ S, (X p)⁻¹ := by
        apply Finset.sum_le_sum
        intro p hp
        have hx := hXpS p hp
        have h := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (X p)⁻¹)
        linarith
  have hsumX : (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := by
    linarith [log_155_div_128_gt, hlog_lower]
  calc
    (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

end Erdos1052AbundanceBridge

#print axioms Erdos1052AbundanceBridge.seed_abundance_of_complement
#print axioms Erdos1052AbundanceBridge.seed_abundance_of_complement_with_large
