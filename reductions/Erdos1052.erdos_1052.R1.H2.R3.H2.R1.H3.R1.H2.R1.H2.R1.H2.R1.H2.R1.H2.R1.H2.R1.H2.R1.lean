import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1

/-!
# Strengthen the `¬3 ∣ n`, `Even a`, `50 ≤ a` branch of `H2` by Frei's residue conclusion

Frei's lemma gives, in addition to `50 ≤ a`, that every odd prime power exactly dividing `n`
is `≡ 1 (mod 3)`. Split the surviving branch on whether this conclusion holds.

* `H1`: the conclusion fails (impossible by Frei).
* `H2`: every odd prime power is `1 mod 3`.

Credit: @steven-khimba.
-/

namespace OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1

def H1 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card = 3 →
    ¬ 3 ∣ n → Even (padicValNat 2 n) → 50 ≤ padicValNat 2 n →
    ¬ (∀ p ∈ n.primeFactors, p ≠ 2 → p ^ n.factorization p % 3 = 1) → padicValNat 2 n ≤ A

def H2 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → 0 < padicValNat 2 n →
    2 ^ padicValNat 2 n + 1 ∣ n / 2 ^ padicValNat 2 n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    2 < (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card →
    5 ≤ padicValNat 2 n →
    (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card = 3 →
    ¬ 3 ∣ n → Even (padicValNat 2 n) → 50 ≤ padicValNat 2 n →
    (∀ p ∈ n.primeFactors, p ≠ 2 → p ^ n.factorization p % 3 = 1) → padicValNat 2 n ≤ A

theorem main : H1 → H2 → OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1.H2 := by
  classical
  rintro ⟨A1, h1⟩ ⟨A2, h2⟩
  refine ⟨max A1 A2, fun n hn ha hd hrep hcard hge hcond hn3 heven h50 => ?_⟩
  by_cases hp : (∀ p ∈ n.primeFactors, p ≠ 2 → p ^ n.factorization p % 3 = 1)
  · exact (h2 n hn ha hd hrep hcard hge hcond hn3 heven h50 hp).trans (le_max_right _ _)
  · exact (h1 n hn ha hd hrep hcard hge hcond hn3 heven h50 hp).trans (le_max_left _ _)

end OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1_H2_R1
