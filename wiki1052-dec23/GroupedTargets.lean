import Mathlib.Tactic
namespace GroupedTargets1052

-- If every projection has an earlier witness, their union covers the row.
theorem fresh_block {ι β τ : Type} [DecidableEq ι] [Fintype β]
    (R : Finset τ) (block : τ → β) (earlier : ι → Prop) (U : ι → Finset τ)
    (h : ∀ J : Finset ι, J.card ≤ Fintype.card β →
        (∀ i ∈ J, earlier i) → ∃ q ∈ R, ∀ i ∈ J, q ∉ U i) :
    ∃ b : β, ¬ ∃ i, earlier i ∧ ∀ q ∈ R, block q = b → q ∈ U i := by
  by_contra! hbad
  choose f hf using hbad
  obtain ⟨q,hq,hmiss⟩ := h (Finset.univ.image f)
    (by simpa using (Finset.card_image_le (s := Finset.univ) (f := f))) (by
      intro i hi
      obtain ⟨b,_,rfl⟩ := Finset.mem_image.mp hi
      exact (hf b).1)
  exact hmiss (f (block q)) (Finset.mem_image_of_mem _ (Finset.mem_univ _))
    ((hf (block q)).2 q hq rfl)

theorem code_count {α : Type} [Fintype α] {K L : ℕ}
    (code : α → Fin K × (Fin L → Bool)) (h : Function.Injective code) :
    Fintype.card α ≤ K * 2^L := by
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective code h

theorem matching_count {m t K L : ℕ} (h : m - t ≤ K * 2^L) :
    m ≤ t + K * 2^L := by omega

#print axioms fresh_block
#print axioms code_count
#print axioms matching_count
end GroupedTargets1052
