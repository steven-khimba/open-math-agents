import Mathlib.Tactic
namespace OddFactorTrees1052

theorem omitted_bounds (l w q s o : ℝ)
    (hl : 3 ≤ l) (hw : 0 < w) (hq : q ≤ w) (hs : 0 ≤ s)
    (hq0 : 0 ≤ q) (he : l*(w+s) = q+s+o) :
    2*(w+s) ≤ o ∧ o ≤ l*(w+s) := by
  constructor
  · nlinarith
  · linarith

theorem split_loss (e j t : ℕ) (h : e+j=t)
    (hj : j ≤ 1) : e=t ∨ e+1=t := by omega

theorem near_error (u v y a d r : ℤ)
    (h : |u-v| ≤ r) (hd : 0 ≤ d) :
    |d*u-a*y| ≤ d*r + |d*v-a*y| := by
  rw [show d*u-a*y = d*(u-v)+(d*v-a*y) by ring]
  apply le_trans (abs_add_le _ _)
  rw [abs_mul d, abs_of_nonneg hd]
  gcongr

#print axioms omitted_bounds
#print axioms split_loss
#print axioms near_error
end OddFactorTrees1052
