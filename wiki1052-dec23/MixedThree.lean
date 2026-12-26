import Mathlib.Tactic
namespace MixedThree1052

-- The old coefficient already gives half of J, and at least J above 2.
theorem coefficient (J : ℕ) (h : 3 ≤ J) : 2*J ≤ J*(J-1) := by
  have he : J-1+1 = J := by omega
  nlinarith
theorem half (J : ℕ) : J ≤ max 2 (J*(J-1)) := by
  by_cases h : 3 ≤ J
  · have := coefficient J h
    omega
  · omega

-- Distinct orders cannot obstruct both candidate mixed indices.
theorem choose_order (p r : ℕ) (hp : 1 < p) : r ≠ 2*p ∨ r ≠ 2*p^2 := by
  by_contra! h
  nlinarith

-- The two summands in a difference have unequal exact valuations.
theorem uneven (x y m : ℤ) (hx : ¬ m ∣ x) (hy : m ∣ y) :
    ¬ m ∣ x+y := by
  intro h
  exact hx ((dvd_add_left hy).mp h)

-- Bounds on the relative spacing of two exceptional indices.
theorem spacing (p q m : ℕ) (h : p < q) (hm : m ∣ q-p) : p+m ≤ q := by
  have := Nat.le_of_dvd (by omega : 0 < q-p) hm
  omega

#print axioms half
#print axioms choose_order
#print axioms uneven
#print axioms spacing
end MixedThree1052
