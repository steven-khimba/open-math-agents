import Mathlib
/-! Remove thin fibres until every surviving incidence has many witnesses. -/
namespace Uniform1052
open Finset
variable {α β : Type*} [DecidableEq α] [DecidableEq β]

theorem prune (S : Finset α) (T : Finset β) (F : β → Finset α) (b : β → ℕ) :
    ∃ R ⊆ S, S.card ≤ R.card + ∑ j ∈ T, b j ∧
      ∀ j ∈ T, ∀ x ∈ R, x ∈ F j → b j < (R ∩ F j).card := by
  induction T using Finset.strongInductionOn generalizing S with
  | _ T ih =>
    by_cases h : ∀ j ∈ T, ∀ x ∈ S, x ∈ F j → b j < (S ∩ F j).card
    · exact ⟨S, Subset.rfl, Nat.le_add_right _ _, h⟩
    push Not at h
    obtain ⟨i,hi,_,_,_,hc⟩ := h
    obtain ⟨R,hr,hc',hR⟩ := ih (T.erase i) (erase_ssubset hi) (S \ F i)
    refine ⟨R,hr.trans sdiff_subset,?_,?_⟩
    · have he := card_sdiff_add_card_inter S (F i)
      have hs := add_sum_erase T b hi
      omega
    · intro j hj x hx hf
      by_cases he : j = i
      · subst j
        exact False.elim ((mem_sdiff.mp (hr hx)).2 hf)
      exact hR j (mem_erase.mpr ⟨he,hj⟩) x hx hf

theorem supply {R : Finset ℕ} {d q : ℕ} (h : q ∣ d)
    (pays : ∀ x ∈ R, d ∣ x+1)
    (ledger : ℕ → ℕ → ℕ) (cap : ℕ → ℕ)
    (unit : ∀ x ∈ R, q ∣ x+1 → 1 ≤ ledger x q)
    (total : ∑ x ∈ R, ledger x q ≤ cap q) : R.card ≤ cap q := by
  calc
    _ = ∑ _x ∈ R, (1:ℕ) := by simp
    _ ≤ ∑ x ∈ R, ledger x q :=
      sum_le_sum fun x hx => unit x hx (dvd_trans h (pays x hx))
    _ ≤ _ := total
#print axioms prune
#print axioms supply
end Uniform1052
