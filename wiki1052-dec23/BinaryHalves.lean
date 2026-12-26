import Mathlib.Tactic
namespace BinaryHalves1052

theorem product (x y : ℤ) (h : y^2 = 2*x) :
    (x+1+y)*(x+1-y) = x^2+1 := by nlinarith

-- x = 2^g modulo a denominator. The signs in the four cases
-- correspond to odd prime multipliers modulo eight.
theorem signs {R : Type*} [CommRing R] (x : R) (h : x^2 = -1) :
    (1+x)*x = -(1+x^3) ∧ (1+x)*x^2 = -(1+x^5) ∧
    (1+x)*x^3 = 1+x^7 ∧ x^4 = 1 := by
  have h3 : x^3 = -x := by rw [show x^3 = x^2*x by ring,h]; ring
  have h4 : x^4 = 1 := by rw [show x^4 = (x^2)^2 by ring,h]; ring
  have h5 : x^5 = x := by rw [show x^5 = x^4*x by ring,h4]; ring
  have h7 : x^7 = -x := by rw [show x^7 = x^4*x^3 by ring,h4,h3]; ring
  rw [h7,h5,h3,h,h4]
  refine ⟨?_,?_,?_,rfl⟩
  · rw [add_mul,← sq,h]; ring
  · ring
  · rw [add_mul,mul_neg x,← sq,h]; ring

theorem count (B t internal outside u w : ℕ)
    (ht : t ≤ B) (h : 2*B-t ≤ internal+outside)
    (h' : internal ≤ u+w) (hw : w ≤ B-t) :
    B ≤ u+outside := by omega

theorem multipliers (h : ℕ) (hh : h>0)
    (hc : (4*h*43249589+1)%3 = 2) :
    h=2 ∨ h≥5 := by
  rw [Nat.add_mod, Nat.mul_mod, Nat.mul_mod 4] at hc
  norm_num at hc
  omega

#print axioms product
#print axioms signs
#print axioms count
#print axioms multipliers
end BinaryHalves1052
