import Mathlib.Tactic
namespace SeedSieve1052

theorem path_blocks (n : ℕ) (hn : 2 ≤ n) :
    ∃ a b : ℕ, n = 2*a + 3*b ∧ b ≤ 1 := by
  by_cases h : n % 2 = 0
  · exact ⟨n/2, 0, by omega⟩
  · exact ⟨(n-3)/2, 1, by omega⟩

theorem clean_bound (z : ℝ) (hz : 0 ≤ z) (hu : z ≤ 1)
    (w k r : ℕ) (h : w*k ≤ r) : z^r ≤ (z^w)^k := by
  rw [← pow_mul]
  exact pow_le_pow_of_le_one hz hu h

theorem payment (total paid split copies : ℕ)
    (h : total ≤ paid + split) (hc : paid ≤ copies) :
    total ≤ copies + split := by omega

theorem block_tail (x b : ℝ) (hx : 0 < x) (hb : Real.sqrt x ≤ b) :
    x ≤ b^2 := by
  have hh := Real.sq_sqrt hx.le
  nlinarith [Real.sqrt_nonneg x]

#print axioms path_blocks
#print axioms clean_bound
#print axioms payment
#print axioms block_tail
end SeedSieve1052
