import Mathlib
import FormalConjectures.ErdosProblems.«1052»

/-!
# The frontier leaf's auxiliary conditions are automatic

The leaf `...R1.H2.R3.H2.R1.H3.R1.H2.R2.H4` assumes
(3) every prime in the repeated-odd filter has exponent at least 2, and
(5) any simple odd prime `p ≡ 7 mod 8` has `3 <= (p+1).factorization 2`.
Both are elementary consequences of the definitions: the filter condition
`factorization q != 1` plus positivity forces `>= 2`, and `p % 8 = 7` forces
`8 = 2^3 | p+1`.  Together with `LeafAbundance.simple_reciprocal_product_lt_two`
(the abundance hypothesis is automatic), this isolates the uniform bound on
`padicValNat 2 n` as the only genuinely open content of the leaf.
-/

namespace Erdos1052LeafAuxiliary

/-- Leaf hypothesis (3): automatic from the filter definition. -/
theorem repeated_filter_condition {n : ℕ} (hn0 : n ≠ 0) :
    ∀ q ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p ≠ 1),
      2 ≤ n.factorization q := by
  intro q hq
  rcases Finset.mem_filter.mp hq with ⟨hqmem, _hq2, hqne⟩
  have hpf := Nat.mem_primeFactors.mp hqmem
  have hpos : 0 < n.factorization q :=
    Nat.Prime.factorization_pos_of_dvd hpf.1 hn0 hpf.2.1
  omega

/-- Leaf hypothesis (5): `p ≡ 7 mod 8` gives `3 <= (p+1).factorization 2`. -/
theorem factorization_two_p_plus_one {p : ℕ} (h : p % 8 = 7) :
    3 ≤ (p + 1).factorization 2 := by
  have h8 : 8 ∣ p + 1 := by
    refine ⟨p / 8 + 1, ?_⟩
    omega
  have h2pow : 2 ^ 3 ∣ p + 1 := by
    norm_num at h8 ⊢
    exact h8
  have hp1 : p + 1 ≠ 0 := by omega
  exact (Nat.Prime.pow_dvd_iff_le_factorization Nat.prime_two hp1).mp h2pow

/-- Both auxiliary conditions hold for every unitary perfect number. -/
theorem leaf_auxiliary_conditions {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    (∀ q ∈ n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p ≠ 1),
      2 ≤ n.factorization q) ∧
    (∀ p ∈ n.primeFactors.erase 2, n.factorization p = 1 → p % 8 = 7 →
      3 ≤ (p + 1).factorization 2) := by
  constructor
  · exact repeated_filter_condition hn.2.ne'
  · intro p _hp _hf hmod
    exact factorization_two_p_plus_one hmod


/-- The leaf's `4 <= padicValNat 2 n` hypothesis is a harmless case split:
    the bound for the large case automatically extends to all `a`. -/
theorem leaf_case_split (A : ℕ)
    (h4 : ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
      (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
      4 ≤ padicValNat 2 n → padicValNat 2 n ≤ A) :
    ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
      (∃ p : ℕ, p.Prime ∧ p ≠ 2 ∧ 2 ≤ n.factorization p) →
      padicValNat 2 n ≤ max A 3 := by
  intro n hn hex
  by_cases ha : 4 ≤ padicValNat 2 n
  · exact (h4 n hn hex ha).trans (le_max_left _ _)
  · omega

end Erdos1052LeafAuxiliary

#print axioms Erdos1052LeafAuxiliary.repeated_filter_condition
#print axioms Erdos1052LeafAuxiliary.factorization_two_p_plus_one
#print axioms Erdos1052LeafAuxiliary.leaf_auxiliary_conditions
#print axioms Erdos1052LeafAuxiliary.leaf_case_split
