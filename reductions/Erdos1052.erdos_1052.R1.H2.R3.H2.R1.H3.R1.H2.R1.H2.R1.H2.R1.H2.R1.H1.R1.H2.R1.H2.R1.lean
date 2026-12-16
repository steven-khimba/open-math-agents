import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H1_R1_H2_R1

/-!
# Split the `3 ∣ n`, `7 ≤ a` branch of `H2` by parity of `a`

* `H1`: `Odd a`.
* `H2`: `Even a`.

Credit: @steven-khimba.
-/

namespace OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H1_R1_H2_R1_H2_R1

def H1 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card = 3 →
    3 ∣ n → 6 ≤ padicValNat 2 n → 7 ≤ padicValNat 2 n →
    Odd (padicValNat 2 n) → padicValNat 2 n ≤ A

def H2 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card = 3 →
    3 ∣ n → 6 ≤ padicValNat 2 n → 7 ≤ padicValNat 2 n →
    Even (padicValNat 2 n) → padicValNat 2 n ≤ A

theorem main : H1 → H2 → OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H1_R1_H2_R1.H2 := by
  rintro ⟨A1, h1⟩ ⟨A2, h2⟩
  refine ⟨max A1 A2, fun n hn ha hd hrep hcard hge hcond h3 h6 h7 => ?_⟩
  rcases Nat.even_or_odd (padicValNat 2 n) with he | ho
  · exact (h2 n hn ha hd hrep hcard hge hcond h3 h6 h7 he).trans (le_max_right _ _)
  · exact (h1 n hn ha hd hrep hcard hge hcond h3 h6 h7 ho).trans (le_max_left _ _)

end OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H1_R1_H2_R1_H2_R1
