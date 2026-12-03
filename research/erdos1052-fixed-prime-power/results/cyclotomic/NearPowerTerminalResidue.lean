import Mathlib

namespace UnitaryBalance

theorem folded_high_block_bounds {center offset weight unit quotient remainder : ℝ}
    (center_pos : 0 < center) (offset_pos : 0 < offset) (weight_pos : 0 < weight)
    (unit_pos : 0 < unit) (quotient_nonneg : 0 ≤ quotient)
    (remainder_nonneg : 0 ≤ remainder) (remainder_upper : remainder ≤ center - unit)
    (decomposition : quotient * center + remainder = weight * unit)
    (offset_upper : 8 * (weight * offset) ≤ center)
    (high_block : center < 2 * (weight * unit)) :
    unit / 2 < center - offset - (remainder + quotient * offset) ∧
    unit / 2 < center + offset - (remainder - quotient * offset) := by
  have quotient_upper : quotient * center ≤ weight * unit := by linarith
  have scaled_quotient := mul_le_mul_of_nonneg_right quotient_upper offset_pos.le
  have scaled_offset := mul_le_mul_of_nonneg_right offset_upper unit_pos.le
  have scaled_fold : (8 * (quotient * offset)) * center ≤ unit * center := by
    nlinarith only [scaled_quotient, scaled_offset]
  have fold_upper : 8 * (quotient * offset) ≤ unit :=
    le_of_mul_le_mul_right scaled_fold center_pos
  have offset_scaled : (4 * offset) * weight < unit * weight := by
    nlinarith only [high_block, offset_upper]
  have own_offset : 4 * offset < unit :=
    lt_of_mul_lt_mul_right offset_scaled weight_pos.le
  constructor
  · linarith
  · have folded_nonneg := mul_nonneg quotient_nonneg offset_pos.le
    linarith

end UnitaryBalance

#print axioms UnitaryBalance.folded_high_block_bounds
