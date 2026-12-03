import Mathlib

open scoped BigOperators

namespace UnitaryBalance

/-- Subtracting a finite sum of masses gives a lower bound for the product
of their complements. -/
theorem one_sub_mass_le_prod_complements {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (h0 : ∀ i ∈ s, 0 ≤ w i) (h1 : ∀ i ∈ s, w i ≤ 1) :
    1 - ∑ i ∈ s, w i ≤ ∏ i ∈ s, (1 - w i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hsa : 0 ≤ w a := h0 a (Finset.mem_insert_self a s)
    have hcap : w a ≤ 1 := h1 a (Finset.mem_insert_self a s)
    have hsum : 0 ≤ ∑ i ∈ s, w i :=
      Finset.sum_nonneg fun i hi => h0 i (Finset.mem_insert_of_mem hi)
    have hrest := ih (fun i hi => h0 i (Finset.mem_insert_of_mem hi))
      (fun i hi => h1 i (Finset.mem_insert_of_mem hi))
    rw [Finset.sum_insert ha, Finset.prod_insert ha]
    calc
      1 - (w a + ∑ i ∈ s, w i) ≤ (1 - w a) * (1 - ∑ i ∈ s, w i) := by
        nlinarith only [mul_nonneg hsa hsum]
      _ ≤ (1 - w a) * ∏ i ∈ s, (1 - w i) :=
        mul_le_mul_of_nonneg_left hrest (sub_nonneg.mpr hcap)

/-- One normalized neutral root is the product of its normalized children
minus its own dyadic monomial. The total subtree mass still bounds the loss. -/
theorem normalizedNeutralRoot_mass {ι : Type*} (s : Finset ι) (w value : ι → ℝ)
    (mark : ℝ) (h0 : ∀ i ∈ s, 0 ≤ w i) (h1 : ∀ i ∈ s, w i ≤ 1)
    (hvalue : ∀ i ∈ s, 1 - w i ≤ value i) :
    1 - ((∑ i ∈ s, w i) + mark) ≤ (∏ i ∈ s, value i) - mark := by
  have hprod :=
    Finset.prod_le_prod (fun i hi => sub_nonneg.mpr (h1 i hi)) hvalue
  have h := (one_sub_mass_le_prod_complements s w h0 h1).trans hprod
  linarith

end UnitaryBalance

#print axioms UnitaryBalance.normalizedNeutralRoot_mass
