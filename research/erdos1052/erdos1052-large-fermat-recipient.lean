import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.NumberTheory.Fermat
import Mathlib.Tactic.NormNum

namespace Erdos1052Research

/-- The order restriction still holds when the exponent is an arbitrary multiple
of the chosen power of two. -/
theorem recipient_congruence {a k m q : ℕ} (hq : q.Prime) (hq2 : q ≠ 2)
    (h : q ∣ a ^ (2 ^ k * m) + 1) : q % 2 ^ (k + 1) = 1 := by
  rw [mul_comm, pow_mul] at h
  obtain ⟨j, hj⟩ := Nat.pow_pow_add_primeFactors_one_lt hq hq2 h
  rw [hj, Nat.add_mod, Nat.mul_mod_left]
  have hmod : 1 < 2 ^ (k + 1) := (Nat.one_lt_pow_iff (Nat.succ_ne_zero k)).mpr (by decide)
  simp [Nat.mod_eq_of_lt hmod]

/-- If the odd successor fits into the product of the recipient rows, one of
those rows exceeds any threshold whose power falls short of that successor. -/
theorem exists_large_recipient {a e capacity cutoff : ℕ} (rows : List ℕ)
    (hcount : rows.length ≤ capacity) (hcutoff : 0 < cutoff)
    (hflow : a ^ e + 1 ≤ 2 * rows.prod)
    (hgap : 2 * cutoff ^ capacity < a ^ e + 1) :
    ∃ w ∈ rows, cutoff < w := by
  by_contra! hsmall
  have hprod := List.prod_le_pow_card rows cutoff hsmall
  have hpower := Nat.pow_le_pow_right hcutoff hcount
  exact (not_lt_of_ge (hflow.trans (Nat.mul_le_mul_left 2 (hprod.trans hpower)))) hgap

/-- The ten eligible recipients in the residual Fermat branch cannot all have
value below 895040516 when the exponent of 641 is at least 32. -/
theorem exists_large_641_recipient {e : ℕ} (rows : List ℕ) (he : 32 ≤ e)
    (hcount : rows.length ≤ 10) (hflow : 641 ^ e + 1 ≤ 2 * rows.prod) :
    ∃ w ∈ rows, 895040516 ≤ w := by
  apply exists_large_recipient rows hcount (cutoff := 895040515) (by decide) hflow
  have hpow : 641 ^ 32 ≤ 641 ^ e := Nat.pow_le_pow_right (by decide) he
  exact lt_of_lt_of_le (by norm_num : 2 * 895040515 ^ 10 < (641 : ℕ) ^ 32 + 1)
    (Nat.add_le_add_right hpow 1)

/-- The same budget gives the larger floor used in the replay for every
multiple of 64. -/
theorem exists_large_641_recipient_at_64 {e : ℕ} (rows : List ℕ) (he : 64 ≤ e)
    (hcount : rows.length ≤ 10) (hflow : 641 ^ e + 1 ≤ 2 * rows.prod) :
    ∃ w ∈ rows, 858595067816644669 ≤ w := by
  apply exists_large_recipient rows hcount (cutoff := 858595067816644668) (by decide) hflow
  have hpow : 641 ^ 64 ≤ 641 ^ e := Nat.pow_le_pow_right (by decide) he
  exact lt_of_lt_of_le (by norm_num : 2 * 858595067816644668 ^ 10 < (641 : ℕ) ^ 64 + 1)
    (Nat.add_le_add_right hpow 1)

#print axioms recipient_congruence
#print axioms exists_large_641_recipient
#print axioms exists_large_641_recipient_at_64

end Erdos1052Research
