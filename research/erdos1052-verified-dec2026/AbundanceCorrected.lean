import Mathlib

/-!
# Corrected abundance lemma: the exact unitary product identity

`ReciprocalProduct.lean` proves that the odd-prime reciprocal product of a
unitary perfect number equals `2*2^a/(2^a+1) = 2 - 2/(2^a+1)`, not exactly 2.
This file shows the `2^{-a}` correction does not affect the `93/500` abundance
threshold when `a ≥ 16`, so the conditional contradictions in
`ExactThreeFrontier.lean` can be instantiated with the exact identity.
-/

open scoped BigOperators

namespace Erdos1052AbundanceCorrected

private theorem log_one_plus_x_gt : (93 / 500 : ℝ) < Real.log (1 + (27 / 128 - 1 / 40000 : ℝ)) := by
  have h := Real.le_log_one_add_of_nonneg (show (0 : ℝ) ≤ 27 / 128 - 1 / 40000 by norm_num)
  norm_num at h ⊢
  linarith

/-- Abundance with the corrected product lower bound `2 - 2^{-a}` (`a ≥ 16`)
and the paper's `(8/5)(1+1/B)` complement bound (`B ≥ 31`). -/
theorem seed_abundance_of_complement_corrected
    (S T : Finset ℕ) (X : ℕ → ℝ) (B a : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (ha : 16 ≤ a) (hB : 31 ≤ B)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤ ∏ p ∈ S ∪ T, (1 + (X p)⁻¹))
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
  have hpow : (65536 : ℝ) ≤ (2 : ℝ) ^ a := by
    have hmono : (2 : ℝ) ^ 16 ≤ (2 : ℝ) ^ a := by
      exact pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (by exact_mod_cast ha)
    norm_num at hmono ⊢
    exact hmono
  have hinv2a : ((2 : ℝ) ^ a)⁻¹ ≤ (1 / 65536 : ℝ) := by
    have h := inv_anti₀ (by norm_num : (0 : ℝ) < 65536) hpow
    norm_num at h ⊢
    exact h
  rw [Finset.prod_union hdisj] at hprod
  have hA_lower : (155 / 256 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hdelta : (1 + (27 / 128 - 1 / 40000 : ℝ)) ≤
      (155 / 256 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) := by
    nlinarith
  have hA_ge : (1 + (27 / 128 - 1 / 40000 : ℝ)) ≤ ∏ p ∈ S, (1 + (X p)⁻¹) :=
    hdelta.trans hA_lower
  have hlogA : (93 / 500 : ℝ) < Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) := by
    have hmono := Real.log_le_log (by norm_num : (0 : ℝ) < 1 + (27 / 128 - 1 / 40000)) hA_ge
    linarith [log_one_plus_x_gt, hmono]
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
  have hsumX : (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := lt_of_lt_of_le hlogA hlog_sum
  calc
    (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

/-- The exact odd-part product `2*2^a/(2^a+1)` dominates the corrected lower
    bound `2 - 2^{1-a}` used above. -/
theorem odd_product_lower_bound (a : ℕ) :
    (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤
      (2 * (2 : ℝ) ^ a) / ((2 : ℝ) ^ a + 1) := by
  have hx : (0 : ℝ) < (2 : ℝ) ^ a := by positivity
  have hden : (0 : ℝ) < (2 : ℝ) ^ a + 1 := by positivity
  have hrewrite : (2 * (2 : ℝ) ^ a) / ((2 : ℝ) ^ a + 1) =
      2 - 2 / ((2 : ℝ) ^ a + 1) := by
    field_simp
    ring
  rw [hrewrite]
  simp only [div_eq_mul_inv]
  have hle : (2 : ℝ) ^ a ≤ (2 : ℝ) ^ a + 1 := by linarith
  have hinv := inv_anti₀ hx hle
  nlinarith

end Erdos1052AbundanceCorrected

#print axioms Erdos1052AbundanceCorrected.seed_abundance_of_complement_corrected
#print axioms Erdos1052AbundanceCorrected.odd_product_lower_bound
