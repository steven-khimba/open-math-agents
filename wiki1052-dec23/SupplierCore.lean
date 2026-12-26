import Mathlib.Tactic
namespace SupplierCore1052
open Finset
variable {α : Type*} [DecidableEq α]

theorem cut (I J N N' B : Finset α) (s c : α → ℝ)
    (pos : ∀ i ∈ N, 0 ≤ s i)
    (sub : J ⊆ I) (inside : B ∪ N' ⊆ N) (sep : Disjoint B N')
    (shortfall : ∑ i ∈ N, s i < ∑ i ∈ I, c i)
    (rest : ∑ i ∈ I \ J, c i ≤ ∑ i ∈ N', s i) :
    ∑ i ∈ B, s i < ∑ i ∈ J, c i := by
  have cmp := sum_le_sum_of_subset_of_nonneg inside
    (fun i hi _ => pos i hi)
  rw [sum_union sep] at cmp
  have partition := sum_sdiff sub (f := c)
  linarith

omit [DecidableEq α] in
theorem independent (J B : Finset α) (s c b : α → ℝ) (u : ℝ)
    (sub : B ⊆ J) (pos : ∀ i ∈ J, 0 ≤ s i)
    (rates : ∀ i ∈ J, b i = c i + s i)
    (model : ∑ i ∈ J, b i ≤ u + ∑ i ∈ B, s i) :
    ∑ i ∈ J, c i ≤ u := by
  have cmp := sum_le_sum_of_subset_of_nonneg sub
    (fun i hi _ => pos i hi)
  rw [sum_congr rfl rates, sum_add_distrib] at model
  linarith

theorem noCover (I A N Y : Finset α) (s c : α → ℝ)
    (pos : ∀ i ∈ N, 0 ≤ s i) (sub : A ⊆ I)
    (inside : Y ∪ (I \ A) ⊆ N) (sep : Disjoint Y (I \ A))
    (shortfall : ∑ i ∈ N, s i < ∑ i ∈ I, c i)
    (slow : ∀ i ∈ I \ A, c i ≤ s i)
    (linear : ∑ i ∈ A, c i ≤ ∑ i ∈ Y, s i) : False := by
  exact (not_lt_of_ge linear) (cut I A N (I \ A) Y s c pos sub inside sep
    shortfall (sum_le_sum slow))
#print axioms cut
#print axioms independent
#print axioms noCover
end SupplierCore1052
