import FormalConjectures.ErdosProblems.«935»
/-! Definitional comparison of the standalone target types with the reference statements.
Only the types of the three reference declarations are used. -/
open Filter
namespace Compare935
noncomputable def Erdos367.B (r n : ℕ) : ℕ :=
  ∏ i ∈ n.factorization.support with r ≤ n.factorization i, i ^ n.factorization i

theorem part_i : (∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ, 1 ≤ ℓ → ∀ᶠ n : ℕ in atTop,
    ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) < (n : ℝ) ^ (2 + ε)) =
    (type_of% @_root_.Erdos935.erdos_935.parts.i) := rfl
#print axioms part_i

theorem part_ii : (∀ ℓ : ℕ, 2 ≤ ℓ → ∀ C : ℝ, ∃ᶠ n : ℕ in atTop,
    C * (n : ℝ) ^ 2 < ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ)) =
    (type_of% @_root_.Erdos935.erdos_935.parts.ii) := rfl
#print axioms part_ii

theorem part_iii : (∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
    (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) /
      (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0)) =
    (type_of% @_root_.Erdos935.erdos_935.parts.iii) := rfl
#print axioms part_iii
end Compare935
