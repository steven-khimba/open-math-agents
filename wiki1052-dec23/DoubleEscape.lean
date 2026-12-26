import Mathlib.Tactic
namespace DoubleEscape1052

theorem shrink {r y z s t q q' M : ℤ}
    (hs : s-r=z*(t-r)) (hq : M ∣ q'-q)
    (h : (z*y)^2*M ∣ z*y*(r-s)+(z*y)^2*q) (hz : z ≠ 0) :
    y^2*M ∣ y*(r-t)+y^2*q' := by
  obtain ⟨a,ha⟩ := h
  obtain ⟨k,hk⟩ := hq
  refine ⟨a+k, ?_⟩
  apply mul_left_cancel₀ (pow_ne_zero 2 hz)
  linear_combination ha + z*y*hs + z^2*y^2*hk

theorem column_block {r l w k t z : ℤ} (h : l=r+w*k) :
    (l+w*k*(z-1)+z*w*t)-r = z*((l+w*t)-r) := by
  linear_combination (1-z)*h

theorem residues (n : ℕ) :
    ((2 : ZMod 11)^(2^n)) ∈ ({2,4,5,3,9} : Finset (ZMod 11)) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [pow_succ (2 : ℕ) n, pow_mul]
    exact (by decide : ∀ a : ZMod 11, a ∈ ({2,4,5,3,9} : Finset (ZMod 11)) →
      a^2 ∈ ({2,4,5,3,9} : Finset (ZMod 11))) _ ih

theorem gap_impossible (n : ℕ) {x y : ZMod 11} (hx : x=1) (hy : y=1) :
    x+1 ≠ (2:ZMod 11)^(2^n+1)*y := by
  rw [hx, hy, mul_one, pow_succ]
  exact (by decide : ∀ a : ZMod 11, a ∈ ({2,4,5,3,9} : Finset (ZMod 11)) →
    1+1 ≠ a*2) _ (residues n)

#print axioms shrink
#print axioms column_block
#print axioms residues
#print axioms gap_impossible
end DoubleEscape1052
