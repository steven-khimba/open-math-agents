import Mathlib.Tactic
namespace InternalPairs1052

theorem mod_eight (y : ℕ) (s : ℕ) (hs : 3 ≤ s) (x : ℕ)
    (hx : x+1=2^s*y) : x%8=7 := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le hs
  rw [hk,pow_add,mul_assoc] at hx
  norm_num at hx
  omega

theorem following (x y : ℕ) (hx : x%8=7) (h : y+1=2*x) : y%8=5 := by omega

theorem no_square (x z : ℕ) (h : z%8=5 ∨ z%8=7 ∨ z%8=3) :
    z ≠ x^2 := by
  intro he
  rw [he,Nat.pow_mod] at h
  have hm := Nat.mod_lt x (by decide : 0 < 8)
  interval_cases x%8 <;> norm_num at h

#print axioms mod_eight
#print axioms following
#print axioms no_square
end InternalPairs1052
