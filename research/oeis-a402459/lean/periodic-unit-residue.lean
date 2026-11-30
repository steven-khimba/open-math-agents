import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases

namespace TernaryPeriodicResidue

private theorem mod_three_unit_square (z : ZMod 3) (hz : z ≠ 0) : z ^ 2 = 1 := by
  fin_cases z
  · exact (hz rfl).elim
  · decide
  · decide

/-- The numerator of a positive purely periodic ternary square of a 3-adic
unit must end in digit 2. -/
theorem periodic_unit_square_last_digit {m n x y : ℕ}
    (hm : 0 < m) (hx : ¬ 3 ∣ x) (hy : ¬ 3 ∣ y)
    (h : n * y ^ 2 + x ^ 2 = (3 : ℕ) ^ m * x ^ 2) :
    n % 3 = 2 := by
  have hx' : (x : ZMod 3) ≠ 0 := fun h => hx ((ZMod.natCast_eq_zero_iff x 3).mp h)
  have hy' : (y : ZMod 3) ≠ 0 := fun h => hy ((ZMod.natCast_eq_zero_iff y 3).mp h)
  have hh := congrArg (fun u : ℕ => (u : ZMod 3)) h
  push_cast at hh
  rw [mod_three_unit_square _ hx', mod_three_unit_square _ hy', mul_one,
    (show (3 : ZMod 3) = 0 by decide), zero_pow hm.ne', mul_one] at hh
  have hcast : (n : ZMod 3) = (2 : ℕ) := calc
    (n : ZMod 3) = ((n : ZMod 3) + 1) - 1 := by simp
    _ = (0 : ZMod 3) - 1 := by rw [hh]
    _ = (2 : ℕ) := by decide
  exact (ZMod.natCast_eq_natCast_iff' n 2 3).mp hcast

/-- No purely periodic 0/1 block represents a rational square whose numerator
and denominator are 3-adic units. The block is listed least significant digit first. -/
theorem no_periodic_zero_one_block_unit_square {digits : List ℕ} {x y : ℕ}
    (hds : digits ≠ []) (hd : ∀ d ∈ digits, d ≤ 1)
    (hx : ¬ 3 ∣ x) (hy : ¬ 3 ∣ y)
    (h : Nat.ofDigits 3 digits * y ^ 2 + x ^ 2 = 3 ^ digits.length * x ^ 2) :
    False := by
  cases digits with
  | nil => exact hds rfl
  | cons d ds =>
    have hm : 0 < (d :: ds).length := by simp
    have hmod := periodic_unit_square_last_digit hm hx hy h
    have hd' := hd d (by simp)
    rw [Nat.ofDigits_cons, Nat.add_mul_mod_self_left] at hmod
    omega

end TernaryPeriodicResidue

#print axioms TernaryPeriodicResidue.no_periodic_zero_one_block_unit_square
