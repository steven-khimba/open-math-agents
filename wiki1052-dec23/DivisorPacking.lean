import Mathlib.Data.Nat.Totient
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DivisorPacking1052

theorem charge (n : ℕ) (hn : 0 < n) (y H : ℝ) :
    (∑ j ∈ n.divisors, (Nat.totient j : ℝ) * (y / (n * H))) = y / H := by
  rw [← Finset.sum_mul, ← Nat.cast_sum, Nat.sum_totient]
  have h : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [div_mul_eq_div_div, ← mul_div_assoc, mul_div_cancel₀ _ h]

theorem incompatible (g z y H K : ℝ)
    (hg : z^2 ≤ g) (a : 4*H < z*y) (b : 4*K < z*y)
    (s : 0 ≤ H+K) (collision : g*y^2 ≤ 2*(H+K)^2) : False := by
  have t : 2*(H+K) < z*y := by linarith
  have u := pow_lt_pow_left₀ t (by linarith : 0 ≤ 2*(H+K)) (by decide : (2:ℕ) ≠ 0)
  have v := mul_le_mul_of_nonneg_right hg (sq_nonneg y)
  nlinarith [sq_nonneg (H+K)]

#print axioms charge
#print axioms incompatible
end DivisorPacking1052
