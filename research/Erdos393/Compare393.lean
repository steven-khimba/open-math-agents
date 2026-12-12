import FormalConjectures.ErdosProblems.«393»
open Filter
open scoped Nat
namespace Check393
noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | 1 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}

theorem same : (Tendsto f atTop atTop) = (type_of% @Erdos393.erdos_393) := rfl
theorem sameOne : ({n : ℕ | f n = 1}.Infinite) =
    (type_of% @Erdos393.erdos_393.variants.infinitely_often_one) := rfl
#print axioms same
#print axioms sameOne
end Check393
