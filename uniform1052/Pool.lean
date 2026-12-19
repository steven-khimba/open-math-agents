import Mathlib
/-! Multiplicity-sensitive accounting in a closed group. -/
namespace Uniform1052
open Finset
variable {ι : Type*} [Fintype ι]

theorem pool (f u e a : ι → ℝ) (M : ι → ι → ℝ)
    (col : ∀ j, u j = f j - ∑ i, M i j)
    (row : ∀ i, a i = f i * e i - ∑ j, M i j * e j) :
    ∑ j, u j * e j = ∑ i, a i := by
  simp_rw [col, row, sub_mul, sum_mul, sum_sub_distrib]
  rw [sum_comm (f := fun j i => M i j * e j)]

theorem excess (u e : ι → ℝ) (T : Finset ι) (m ε B : ℝ)
    (hu : ∀ i, 0 ≤ u i) (he : ∀ i, 0 ≤ e i)
    (hm : 0 ≤ m) (ht : ∀ i ∈ T, m ≤ u i ∧ ε ≤ e i)
    (budget : ∑ i, u i * e i ≤ B) :
    (T.card : ℝ) * (m*ε) ≤ B := by
  calc
    _ = ∑ _i ∈ T, m*ε := by simp
    _ ≤ ∑ i ∈ T, u i * e i := sum_le_sum fun i hi =>
      (mul_le_mul_of_nonneg_left (ht i hi).2 hm).trans
        (mul_le_mul_of_nonneg_right (ht i hi).1 (he i))
    _ ≤ ∑ i, u i * e i := sum_le_sum_of_subset_of_nonneg (subset_univ T)
      (fun i _ _ => mul_nonneg (hu i) (he i))
    _ ≤ B := budget

#print axioms pool
#print axioms excess
end Uniform1052
