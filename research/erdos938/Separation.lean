import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938
/- For two APs with matching square classes, A,B,C are the three
integer geometric means of the corresponding terms. -/
theorem separation {x y d e A B C : ℤ}
    (ha : A^2 = (x-d)*(y-e)) (hb : B^2 = x*y) (hc : C^2 = (x+d)*(y+e))
    (hA : 0 ≤ A) (hB : 0 < B) (hC : 0 ≤ C)
    (hs : 2*d*e ≤ x*y) (hne : x*e ≠ y*d) :
    B^3 ≤ 2*(x*e-y*d)^2 := by
  have hid : (2*B-A-C)*(2*B+A+C)*(x*y-d*e+A*C) = 2*(x*e-y*d)^2 := by
    calc
      _ = (4*B^2 - A^2 - C^2 - 2*A*C)*(x*y-d*e+A*C) := by ring
      _ = 2*(x*y-d*e-A*C)*(x*y-d*e+A*C) := by rw [ha,hb,hc]; ring
      _ = 2*((x*y-d*e)^2 - A^2*C^2) := by ring
      _ = _ := by rw [ha,hc]; ring
  have hu : 0 < 2*B+A+C := by linarith
  have hv : 0 < x*y-d*e+A*C := by nlinarith [mul_nonneg hA hC]
  have hp : 0 < (2*B-A-C)*(2*B+A+C)*(x*y-d*e+A*C) := by
    rw [hid]
    have h := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
    linarith
  have h1 : 1 ≤ 2*B-A-C := by
    have := pos_of_mul_pos_left (pos_of_mul_pos_left hp hv.le) hu.le
    omega
  have h2 : 2*B ≤ (2*B-A-C)*(2*B+A+C) := by nlinarith
  rw [← hid]
  calc
    B^3 ≤ 2*B*(x*y-d*e+A*C) := by
      have hh : B^2 ≤ 2*(x*y-d*e+A*C) := by nlinarith [mul_nonneg hA hC]
      nlinarith [mul_le_mul_of_nonneg_left hh hB.le]
    _ ≤ _ := mul_le_mul_of_nonneg_right h2 hv.le
#print axioms separation
end E938

namespace E938
/-- Local valuation inequalities for P = (x-d)x(x+d).
a,b,c are valuations in P's factors, m is their minimum, r is
the valuation in rad(P/g^3), and k is the contribution to the product
of squarefree kernels. -/
theorem valuation {a b c m r k : ℕ}
    (ha : a ≠ 1) (hb : b ≠ 1) (hc : c ≠ 1)
    (hm : m = min a (min b c))
    (hr : r = if a+b+c > 3*m then 1 else 0)
    (hk : k = a%2 + b%2 + c%2) :
    5*m + 4*r ≤ 2*(a+b+c) ∧ k + 2*m + 2*r ≤ a+b+c := by
  split at hr <;> omega
#print axioms valuation
end E938
