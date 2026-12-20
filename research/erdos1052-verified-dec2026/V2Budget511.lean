import Mathlib

/-!
# The v2-budget step with `B = 511` (`s = 1, 2` exponent classes)

With `2|S| < a+1` (the seed-card bound for `k = 2`) and `a >= 48`, the v2
budget forces some complement prime with `f_q >= 9`, hence `X_q >= 511`.
Supplies the `B = 511` complement parameter of `Abundance216B511.lean`.
-/

open scoped BigOperators

namespace Erdos1052V2Budget511

theorem exists_large_X_of_v2_budget_511
    (S T : Finset ℕ) (f X : ℕ → ℕ) (a : ℕ)
    (hdisj : Disjoint S T)
    (hfS : ∀ p ∈ S, f p = 1)
    (hbudget : ∑ p ∈ S ∪ T, f p = a + 1)
    (hSsize : 2 * S.card < a + 1)
    (hTcard : T.card ≤ 3)
    (hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + X p)
    (ha : 48 ≤ a) :
    ∃ q ∈ T, 511 ≤ X q := by
  have hsumS : ∑ p ∈ S, f p = S.card := by
    calc
      ∑ p ∈ S, f p = ∑ _p ∈ S, 1 := by
        apply Finset.sum_congr rfl
        intro p hp
        rw [hfS p hp]
      _ = S.card := by simp
  rw [Finset.sum_union hdisj, hsumS] at hbudget
  have hsumT : ∑ p ∈ T, f p = a + 1 - S.card := by omega
  have hsumT_large : 25 ≤ ∑ p ∈ T, f p := by omega
  have hex : ∃ q ∈ T, 9 ≤ f q := by
    by_contra h
    push_neg at h
    have hle : ∑ p ∈ T, f p ≤ T.card • 8 :=
      Finset.sum_le_card_nsmul T f 8 (fun p hp => by
        have hp8 := h p hp
        omega)
    have hle' : ∑ p ∈ T, f p ≤ T.card * 8 := by simpa [nsmul_eq_mul] using hle
    omega
  rcases hex with ⟨q, hqT, hfq⟩
  have hpow : 2 ^ 9 ≤ 2 ^ f q := Nat.pow_le_pow_right (by norm_num : 0 < 2) hfq
  norm_num at hpow
  have hbig : 512 ≤ 1 + X q := hpow.trans (hXf q hqT)
  exact ⟨q, hqT, by omega⟩

end Erdos1052V2Budget511

#print axioms Erdos1052V2Budget511.exists_large_X_of_v2_budget_511
