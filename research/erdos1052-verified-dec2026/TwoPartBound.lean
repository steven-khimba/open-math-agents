import Mathlib

/-!
# Explicit bound on the 2-part of the exponent from a uniform omega bound

Combines the sharp Goto bound (`GotoBound.finite_of_uniform_omega_goto`, giving
`a = padicValNat 2 n < B = 2^(2^(K+2))` under a uniform `omega(n) <= K` bound)
with the growth restriction (`GrowthChain` / `GlueGeneral`):
`log a > (54/125)*2^s - 1` for `a = 2^s*m`.  Since
`log B = 2^(K+2)*log 2`, this yields the explicit bound
`(2^s : ℝ) < (125/54)*(2^(K+2)*log 2 + 1)`.

So even the 2-adic part of the exponent is bounded explicitly once `omega(n)`
is uniformly bounded — a quantitative strengthening of the equivalence chain.
-/

namespace Erdos1052TwoPartBound

/-- `(2^s : ℝ) < (125/54)(2^(K+2) log 2 + 1)` from the exponent bound and
    the growth restriction. -/
theorem two_part_bound (K s m : ℕ) (hm : Odd m)
    (haB : 2 ^ s * m < 2 ^ (2 ^ (K + 2)))
    (hgr : (54 / 125 : ℝ) * ((2 ^ s : ℕ) : ℝ) - 1 <
      Real.log (((2 ^ s * m : ℕ) : ℝ))) :
    ((2 ^ s : ℕ) : ℝ) < (125 / 54) *
      (((2 ^ (K + 2) : ℕ) : ℝ) * Real.log 2 + 1) := by
  rcases hm with ⟨k, hk⟩
  have ha_pos : (0 : ℝ) < ((2 ^ s * m : ℕ) : ℝ) := by
    have hm0 : 0 < m := by omega
    have hp : 0 < 2 ^ s := pow_pos (by norm_num : (0 : ℕ) < 2) _
    have hprod : 0 < 2 ^ s * m := Nat.mul_pos hp hm0
    exact_mod_cast hprod
  have hB_pos : (0 : ℝ) < ((2 ^ (2 ^ (K + 2)) : ℕ) : ℝ) := by
    have : 0 < (2 ^ (2 ^ (K + 2)) : ℕ) := pow_pos (by norm_num : (0 : ℕ) < 2) _
    exact_mod_cast this
  have hle_nat : (2 ^ s * m : ℕ) ≤ 2 ^ (2 ^ (K + 2)) := by omega
  have hle : ((2 ^ s * m : ℕ) : ℝ) ≤ ((2 ^ (2 ^ (K + 2)) : ℕ) : ℝ) := by
    exact_mod_cast hle_nat
  have hlog_le := Real.log_le_log ha_pos hle
  have hcast : ((2 ^ (2 ^ (K + 2)) : ℕ) : ℝ) = (2 : ℝ) ^ (2 ^ (K + 2)) := by
    norm_num
  have hlogB : Real.log ((2 ^ (2 ^ (K + 2)) : ℕ) : ℝ) =
      ((2 ^ (K + 2) : ℕ) : ℝ) * Real.log 2 := by
    rw [hcast, Real.log_pow]
  rw [hlogB] at hlog_le
  nlinarith

end Erdos1052TwoPartBound

#print axioms Erdos1052TwoPartBound.two_part_bound
