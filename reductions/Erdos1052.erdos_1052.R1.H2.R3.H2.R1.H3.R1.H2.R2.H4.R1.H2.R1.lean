import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R2_H4_R1

/-!
# Split the growing-support branch by divisibility by three

Step `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R2.H4.R1.H2` is the
escape branch of the frontier reduction (at least twenty-one distinct prime
factors). Split it by `3 ∣ n`, the standard distinction in the Erdős 1052 tree:
`3` supplies a large 2-adic contribution through `3^e + 1` when it repeats,
and its absence forces every simple odd prime to be `1 mod 3`.

Credit: @steven-khimba.
-/

namespace OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R2_H4_R1_H2_R1

/-- Growing support with `3 ∣ n`. -/
def H1 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    4 ≤ padicValNat 2 n →
    (∀ q ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p ≠ 1), 2 ≤ n.factorization q) →
    (∀ p ∈ n.primeFactors.erase 2, n.factorization p = 1 → p % 8 = 7 → 3 ≤ (p + 1).factorization 2) →
    ∏ p ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1), (p + 1) <
      2 * ∏ p ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1), p →
    21 ≤ n.primeFactors.card →
    3 ∣ n →
    padicValNat 2 n ≤ A

/-- Growing support with `¬ 3 ∣ n`. -/
def H2 : Prop :=
  ∃ A : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
    (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
    4 ≤ padicValNat 2 n →
    (∀ q ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p ≠ 1), 2 ≤ n.factorization q) →
    (∀ p ∈ n.primeFactors.erase 2, n.factorization p = 1 → p % 8 = 7 → 3 ≤ (p + 1).factorization 2) →
    ∏ p ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1), (p + 1) <
      2 * ∏ p ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1), p →
    21 ≤ n.primeFactors.card →
    ¬ 3 ∣ n →
    padicValNat 2 n ≤ A

theorem main : H1 → H2 → OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R2_H4_R1.H2 := by
  rintro ⟨A1, h1⟩ ⟨A2, h2⟩
  refine ⟨max A1 A2, fun n hn hrep ha hq hp hprod hcard => ?_⟩
  by_cases h3 : 3 ∣ n
  · exact (h1 n hn hrep ha hq hp hprod hcard h3).trans (le_max_left _ _)
  · exact (h2 n hn hrep ha hq hp hprod hcard h3).trans (le_max_right _ _)

end OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R2_H4_R1_H2_R1
