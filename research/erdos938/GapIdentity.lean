import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938
variable {K : Type*} [CommRing K]

/-- M = V+V', B = (D M)/n = V−V'. -/
theorem conic_norm (V W h : K) (hn : 4*V*W=h^2) :
    (V+W)^2 - (V-W)^2 = h^2 := by
  rw [← hn]
  ring

/-- R=M−Q, L=(D R)/n, B=(D M)/n, T=(D Q)/n.
Every common factor of Q and T divides the left hand side. -/
theorem gap_identity (M B Q T R L h : K)
    (hn : M^2-B^2=h^2) (hr : R=M-Q) (hl : L=B-T) :
    R^2-L^2-h^2 = T*(B+L)-Q*(M+R) := by
  rw [hr,hl,← hn]
  ring

/-- Counting zeros on the three fibres of a degree-N map.
All quantities doubled to avoid fractions. -/
theorem fibre_saturation (N poles roots simple extra loss : ℕ)
    (rh : N + 2 ≤ poles + roots)
    (abc : 2*(poles+roots+extra) + loss ≤ 2*N + 4 + extra)
    (multiplicity : 2*roots = 2*N + simple) :
    extra = 0 ∧ loss = 0 ∧ simple + 2*poles = 4 := by omega

/-- The order bound on a Laurent branch is strictly above one quarter. -/
theorem gap_degree (n r s d : ℕ)
    (count : 2*s+d ≤ 2*n) (odd : 0<d)
    (bound : 2*n ≤ 4*r+s) : n < 4*r := by omega

#print axioms conic_norm
#print axioms gap_identity
#print axioms fibre_saturation
#print axioms gap_degree
end E938

namespace E938
theorem gap_margin (D n r : ℕ) (pos : 0 < n) (bound : n ≤ 2*D) (gap : n < 4*r) :
    (4*D+1)*n < 16*D*r := by
  have hn : 0 < D := by omega
  have step := Nat.mul_le_mul_left (4*D) (show n+1 ≤ 4*r by omega)
  nlinarith
#print axioms gap_margin
end E938
