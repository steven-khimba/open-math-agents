import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Transfer
-- P is the product of active labels. A step replaces p by children of
-- product c, leaving the other active product z unchanged.
inductive Expansion : ℕ → ℕ → ℕ → Prop where
  | start (P : ℕ) : Expansion P P 0
  | step {P p z c n : ℕ} : Expansion P (p*z) n → 3 ≤ p → 2*c ≤ p+1 →
      Expansion P (c*z) (n+1)

theorem potential {P Q n : ℕ} (h : Expansion P Q n) :
    3^n*Q ≤ 2^n*P := by
  induction h with
  | start => simp
  | @step p z c n _ hp hc ih =>
    have he : 3*c ≤ 2*p := by omega
    calc
      _ = 3^n * ((3*c)*z) := by ring
      _ ≤ 3^n * ((2*p)*z) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ he)
      _ = 2 * (3^n*(p*z)) := by ring
      _ ≤ 2 * (2^n*P) := Nat.mul_le_mul_left _ ih
      _ = _ := by ring

theorem node_bound {a n Q : ℕ} (h : Expansion (2^a+1) Q n) (hq : 1 ≤ Q) :
    n < 2*(a+1) := by
  by_contra! hbad
  have he : 2^n * 2^(a+1) < (3:ℕ)^n := by
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le hbad
    rw [hk,pow_add 2 (2*(a+1)),pow_add 3 (2*(a+1)), pow_mul,pow_mul]
    have hi : (8:ℕ)^(a+1) < 9^(a+1) := Nat.pow_lt_pow_left (by decide) (by omega)
    have hj : (2:ℕ)^k ≤ 3^k := Nat.pow_le_pow_left (by decide) _
    calc
      _ = 8^(a+1)*2^k := by
        rw [show (8:ℕ)=2^2*2 by decide,mul_pow]
        ring
      _ < 9^(a+1)*2^k := Nat.mul_lt_mul_of_pos_right hi (by positivity)
      _ ≤ _ := Nat.mul_le_mul_left _ hj
  have hb : 2^a+1 ≤ 2^(a+1) := by
    have hh : 0 < (2:ℕ)^a := by positivity
    rw [pow_succ]
    omega
  have hu := (potential h).trans (Nat.mul_le_mul_left _ hb)
  have hl := Nat.mul_le_mul_left ((3:ℕ)^n) hq
  omega
#print axioms potential
#print axioms node_bound
end Transfer
