import FormalConjectures.ErdosProblems.«367»
/-! Comparison by definitional equality, reading only the reference type. -/
open Filter Asymptotics
namespace Check367
noncomputable def B (r n : ℕ) : ℕ :=
  ∏ i ∈ n.factorization.support with r ≤ n.factorization i, i ^ n.factorization i

theorem same : (∀ k : ℕ, 1 ≤ k →
    ∃ e : ℕ → ℝ, e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop, ((∏ m ∈ Finset.Ico n (n + k), B 2 m : ℕ) : ℝ) ≤
        (n : ℝ) ^ (2 + e n)) = (type_of% @Erdos367.erdos_367.parts.i) := rfl
#print axioms same
end Check367
