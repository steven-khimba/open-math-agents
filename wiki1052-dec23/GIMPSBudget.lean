import Mathlib.Tactic
namespace GIMPSBudget1052

theorem err_subset {ι : Type*} [DecidableEq ι] (s t : Finset ι) (f : ι → ℝ) :
    (∑ i ∈ s, f i) - (∑ i ∈ t, f i) ≤ ∑ i ∈ s ∪ t, |f i| := by
  have aux (a b : Finset ι) :
      (∑ i ∈ a ∪ b, if i ∈ a then f i else 0) = ∑ i ∈ a, f i := by
    rw [← Finset.sum_filter]
    congr 1
    ext i
    simp
  rw [← aux s t, ← aux t s, Finset.union_comm t s, ← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro i _
  split_ifs <;> simp [le_abs_self, neg_le_abs]

theorem charge (x D S : ℝ) (hx : 0 < x)
    (h : x^4 ≤ S + 13/2*x^3*D) (hs : S ≤ x^4/4) :
    3*x ≤ 26*D := by
  apply le_of_mul_le_mul_right _ (pow_pos hx 3)
  nlinarith
#print axioms err_subset
#print axioms charge
end GIMPSBudget1052
