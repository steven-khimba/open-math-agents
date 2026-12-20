import Mathlib

/-!
# The v2-budget step with `B = 1023` (`a >= 48`)

Companion to `V2Budget.lean`: with `a >= 48` the v2 budget forces some
complement prime to have `f_q >= 14`, hence `X_q >= 2^14 - 1 = 16383 >= 1023`.
This supplies the `B = 1023` complement parameter used by
`Abundance216.lean` / `GrowthChain.lean`.
-/

open scoped BigOperators

namespace Erdos1052V2Budget1023

theorem exists_large_X_of_v2_budget_1023
    (S T : Finset ℕ) (f X : ℕ → ℕ) (a : ℕ)
    (hdisj : Disjoint S T)
    (hfS : ∀ p ∈ S, f p = 1)
    (hbudget : ∑ p ∈ S ∪ T, f p = a + 1)
    (hSsize : 5 * S.card < a + 1)
    (hTcard : T.card ≤ 3)
    (hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + X p)
    (ha : 48 ≤ a) :
    ∃ q ∈ T, 1023 ≤ X q := by
  have hsumS : ∑ p ∈ S, f p = S.card := by
    calc
      ∑ p ∈ S, f p = ∑ _p ∈ S, 1 := by
        apply Finset.sum_congr rfl
        intro p hp
        rw [hfS p hp]
      _ = S.card := by simp
  rw [Finset.sum_union hdisj, hsumS] at hbudget
  have hsumT : ∑ p ∈ T, f p = a + 1 - S.card := by omega
  have hsumT_large : 40 ≤ ∑ p ∈ T, f p := by omega
  have hex : ∃ q ∈ T, 14 ≤ f q := by
    by_contra h
    push_neg at h
    have hle : ∑ p ∈ T, f p ≤ T.card • 13 :=
      Finset.sum_le_card_nsmul T f 13 (fun p hp => by
        have hp13 := h p hp
        omega)
    have hle' : ∑ p ∈ T, f p ≤ T.card * 13 := by simpa [nsmul_eq_mul] using hle
    omega
  rcases hex with ⟨q, hqT, hfq⟩
  have hpow : 2 ^ 14 ≤ 2 ^ f q := Nat.pow_le_pow_right (by norm_num : 0 < 2) hfq
  norm_num at hpow
  have hbig : 16384 ≤ 1 + X q := hpow.trans (hXf q hqT)
  exact ⟨q, hqT, by omega⟩

end Erdos1052V2Budget1023

#print axioms Erdos1052V2Budget1023.exists_large_X_of_v2_budget_1023
