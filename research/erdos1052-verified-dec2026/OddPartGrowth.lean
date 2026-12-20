import Mathlib

/-!
# Consequence of the growth restriction: the odd part of the exponent grows

From `log a > (54/125)*2^s - 1` with `a = 2^s*m` (`m` odd), the logarithm of
the odd part satisfies
`log m > (54/125)*2^s - 1 - s*log 2`, i.e. `m` grows like `exp(0.432*2^s)`.
This is a verified strengthening of the paper's restriction (§"Upper bounds
from multiplicative orders") applied to the `GlueGeneral` / `GrowthChain`
results: for large `s` the odd part of the binary exponent cannot be small.
-/

namespace Erdos1052OddPartGrowth

/-- `log m > (54/125)*2^s - 1 - s*log 2` from the exponent growth bound. -/
theorem odd_part_growth (s m : ℕ) (hm : Odd m)
    (hgr : (54 / 125 : ℝ) * ((2 ^ s : ℕ) : ℝ) - 1 < Real.log (2 ^ s * m)) :
    (54 / 125 : ℝ) * ((2 ^ s : ℕ) : ℝ) - 1 - (s : ℝ) * Real.log 2 <
      Real.log (m : ℝ) := by
  rcases hm with ⟨k, hk⟩
  have hm0 : m ≠ 0 := by omega
  have hp0 : ((2 : ℝ) ^ s) ≠ 0 := by positivity
  have hmr : (m : ℝ) ≠ 0 := by exact_mod_cast hm0
  have hlog : Real.log (2 ^ s * m) = (s : ℝ) * Real.log 2 + Real.log (m : ℝ) := by
    rw [Real.log_mul hp0 hmr, Real.log_pow]
  rw [hlog] at hgr
  linarith

end Erdos1052OddPartGrowth

#print axioms Erdos1052OddPartGrowth.odd_part_growth
