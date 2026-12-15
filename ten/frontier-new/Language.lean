import Mathlib.Tactic.Linarith

namespace Language
variable {α : Type}

-- Unroll the positive recurrence only for indices above the verified window.
theorem propagate (V : ℕ → α → ℕ) (z y : α → α) (c start : ℕ)
    (lo : 1 ≤ c) (hi : c ≤ 4)
    (recurrence : ∀ n ≥ 4, ∀ x, V n x = V (n-4) (z x) + V (n-c) (y x))
    (window : ∀ i, start ≤ i → i < start+4 → ∀ x, 60 * V (i+1) x ≤ 71 * V i x)
    (n : ℕ) (hn : start ≤ n) : ∀ x, 60 * V (n+1) x ≤ 71 * V n x := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases small : n < start+4
    · exact window n hn small
    intro x
    have hz := ih (n-4) (by omega) (by omega) (z x)
    have hy := ih (n-c) (by omega) (by omega) (y x)
    rw [recurrence (n+1) (by omega) x, recurrence n (by omega) x,
        show n+1-4=n-4+1 by omega, show n+1-c=n-c+1 by omega]
    omega

theorem rate (V : ℕ → α → ℕ) (start : ℕ)
    (ratio : ∀ n ≥ start, ∀ x, 60 * V (n+1) x ≤ 71 * V n x)
    (x : α) (j : ℕ) :
    60^j * V (start+j) x ≤ 71^j * V start x := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h := Nat.mul_le_mul_left (60^j) (ratio (start+j) (by omega) x)
    rw [pow_succ,pow_succ,← Nat.add_assoc]
    rw [← mul_assoc,← mul_assoc, mul_comm (60^j) 71, mul_assoc 71] at h
    exact h.trans (by rw [mul_comm (71^j) 71,mul_assoc]; exact Nat.mul_le_mul_left _ ih)

theorem four : (71:ℕ)^4 < 2 * 60^4 := by decide
#print axioms propagate
#print axioms rate
#print axioms four
end Language
