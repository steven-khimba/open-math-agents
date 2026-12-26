import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairSpacing1052

theorem lower (j L d : ℝ) (hj : 0 ≤ j) (h : j ≤ 5*L) (hl : L^2 ≤ 2*d) :
    j^2 ≤ 50*d := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 5*L+j by linarith)]

theorem shared (i j a g u v : ℝ)
    (hu : i^2 ≤ 50*u) (hv : j^2 ≤ 50*v) (h : u*v ≤ g*a) :
    (i*j)^2 ≤ 2500*g*a := by
  have z := mul_le_mul hu hv (sq_nonneg j) (show 0 ≤ 50*u by nlinarith)
  nlinarith

theorem separation (x L delta : ℝ) (hx : 0 ≤ x) (h : x ≤ 4*L)
    (hl : L^2 ≤ delta) : x^2 ≤ 16*delta := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 4*L+x by linarith)]

theorem packing (n l w : ℝ) (h : (n-1)*l^2 ≤ 64*w) (hl : 0 < l) :
    n ≤ 1 + 64*w/l^2 := by
  rw [← sub_le_iff_le_add', le_div_iff₀ (sq_pos_of_pos hl)]
  exact h

#print axioms lower
#print axioms shared
#print axioms separation
#print axioms packing
end PairSpacing1052
