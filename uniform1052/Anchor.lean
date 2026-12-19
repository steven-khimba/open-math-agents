import Mathlib
/-! Cost accounting for components with more than one incoming tree. -/
namespace Uniform1052
open Finset
theorem sum_le_product {ι : Type*} (S : Finset ι) (d : ι → ℕ)
    (hd : ∀ i ∈ S, 2 ≤ d i) :
    ∑ i ∈ S, d i ≤ ∏ i ∈ S, d i := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a S ha ih =>
    rw [sum_insert ha, prod_insert ha]
    have h := hd a (mem_insert_self _ _)
    have hS : ∀ i ∈ S, 2 ≤ d i := fun i hi => hd i (mem_insert_of_mem hi)
    rcases S.eq_empty_or_nonempty with h0 | ⟨i,hi⟩
    · simp [h0]
    have ht : 2 ≤ ∑ j ∈ S, d j := (hS i hi).trans
      (single_le_sum (f := d) (fun j _ => Nat.zero_le _) hi)
    have hp := ih hS
    have hm := Nat.mul_le_mul_left (d a) hp
    nlinarith [Nat.mul_le_mul_left (d a) ht, Nat.mul_le_mul_right (∑ j ∈ S, d j) h]

theorem component_cost {δ z : ℝ} (hδ : 0 < δ)
    {ι : Type*} (S : Finset ι) (b c : ι → ℝ)
    (h : ∀ i ∈ S, 1 ≤ δ * b i) (hc : ∀ i ∈ S, 0 ≤ c i)
    (hz : ∑ i ∈ S, b i * c i ≤ z) :
    ∑ i ∈ S, c i ≤ δ * z := by
  calc
    _ ≤ ∑ i ∈ S, δ * (b i * c i) := by
      apply sum_le_sum
      intro i hi
      rw [← mul_assoc]
      exact le_mul_of_one_le_left (hc i hi) (h i hi)
    _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left hz hδ.le

#print axioms sum_le_product
#print axioms component_cost
end Uniform1052
