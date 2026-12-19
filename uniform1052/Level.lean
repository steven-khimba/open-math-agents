import Mathlib
/-! Global bound by truncation, including cyclic payments. -/
namespace Uniform1052
open Finset
variable {ι : Type*} [Fintype ι]

theorem truncate (f y : ι → ℝ) (M : ι → ι → ℝ) (S : Finset ι)
    (hm : ∀ i j, 0 ≤ M i j) (hc : ∀ j, ∑ i, M i j ≤ f j)
    (hin : ∀ j ∈ S, 0 ≤ y j) (hout : ∀ j ∉ S, y j ≤ 0) :
    0 ≤ ∑ i ∈ S, (f i * y i - ∑ j, M i j * y j) := by
  classical
  rw [sum_sub_distrib, sub_nonneg, sum_comm]
  calc
    _ ≤ ∑ j ∈ S, ∑ i ∈ S, M i j * y j := by
      rw [← sum_add_sum_compl S (fun j => ∑ i ∈ S, M i j * y j)]
      exact add_le_of_nonpos_right (sum_nonpos fun j hj => sum_nonpos fun i _ =>
        mul_nonpos_of_nonneg_of_nonpos (hm i j) (hout j (mem_compl.mp hj)))
    _ ≤ _ := by
      apply sum_le_sum
      intro j hj
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right
        ((sum_le_sum_of_subset_of_nonneg (subset_univ S) (fun i _ _ => hm i j)).trans (hc j))
        (hin j hj)

#print axioms truncate
end Uniform1052
