import Mathlib

namespace Erdos1052

/-- If each nonnegative term is bounded by the previous budget plus one,
the budget plus one grows by at most a factor of two per term. -/
theorem ordered_budget {C : ℕ} (xs : List ℕ)
    (h : ∀ (i : ℕ) (hi : i < xs.length),
      xs[i] ≤ C + (xs.take i).sum + 1) :
    C + xs.sum + 1 ≤ (C + 1) * 2 ^ xs.length := by
  induction xs generalizing C with
  | nil => simp
  | cons x xs ih =>
    have hx : x ≤ C + 1 := by
      have hzero := h 0 (by simp)
      change x ≤ C + 0 + 1 at hzero
      simpa using hzero
    have htail (i : ℕ) (hi : i < xs.length) :
        xs[i] ≤ (C + x) + (xs.take i).sum + 1 := by
      have hh := h (i + 1) (by simpa using Nat.succ_lt_succ hi)
      simpa [Nat.add_assoc] using hh
    calc
      C + (x :: xs).sum + 1 = (C + x) + xs.sum + 1 := by simp [Nat.add_assoc]
      _ ≤ ((C + x) + 1) * 2 ^ xs.length := ih htail
      _ ≤ (2 * (C + 1)) * 2 ^ xs.length :=
        Nat.mul_le_mul_right _ (by omega)
      _ = (C + 1) * 2 ^ (x :: xs).length := by simp [pow_succ]; ac_rfl

end Erdos1052

#print axioms Erdos1052.ordered_budget
