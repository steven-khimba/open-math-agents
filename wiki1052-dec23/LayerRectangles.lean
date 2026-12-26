import Mathlib.Tactic
namespace LayerRectangles1052

-- Signed block indicators factor on the Boolean cube, with no bound on dimension.
theorem corners {ι : Type*} [Fintype ι] [DecidableEq ι] (f : ι → Bool → ℤ) :
    (∑ x : ι → Bool, ∏ i, (if x i then -(f i true) else f i false)) =
      ∏ i, (f i false - f i true) := by
  classical
  let g (i : ι) (b : Bool) : ℤ := if b then -(f i true) else f i false
  change (∑ x : ι → Bool, ∏ i, g i (x i)) = _
  rw [← Fintype.prod_sum]
  apply Finset.prod_congr rfl
  intro i _
  simp [g, sub_eq_add_neg, add_comm]

theorem signed_indicator (a b : ℤ) (ha : a=0 ∨ a=1) (hb : b=0 ∨ b=1) :
    |a-b| ≤ 1 ∧ (a≠b → |a-b|=1) := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> norm_num

theorem leading_survives (first tail noise scale : ℝ)
    (hs : 0 < scale) (hf : 3*scale/4 ≤ |first|)
    (ht : |tail| ≤ scale/3) (hn : |noise| ≤ scale/12) :
    scale/3 ≤ |first+tail+noise| ∧ first+tail+noise ≠ 0 := by
  rcases le_total 0 first with h|h
  · rw [abs_of_nonneg h] at hf
    have hu := neg_le_abs tail
    have hv := neg_le_abs noise
    constructor
    · linarith [le_abs_self (first+tail+noise)]
    · linarith
  · rw [abs_of_nonpos h] at hf
    have hu := le_abs_self tail
    have hv := le_abs_self noise
    constructor
    · linarith [neg_le_abs (first+tail+noise)]
    · linarith

-- The parity count keeps a positive fraction when the smallest exponent is bounded.
theorem parity (T m rem : ℝ) (hm : 0 < m)
    (hr : rem*m ≤ T*(m-2)) : T/m ≤ (T-rem)/2 := by
  rw [div_le_iff₀ hm]
  nlinarith

#print axioms corners
#print axioms signed_indicator
#print axioms leading_survives
#print axioms parity
end LayerRectangles1052

namespace LayerRectangles1052
-- Two different choices of rectangles cancel every prescribed component.
theorem equal_vectors {α β : Type*} [Fintype α] [Fintype β]
    (V : α → β) (h : Fintype.card β < Fintype.card α) :
    ∃ x y, x ≠ y ∧ V x = V y := by
  by_contra! hne
  have inj : Function.Injective V := by
    intro x y heq
    by_contra hxy
    exact hne x y hxy heq
  exact (not_le_of_gt h) (Fintype.card_le_of_injective V inj)

theorem separation (a rest scale : ℝ) (hs : 0 < scale)
    (ha : scale/3 ≤ |a|) (hu : |a| ≤ 2*scale)
    (hr : |rest| ≤ 2*scale/1023) :
    0 < |a+rest| ∧ |a+rest| ≤ 3*scale := by
  constructor
  · have h := abs_add_le (a+rest) (-rest)
    rw [add_neg_cancel_right, abs_neg] at h
    linarith
  · linarith [abs_add_le a rest]

#print axioms equal_vectors
#print axioms separation
end LayerRectangles1052
