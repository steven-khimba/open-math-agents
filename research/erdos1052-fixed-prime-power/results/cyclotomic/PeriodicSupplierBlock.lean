import Mathlib

open Function

namespace Erdos1052

/-- Iterating a fixed affine word introduces only its leading power and
the single denominator determined by the leading coefficient. -/
theorem affine_iterate_scaled {R : Type*} [CommRing R]
    (a c x : R) (n : ℕ) :
    (a - 1) * ((fun y : R => a * y - c)^[n] x) =
      a ^ n * ((a - 1) * x - c) + c := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Function.iterate_succ_apply']
      calc
        _ = a * ((a - 1) * ((fun y : R => a * y - c)^[n] x)) - (a - 1) * c := by ring
        _ = _ := by
          rw [ih, pow_succ]
          ring

/-- An affine supplier block has coefficient at most the growth from its
smallest to its largest vertex, allowing for the fixed point at 1. -/
theorem affine_iterate_lower_bound {a c x : ℝ} (ha : 0 ≤ a) (hc : c ≤ a - 1)
    (n : ℕ) :
    a ^ n * (x - 1) + 1 ≤ ((fun y : ℝ => a * y - c)^[n] x) := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [Function.iterate_succ_apply']
      have h := mul_le_mul_of_nonneg_left ih ha
      rw [pow_succ]
      nlinarith

end Erdos1052

#print axioms Erdos1052.affine_iterate_scaled
#print axioms Erdos1052.affine_iterate_lower_bound
