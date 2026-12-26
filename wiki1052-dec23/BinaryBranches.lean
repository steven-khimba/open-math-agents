import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace BinaryBranches1052

theorem subsets (j : ℕ) :
    2 * (2^(j+5)*(j+1)) < 2^(2*j+8) := by
  have a : j+1 ≤ 2^j := Nat.lt_two_pow_self
  have b := Nat.mul_le_mul_left (2^(j+5)) a
  rw [← pow_add, show j+5+j = 2*j+5 by omega] at b
  rw [show 2*j+8 = (2*j+5)+3 by omega, pow_add 2 (2*j+5) 3]
  have h : 0 < (2:ℕ)^(2*j+5) := by positivity
  linarith

theorem budget (j : ℕ) :
    2 * (2*j+8) * 2^(j+1) ≤ 2^(j+5) * (j+1) := by
  rw [pow_add, pow_add]
  have h : 0 < (2:ℕ)^j := by positivity
  nlinarith [Nat.zero_le (j*2^j)]

theorem spacing (j k : ℕ) (h : 2^k ≤ 2^(j+1) * (2:ℕ)^3) :
    k ≤ j+4 := by
  rw [← pow_add] at h
  exact (pow_le_pow_iff_right₀ (by decide : (1:ℕ) < 2)).mp h

#print axioms subsets
#print axioms budget
#print axioms spacing
end BinaryBranches1052
