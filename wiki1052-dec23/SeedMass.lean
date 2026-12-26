import Mathlib.Tactic
namespace SeedMass1052

-- z = 2^(2-t) W. Squaring removes the irrational multiplier sqrt 3.
theorem general (z k : ℕ) (hz : 2 ≤ z)
    (h0 : k = 0 → 81 ≤ z) (h12 : 1 ≤ k → k ≤ 2 → 9 ≤ z)
    (h3 : k = 3 → 3 ≤ z) : 243 ≤ z^2 * 3^k := by
  by_cases h : k ≤ 3
  · interval_cases k <;> norm_num at * <;> nlinarith
  · have hp : 3^4 ≤ (3:ℕ)^k := Nat.pow_le_pow_right (by decide) (by omega)
    have hq : 4 ≤ z^2 := by nlinarith
    exact le_trans (by decide : 243 ≤ 4*3^4) (Nat.mul_le_mul hq hp)

theorem unsplit (z k : ℕ) (hz : 2 ≤ z)
    (h0 : k = 0 → 81 ≤ z) (h12 : 1 ≤ k → k ≤ 2 → 50 ≤ z)
    (h3 : k = 3 → 5 ≤ z) :
    2*(5/2 : ℚ)^4 ≤ (z:ℚ)*(5/2 : ℚ)^k := by
  by_cases h : k ≤ 3
  · have c0 : k = 0 → (81:ℚ) ≤ z := fun e => by exact_mod_cast h0 e
    have c12 : 1 ≤ k → k ≤ 2 → (50:ℚ) ≤ z := fun e f => by exact_mod_cast h12 e f
    have c3 : k = 3 → (5:ℚ) ≤ z := fun e => by exact_mod_cast h3 e
    interval_cases k
    · linarith [c0 rfl]
    · linarith [c12 (by decide) (by decide)]
    · linarith [c12 (by decide) (by decide)]
    · linarith [c3 rfl]
  · exact mul_le_mul (by exact_mod_cast hz)
      (pow_le_pow_right₀ (by norm_num) (by omega)) (by norm_num) (by positivity)

theorem three_cost (x : ℕ) (h : x % 4 = 3) : (2*x-1)%8 = 5 := by omega

theorem dyadic (x : ℕ) (h : x % 3 = 1) : 3 ∣ 4*x-1 := by omega

#print axioms general
#print axioms unsplit
#print axioms three_cost
#print axioms dyadic
end SeedMass1052
