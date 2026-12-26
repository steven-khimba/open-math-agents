import Mathlib.Tactic
namespace ForkSieve1052

theorem fork_det (A B C D E F : ℤ) :
    (A*B*D)*(A*C*E-F)-(-A*B*E)*(-A*C*D) = -A*B*D*F := by ring

theorem chain_det (A B C : ℤ) :
    A*(-C)-(-B)*0 = -A*C := by ring

theorem graph_unique {K : Type*} [Field K] (a b c d x y z : K)
    (det : a*d-b*c ≠ 0)
    (hy : a*x*y+b*x+c*y+d=0) (hz : a*x*z+b*x+c*z+d=0) : y=z := by
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (a*d-b*c)*(y-z)=0 by
    linear_combination (a*y+b)*hz - (a*z+b)*hy)).resolve_left det

theorem one_hit (x m : ℝ) (hx : x ≤ 1) (hm : 2 ≤ m) :
    m^2 ≤ 4*(x-m)^2 := by
  have hp : 0 ≤ (m-2*x)*(3*m-2*x) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith

#print axioms fork_det
#print axioms chain_det
#print axioms graph_unique
#print axioms one_hit
end ForkSieve1052
