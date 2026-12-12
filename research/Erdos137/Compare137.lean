import FormalConjectures.ErdosProblems.«137»
def Target137 : Prop := ∀ k : ℕ, ∀ᶠ n in Filter.atTop,
    ∀ (m : ℕ) (_hm : 0 < m),
    let N := ∏ x ∈ Finset.Ioc m (m + n), x
    ∃ P : Finset ℕ, P.card = k ∧ ∀ p ∈ P, p.Prime ∧ p ∣ N ∧ ¬ p ^ 2 ∣ N
theorem exactType137 : Target137 = (type_of% @Erdos137.erdos_137.variants.multiple_powerful_factors) := rfl
#print axioms exactType137
