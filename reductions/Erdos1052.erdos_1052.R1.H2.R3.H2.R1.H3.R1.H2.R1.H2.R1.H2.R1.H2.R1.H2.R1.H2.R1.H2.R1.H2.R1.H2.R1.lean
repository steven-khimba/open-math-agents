import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1

/-!
# Add Graham's terminal-prime constraints on the surviving Frei branch of `H2`

Split on the conjunction of:
* the smallest odd prime factor, when simple, is Mersenne (`p + 1 = 2^c`);
* the largest prime factor is supplied by `2^a + 1` or a repeated odd prime power.
Both hold for every unitary perfect number, so the failure case is impossible.

Credit: @steven-khimba.
-/

namespace OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1

def H1 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card = 3 →
    ¬ 3 ∣ n → Even (padicValNat 2 n) → 50 ≤ padicValNat 2 n →
    (∀ p ∈ n.primeFactors, p ≠ 2 → p ^ n.factorization p % 3 = 1) →
    (∀ q ∈ n.primeFactors.erase 2, 7 ≤ q ^ n.factorization q ∧ q ^ n.factorization q % 6 = 1) →
    ¬ ((∀ n p : ℕ, Erdos1052.IsUnitaryPerfect n → p ∈ n.primeFactors → p ≠ 2 → (∀ q ∈ n.primeFactors, q ≠ 2 → p ≤ q) → n.factorization p = 1 → ∃ c : ℕ, p + 1 = 2 ^ c) ∧ (∀ n P : ℕ, Erdos1052.IsUnitaryPerfect n → P ∈ n.primeFactors → (∀ q ∈ n.primeFactors, q ≤ P) → P ∣ 2 ^ padicValNat 2 n + 1 ∨ ∃ r ∈ n.primeFactors, r ≠ 2 ∧ 2 ≤ n.factorization r ∧ P ∣ 1 + r ^ n.factorization r)) → padicValNat 2 n ≤ A

def H2 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card = 3 →
    ¬ 3 ∣ n → Even (padicValNat 2 n) → 50 ≤ padicValNat 2 n →
    (∀ p ∈ n.primeFactors, p ≠ 2 → p ^ n.factorization p % 3 = 1) →
    (∀ q ∈ n.primeFactors.erase 2, 7 ≤ q ^ n.factorization q ∧ q ^ n.factorization q % 6 = 1) →
    ((∀ n p : ℕ, Erdos1052.IsUnitaryPerfect n → p ∈ n.primeFactors → p ≠ 2 → (∀ q ∈ n.primeFactors, q ≠ 2 → p ≤ q) → n.factorization p = 1 → ∃ c : ℕ, p + 1 = 2 ^ c) ∧ (∀ n P : ℕ, Erdos1052.IsUnitaryPerfect n → P ∈ n.primeFactors → (∀ q ∈ n.primeFactors, q ≤ P) → P ∣ 2 ^ padicValNat 2 n + 1 ∨ ∃ r ∈ n.primeFactors, r ≠ 2 ∧ 2 ≤ n.factorization r ∧ P ∣ 1 + r ^ n.factorization r)) → padicValNat 2 n ≤ A

theorem main : H1 → H2 → OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1.H2 := by
  classical
  rintro ⟨A1, h1⟩ ⟨A2, h2⟩
  refine ⟨max A1 A2, fun n hn ha hd hrep hcard hge hcond hn3 heven h50 hprop hprop6 => ?_⟩
  rcases Classical.em ((∀ n p : ℕ, Erdos1052.IsUnitaryPerfect n → p ∈ n.primeFactors → p ≠ 2 → (∀ q ∈ n.primeFactors, q ≠ 2 → p ≤ q) → n.factorization p = 1 → ∃ c : ℕ, p + 1 = 2 ^ c) ∧ (∀ n P : ℕ, Erdos1052.IsUnitaryPerfect n → P ∈ n.primeFactors → (∀ q ∈ n.primeFactors, q ≤ P) → P ∣ 2 ^ padicValNat 2 n + 1 ∨ ∃ r ∈ n.primeFactors, r ≠ 2 ∧ 2 ≤ n.factorization r ∧ P ∣ 1 + r ^ n.factorization r)) with hp | hp
  · exact (h2 n hn ha hd hrep hcard hge hcond hn3 heven h50 hprop hprop6 hp).trans (le_max_right _ _)
  · exact (h1 n hn ha hd hrep hcard hge hcond hn3 heven h50 hprop hprop6 hp).trans (le_max_left _ _)

end OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1
