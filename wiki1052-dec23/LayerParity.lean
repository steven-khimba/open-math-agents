import Mathlib.Tactic
namespace LayerParity1052

-- A nonprimitive factor occurs at most once in the layer.
theorem layer (fresh old required : ℕ) (ho : old ≤ 1)
    (disjoint : old * required = 0)
    (parity : (fresh + old) % 2 = required) :
    required + old ≤ fresh := by
  by_cases h : old = 0
  · omega
  · have := (Nat.mul_eq_zero.mp disjoint).resolve_left h
    omega

-- Changing one old valuation by one either creates or removes a count.
theorem lift (v : ℕ) : v % 2 ≤ (v+1) % 2 + 1 := by omega

theorem increment (fresh old required gain loss : ℕ)
    (h : required + old ≤ fresh) (hl : loss ≤ old) :
    required ≤ fresh + gain - loss := by omega

theorem aggregate {ι : Type} (s : Finset ι) (f g : ι → ℕ)
    (h : ∀ i ∈ s, f i ≤ g i) :
    ∑ i ∈ s, f i ≤ ∑ i ∈ s, g i := Finset.sum_le_sum h

#print axioms layer
#print axioms lift
#print axioms increment
#print axioms aggregate
end LayerParity1052
