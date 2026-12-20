import Mathlib

/-!
# The `0.216` abundance bound for `a >= 48` (`B >= 511`)

Companion to `AbundanceCorrected.lean`: with the paper's larger complement parameter `B >= 511` (valid when `a >= 48`, see
`../erdos1052-dec19-three-primes.md`), the seed reciprocal sum exceeds
`27/125 = 0.216`. This is the input to
`Erdos1052GrowthRestriction.exponent_growth_restriction`.

Structure: complement product `<= (8/5)(1+1/B) <= 4096/2555`, so the seed
product is at least `(2555/4096)(2 - 2^{1-a})`; the second-order log bound
`2x/(x+2) <= log(1+x)` at `x = 507/2048 - 1/1000000` gives
`27/125 < log(2555/2048 - eps)`, and `X_p >= p` finishes.
-/

open scoped BigOperators

namespace Erdos1052Abundance216B511

private theorem log_bound : (27 / 125 : ℝ) <
    Real.log (1 + (507 / 2048 - 1 / 1000000 : ℝ)) := by
  have h := Real.le_log_one_add_of_nonneg
    (show (0 : ℝ) ≤ 507 / 2048 - 1 / 1000000 by norm_num)
  have hratio : (27 / 125 : ℝ) <
      2 * (507 / 2048 - 1 / 1000000) / ((507 / 2048 - 1 / 1000000) + 2) := by
    norm_num
  linarith

/-- `27/125 < sum_{p in S} 1/p` with the corrected product and the `1023`
    complement bound. -/
theorem seed_abundance_216_B511 (S T : Finset ℕ) (X : ℕ → ℝ) (B a : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (ha : 48 ≤ a) (hB : 511 ≤ B)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤ ∏ p ∈ S ∪ T, (1 + (X p)⁻¹))
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹)) :
    (27 / 125 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹) := by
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
  have hbinv : (B : ℝ)⁻¹ ≤ (511 : ℝ)⁻¹ := by
    apply inv_anti₀ (by norm_num : (0 : ℝ) < 511)
    exact_mod_cast hB
  have hT' : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (4096 / 2555 : ℝ) := by
    calc
      ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := hT
      _ ≤ (8 / 5) * (1 + (511 : ℝ)⁻¹) := by nlinarith
      _ = 4096 / 2555 := by norm_num
  have hpow : (2 : ℝ) ^ 48 ≤ (2 : ℝ) ^ a := by
    exact pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (by exact_mod_cast ha)
  have hinv2a : ((2 : ℝ) ^ a)⁻¹ ≤ (1 / (2 : ℝ) ^ 48 : ℝ) := by
    have h := inv_anti₀ (by positivity : (0 : ℝ) < (2 : ℝ) ^ 48) hpow
    simpa using h
  rw [Finset.prod_union hdisj] at hprod
  have hA_lower : (2555 / 4096 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hdelta : (1 + (507 / 2048 - 1 / 1000000 : ℝ)) ≤
      (2555 / 4096 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) := by
    nlinarith
  have hA_ge : (1 + (507 / 2048 - 1 / 1000000 : ℝ)) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := hdelta.trans hA_lower
  have hlogA : (27 / 125 : ℝ) < Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) := by
    have hmono := Real.log_le_log
      (by norm_num : (0 : ℝ) < 1 + (507 / 2048 - 1 / 1000000)) hA_ge
    linarith [log_bound, hmono]
  have hlog_sum : Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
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
  have hsumX : (27 / 125 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := lt_of_lt_of_le hlogA hlog_sum
  calc
    (27 / 125 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

end Erdos1052Abundance216B511

#print axioms Erdos1052Abundance216B511.seed_abundance_216_B511
