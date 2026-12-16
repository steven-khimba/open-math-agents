import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H3_R1_H1_R1_H2_R1_H2_R1

/-!
# Split the `H2` (`Even (padicValNat 2 n)`) leaf of `H3` at Wall's prime-count threshold `9`

If `n.primeFactors.card ≤ 8`, the merged classification `4 ≤ ω(n) ≤ 8 → n = 87360`
contradicts `2 < card u`; hence `9 ≤ ω(n)` remains.

Credit: @steven-khimba.
-/

namespace OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H3_R1_H1_R1_H2_R1_H2_R1_H2_R1

def H1 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    4 ≤ (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    3 ∣ n → 6 ≤ padicValNat 2 n → 7 ≤ padicValNat 2 n →
    Even (padicValNat 2 n) →
    n.primeFactors.card ≤ 8 → padicValNat 2 n ≤ A

def H2 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    4 ≤ (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    3 ∣ n → 6 ≤ padicValNat 2 n → 7 ≤ padicValNat 2 n →
    Even (padicValNat 2 n) →
    9 ≤ n.primeFactors.card → padicValNat 2 n ≤ A

theorem main : H1 → H2 → OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H3_R1_H1_R1_H2_R1_H2_R1.H2 := by
  rintro ⟨A1, h1⟩ ⟨A2, h2⟩
  refine ⟨max A1 A2, fun n hn ha hd hrep hcard hge hcond h3 h6 h7 hp => ?_⟩
  by_cases hsmall : n.primeFactors.card ≤ 8
  · exact (h1 n hn ha hd hrep hcard hge hcond h3 h6 h7 hp hsmall).trans (le_max_left _ _)
  · have h9 : 9 ≤ n.primeFactors.card := by omega
    exact (h2 n hn ha hd hrep hcard hge hcond h3 h6 h7 hp h9).trans (le_max_right _ _)

end OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H3_R1_H1_R1_H2_R1_H2_R1_H2_R1
