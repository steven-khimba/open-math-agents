import Mathlib.Tactic
namespace TerminalPacking1052

-- Every cheap index has a different code in one of two finite boxes.
theorem packed {ι α β : Type} [Fintype α] [Fintype β]
    (s : Finset ι) (f : ι → α ⊕ β) (h : Set.InjOn f s) :
    s.card ≤ Fintype.card α + Fintype.card β := by
  classical
  simpa [Finset.card_image_of_injOn h] using
    (Finset.card_le_univ (s.image f))

-- Once at most half the rows are cheap, the expensive half pays.
theorem lower {ι : Type} (s t : Finset ι) (cost : ι → ℝ)
    (ht : t ⊆ s) (nonneg : ∀ i, 0 ≤ cost i) (T : ℝ)
    (large : ∀ i ∈ t, T ≤ cost i) :
    (t.card:ℝ) * T ≤ ∑ i ∈ s, cost i := by
  calc
    _ = ∑ _i ∈ t, T := by simp
    _ ≤ ∑ i ∈ t, cost i := Finset.sum_le_sum large
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg ht (by intros; apply nonneg)

#print axioms packed
#print axioms lower
end TerminalPacking1052
