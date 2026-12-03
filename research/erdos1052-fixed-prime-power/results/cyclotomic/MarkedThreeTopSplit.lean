import Mathlib

namespace MarkedThreeTopSplit

/-- The arithmetic qualification for a marked seed root with ordinary
children exactly 3 and (x), and no repeated factor at that root. -/
theorem child_shift {r x : ℕ}
    (hr : r % 16 = 1) (hs : r + 1 = 6 * x) (hx : x % 3 = 1) :
    ∃ k : ℕ, r = 144 * k + 113 ∧ x = 24 * k + 19 ∧
      x + 1 = 4 * (6 * k + 5) := by
  refine ⟨x / 24, ?_⟩
  omega

/-- If all ordinary factors of the child's shift are positive modulo 3,
the repeated recipient is negative modulo 3 and receives odd charge. -/
theorem forced_charge {r x q j c : ℕ}
    (hr : r % 16 = 1) (hs : r + 1 = 6 * x) (hx : x % 3 = 1)
    (hc : c % 3 = 1) (hf : x + 1 = 4 * (q ^ j * c)) :
    q % 3 = 2 ∧ j % 2 = 1 := by
  obtain ⟨k, _, _, hshift⟩ := child_shift hr hs hx
  have heq : q ^ j * c = 6 * k + 5 := by omega
  have hadd : (q ^ j * c) % 3 = 2 := by omega
  have hpow : q ^ j % 3 = 2 := by
    rwa [Nat.mul_mod, hc, mul_one, Nat.mod_mod] at hadd
  have hj : j ≠ 0 := by
    intro h
    simp [h] at hpow
  have hq : q % 3 = 2 := by
    have hlt : q % 3 < 3 := Nat.mod_lt _ (by decide)
    by_cases h0 : q % 3 = 0
    · rw [Nat.pow_mod, h0, zero_pow hj] at hpow
      omega
    by_cases h1 : q % 3 = 1
    · rw [Nat.pow_mod, h1, one_pow] at hpow
      omega
    omega
  refine ⟨hq, ?_⟩
  by_contra hn
  have heven : j = 2 * (j / 2) := by omega
  have hsq : q ^ 2 % 3 = 1 := by rw [Nat.pow_mod, hq]
  rw [heven, pow_mul, Nat.pow_mod, hsq, one_pow] at hpow
  omega

#print axioms forced_charge
end MarkedThreeTopSplit
