import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938
variable {K : Type*} [CommRing K] [LinearOrder K] [IsStrictOrderedRing K]
/-- If the two cube coordinates are close to T and L*T, a single pair
of real conjugates recovers them. This is the algebraic part of the argument. -/
theorem recover (L R B C g h T : K)
    (hg : (L-R)*g = C-R*B) (hh : (L-R)*h = L*B-C) :
    (L-R)*(g-T) = (C-L*T)-R*(B-T) ∧
    (L-R)*h = L*(B-T)-(C-L*T) := by
  constructor <;> linarith only [hg,hh]

theorem norm_identity (A g h U V E F : K)
    (hn : 2*U*V=1)
    (he : U*E=A^2*g^3-U^2)
    (hf : V*F=A^2*h^3-V^2) :
    2*A^4*(g*h)^3 = (U+E)*(V+F) := by
  have h1 : A^2*g^3 = U*(U+E) := by linarith only [he]
  have h2 : A^2*h^3 = V*(V+F) := by linarith only [hf]
  calc
    _ = 2*(A^2*g^3)*(A^2*h^3) := by ring
    _ = (2*U*V)*((U+E)*(V+F)) := by rw [h1,h2]; ring
    _ = _ := by rw [hn,one_mul]

/-- Every solution of the nonnegative integer valuation identity has the
required exponent gap, with no bound on either input. -/
theorem norm_valuation (n a b : ℕ) (e : n = 4*a+3*b) (pos : 0<n) :
    3 ≤ n := by
  by_cases ha : a = 0
  · by_cases hb : b = 0 <;> omega
  · omega
#print axioms recover
#print axioms norm_identity
#print axioms norm_valuation
end E938
