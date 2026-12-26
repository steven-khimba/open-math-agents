import Mathlib.Tactic
namespace DivisorReturns1052

theorem strip_input (I P Q r P' : ℕ)
    (edge : I * P = Q) (lifted : r * P' = P) :
    (I*r)*P' = Q := by rw [mul_assoc, lifted, edge]

theorem balance (D J W V L U : ℝ)
    (orig : W + V + U ≤ D + 2*J)
     :
    (W+L)+V+U ≤ D + 2*J+L := by linarith

theorem factor_step (x y z : ℝ) :
    (1-z)*((1+x)+y)+z = 1+(1-z)*x+(1-z)*y := by ring

theorem factor_base (x z : ℝ) :
    (1-z)+x = 1+(x-z) := by ring

theorem layer_charge (C X D M E R : ℝ)
    (hx : X ≤ C * D + E) (hm : M ≤ X + R)
    (he : 2*E ≤ M) :
    M ≤ 2*(C*D+R) := by linarith

#print axioms strip_input
#print axioms balance
#print axioms factor_step
#print axioms factor_base
#print axioms layer_charge
end DivisorReturns1052
