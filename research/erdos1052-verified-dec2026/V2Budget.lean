import Mathlib

/-!
# The v2-budget step: one large complement prime

Formalises the arithmetic core of `../erdos1052-dec19-three-primes.md`
(§"Where the large prime is forced") as a purely arithmetic lemma.  With
`f_p = padicValNat 2 (1 + p^(v_p(n)))` and `X_p = p^(v_p(n))`, the v2 budget
`sum_{p in S ∪ T} f_p = a + 1`, seed primes contributing exactly one
(`f_p = 1` on `S`), `|S| < (a+1)/5`, and `|T| ≤ 3`, some complement prime has
`f_q ≥ 5`, hence (from `2^{f_q} ≤ 1 + X_q`) `X_q ≥ 31`.

This supplies the `∃ q ∈ T, B ≤ X_q` hypothesis (`B = 31` for `a ≥ 16`) of
`ExactThreeInstantiation.power_of_two_seed_contradiction_corrected`.
-/

open scoped BigOperators

namespace Erdos1052V2Budget

/-- From the v2 budget, some complement prime has `X_q ≥ 31`. -/
theorem exists_large_X_of_v2_budget
    (S T : Finset ℕ) (f : ℕ → ℕ) (X : ℕ → ℕ) (a : ℕ)
    (hdisj : Disjoint S T)
    (hfS : ∀ p ∈ S, f p = 1)
    (hbudget : ∑ p ∈ S ∪ T, f p = a + 1)
    (hSsize : 5 * S.card < a + 1)
    (hTcard : T.card ≤ 3)
    (hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + X p)
    (ha : 16 ≤ a) :
    ∃ q ∈ T, 31 ≤ X q := by
  have hsumS : ∑ p ∈ S, f p = S.card := by
    calc
      ∑ p ∈ S, f p = ∑ _p ∈ S, 1 := by
        apply Finset.sum_congr rfl
        intro p hp
        rw [hfS p hp]
      _ = S.card := by simp
  rw [Finset.sum_union hdisj, hsumS] at hbudget
  have hsumT : ∑ p ∈ T, f p = a + 1 - S.card := by omega
  have hsumT_large : 13 < ∑ p ∈ T, f p := by omega
  have hex : ∃ q ∈ T, 5 ≤ f q := by
    by_contra h
    push_neg at h
    have hle : ∑ p ∈ T, f p ≤ T.card • 4 :=
      Finset.sum_le_card_nsmul T f 4 (fun p hp => by
        have hp4 := h p hp
        omega)
    have hle' : ∑ p ∈ T, f p ≤ T.card * 4 := by simpa [nsmul_eq_mul] using hle
    omega
  rcases hex with ⟨q, hqT, hfq⟩
  have hpow : 2 ^ 5 ≤ 2 ^ f q := Nat.pow_le_pow_right (by norm_num : 0 < 2) hfq
  norm_num at hpow
  have h32 : 32 ≤ 1 + X q := hpow.trans (hXf q hqT)
  exact ⟨q, hqT, by omega⟩

end Erdos1052V2Budget

#print axioms Erdos1052V2Budget.exists_large_X_of_v2_budget
