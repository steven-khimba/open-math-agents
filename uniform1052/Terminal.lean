import Mathlib
/-! Counting terminal descriptions and converting a product gap to a leaf bound. -/
namespace Uniform1052
open Finset Real

theorem leaf_bound {A L B K : ℝ} (hL : 0 < L) (hB : 0 < B)
    (lower : exp (-K) ≤ A - 1) (upper : (A-1)*L ≤ B) :
    log L ≤ log B + K := by
  have h := (mul_le_mul_of_nonneg_right lower hL.le).trans upper
  have h' := Real.log_le_log (mul_pos (exp_pos _) hL) h
  rw [Real.log_mul (exp_pos _).ne' hL.ne', Real.log_exp] at h'
  linarith

theorem terminal_count {ι : Type*} (S : Finset ι) (c d : ι → ℕ) (C D : ℕ)
    (hc : ∀ i ∈ S, c i < C) (hd : ∀ i ∈ S, d i < D)
    (distinct : ∀ i ∈ S, ∀ j ∈ S, 2^c i * d i = 2^c j * d j → i = j) :
    S.card ≤ C*D := by
  have h : S.card ≤ ((range C) ×ˢ (range D)).card := by
    refine card_le_card_of_injOn (fun i => (c i, d i)) ?_ ?_
    · intro i hi
      exact mem_product.mpr ⟨mem_range.mpr (hc i hi),mem_range.mpr (hd i hi)⟩
    · intro i hi j hj he
      apply distinct i hi j hj
      change (c i,d i) = (c j,d j) at he
      rw [(Prod.mk.inj he).1, (Prod.mk.inj he).2]
  simpa using h
#print axioms leaf_bound
#print axioms terminal_count
end Uniform1052
