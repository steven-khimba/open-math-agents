import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Prices

theorem exp_cost (m : ℕ) : m^2 ≤ 2*2^m := by
  by_cases h : 3 ≤ m
  · induction m, h using Nat.le_induction with
    | base => decide
    | succ m hm ih =>
      rw [pow_succ 2 m]
      nlinarith [Nat.mul_le_mul_right m hm]
  · have hh : m=0 ∨ m=1 ∨ m=2 := by omega
    rcases hh with rfl | rfl | rfl <;> decide

theorem aggregate (a b e f u v : ℕ) (ha : a^2 ≤ e*u) (hb : b^2 ≤ f*v) :
    (a+b)^2 ≤ (e+f)*(u+v) := by
  have hh : (2*a*b)^2 ≤ (e*v+f*u)^2 := by
    have h := Nat.mul_le_mul ha hb
    nlinarith [sq_nonneg ((e:ℤ)*v-(f:ℤ)*u)]
  have he : 2*a*b ≤ e*v+f*u := by
    by_contra! h
    exact (not_lt_of_ge hh) (Nat.pow_lt_pow_left h (by decide))
  nlinarith

-- B is the common integer denominator of the normalised price weights.
inductive Ledger (B : ℕ) : ℕ → ℕ → ℕ → Prop where
  | empty : Ledger B 0 0 0
  | cons {m e w n E W : ℕ} : 2^m*B ≤ e*w → Ledger B n E W →
      Ledger B (m+n) (e+E) (w+W)

theorem quadratic {B n E W : ℕ} (h : Ledger B n E W) :
    n^2*B ≤ 2*E*W := by
  induction h with
  | empty => simp
  | @cons m e w n E W cost _ ih =>
    by_cases hz : B = 0
    · simp [hz]
    have h1 : (m*B)^2 ≤ e*(2*w*B) := by
      have hh := Nat.mul_le_mul_right B (exp_cost m)
      have hl : m^2*B ≤ 2*(e*w) := by nlinarith
      nlinarith [Nat.mul_le_mul_right B hl]
    have h2 : (n*B)^2 ≤ E*(2*W*B) := by
      nlinarith [Nat.mul_le_mul_right B ih]
    have h3 := aggregate _ _ _ _ _ _ h1 h2
    apply Nat.le_of_mul_le_mul_right _ (show B > 0 by omega)
    nlinarith
#print axioms exp_cost
#print axioms aggregate
#print axioms quadratic
end Prices
