import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Entry

theorem group_cost (i : ℕ) : i*(i+1)+2 ≤ 2*2^i := by
  induction i with
  | zero => decide
  | succ i ih =>
    rw [pow_succ]
    have h : i ≤ i*i := Nat.le_mul_self i
    nlinarith

theorem step (i j V W : ℕ) (hv : 0 < V)
    (bound : V * 2^2 ≤ 2^(3*2^j))
    (group : W ≤ V^(i+1) * (2^(i+1))^i) :
    W * 2^2 ≤ 2^(3*2^(j+i)) := by
  have hi : i+1 ≤ 2^i := Nat.lt_two_pow_self
  calc
    _ ≤ (V^(i+1) * (2^(i+1))^i)*2^2 := Nat.mul_le_mul_right _ group
    _ = V^(i+1) * 2^(i*(i+1)+2) := by
      rw [mul_assoc, ← pow_mul, ← pow_add, mul_comm (i+1) i]
    _ ≤ V^(2^i) * 2^(2*2^i) :=
      Nat.mul_le_mul (Nat.pow_le_pow_right hv hi)
        (Nat.pow_le_pow_right (by decide) (group_cost i))
    _ = (V * 2^2)^(2^i) := by rw [mul_pow, pow_mul 2 2]
    _ ≤ (2^(3*2^j))^(2^i) := Nat.pow_le_pow_left bound _
    _ = _ := by rw [← pow_mul, mul_assoc, pow_add 2 j]

theorem entry (k M O : ℕ) (V : ℕ → ℕ) (base : V 0 = 2)
    (pos : ∀ j, 0 < V j)
    (advance : ∀ j ≤ k, 2*M*V j < O →
      ∃ i, 0 < i ∧ j+i ≤ k ∧ V (j+i) ≤ V j^(i+1) * (2^(i+1))^i) :
    O*4 ≤ 2*M*2^(3*2^k) := by
  suffices aux : ∀ n j : ℕ, n+j=k → V j * 2^2 ≤ 2^(3*2^j) →
      O*4 ≤ 2*M*2^(3*2^k) by
    exact aux k 0 (by omega) (by rw [base]; decide)
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro j h hj
    by_cases small : O ≤ 2*M*V j
    · have hle : j ≤ k := by omega
      calc
        _ ≤ 2*M*V j*4 := Nat.mul_le_mul_right _ small
        _ = 2*M*(V j*2^2) := by rw [mul_assoc (2*M)]; rfl
        _ ≤ 2*M*2^(3*2^j) := Nat.mul_le_mul_left _ hj
        _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide)
          (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hle)))
    obtain ⟨i,hi,hk,hv⟩ := advance j (by omega) (by omega)
    exact ih (n-i) (by omega) (j+i) (by omega) (step i j _ _ (pos j) hj hv)

#print axioms group_cost
#print axioms step
#print axioms entry
end Entry
