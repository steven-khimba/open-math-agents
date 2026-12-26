import Mathlib.Tactic
namespace IndependentThree1052

theorem hits {ι α : Type} (bad : Finset ι) (split : Finset α)
    (sets : ι → Set α) (f : ι → α)
    (disj : ∀ i j, i ≠ j → Disjoint (sets i) (sets j))
    (hf : ∀ i ∈ bad, f i ∈ sets i ∧ f i ∈ split) :
    bad.card ≤ split.card := by
  apply Finset.card_le_card_of_injOn f (fun i hi => (hf i hi).2)
  intro i hi j hj eq
  by_contra h
  have hm : f i ∈ sets j := eq.symm ▸ (hf j hj).1
  exact Set.disjoint_left.mp (disj i j h) (hf i hi).1 hm

theorem gap (g : ℕ) (lo : 1 ≤ g) (hi : g ≤ 7) :
    2^(1200*g) > 2^(1200*g-1)+1+2*(1200*g)+4*2^(2*(600*g-2)) := by
  interval_cases g <;> decide +kernel

#print axioms hits
#print axioms gap
end IndependentThree1052
