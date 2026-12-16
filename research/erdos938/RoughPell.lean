import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938.Rough

/-- Norm-one coordinates used in the exceptional equation. -/
theorem units {K : Type*} [CommRing K] (x s : K) (hs : s^2=x^2-2) :
    (x^2-1+x*s)*(x^2-1-x*s)=1 := by
  calc
    _ = (x^2-1)^2-x^2*s^2 := by ring
    _ = 1 := by rw [hs]; ring

/-- The trace recurrence for odd powers, with the previous and current
normalised power coordinates a,b under the quadratic invariant. -/
theorem trace_step {K : Type*} [CommRing K] (a b t : K)
    (h : 2*(a^2+b^2-t*a*b)=4-t^2) :
    2*(t*b-a)^2-2 = (t^2-2)*(2*b^2-2)-(2*a^2-2) := by
  linear_combination 2*h

/-- The derivative constraint from the two simple roots of F²−2.
When F²−2 = G·L² and F' = nL, one gets the differential equation
G F'' + (G'/2)F' = n² F after cancelling L. -/
theorem differential {K : Type*} [CommRing K] [IsDomain K]
    (F G L dF dG dL n : K) (hl : L ≠ 0) (hd : dF=n*L)
    (he : 2*F*dF = dG*L^2+2*G*L*dL) :
    2*G*(n*dL)+dG*dF=2*n^2*F := by
  apply mul_right_cancel₀ hl
  rw [hd] at *
  linear_combination -n*he

/-- The exponent budget for the radical of an intruder.
q is log rad(Q), r is log rad(R), b is log of the squarefree core,
and x is log of the Pell coordinate. All variables use a common scale. -/
theorem budget {q r b x e : ℤ} (hq : 2*q+b ≤ 2*x)
    (hb : 0 ≤ b) (hr : r ≤ x+2) (hab : 2*x-e ≤ q+r) :
    b ≤ 2*e+4 ∧ x-e ≤ r := by
  omega
#print axioms units
#print axioms trace_step
#print axioms differential
#print axioms budget
end E938.Rough
