import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

open Finset
namespace MixedPayments1052

theorem coordinate {ι : Type} (s : Finset ι) (x y : ι → ℝ) (i : ι) :
    |(∑ j ∈ s, y j)*x i - (∑ j ∈ s, x j)*y i| ≤
      ∑ j ∈ s, |x i*y j - x j*y i| := by
  rw [mul_comm _ (x i), Finset.mul_sum, Finset.sum_mul, ← Finset.sum_sub_distrib]
  exact Finset.abs_sum_le_sum_abs _ _

theorem rounding (x y s t h : ℝ) (hy : 0 ≤ y) (hs : 0 < s)
    (lo : h*s ≤ t) (hi : t ≤ (h+1)*s) :
    s*|x-h*y| ≤ |s*x-t*y| + s*y := by
  rw [← abs_of_pos hs, ← abs_mul, abs_of_pos hs]
  apply abs_le.mpr
  constructor
  · nlinarith [neg_le_abs (s*x-t*y),mul_nonneg (sub_nonneg.mpr lo) hy]
  · nlinarith [le_abs_self (s*x-t*y),mul_nonneg (sub_nonneg.mpr hi) hy]

theorem total (s e d : ℝ) (hs : 0 < s) (hd : d ≤ s^2)
    (h : s*e ≤ 2*d + s*s) : e ≤ 3*s := by
  by_contra! h'
  nlinarith [mul_lt_mul_of_pos_left h' hs]

#print axioms coordinate
#print axioms rounding
#print axioms total
end MixedPayments1052
