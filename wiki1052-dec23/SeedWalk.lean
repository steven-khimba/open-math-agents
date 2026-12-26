import Mathlib

/-!
Finite weighted walks for Erdős 1052. The normalisation is from apocsupply's
Left to Solve desk note 3008832 (23 December 2026). The seed input b records
the missing part of each incoming column as in the supplier_sum identity,
LTS Wiki 2857928. This file checks the abstract finite identity only.
-/
namespace SeedWalk
open Finset
variable {ι : Type*} [Fintype ι]

def step (W : ι → ι → ℚ) (x : ι → ℚ) (p : ι) : ℚ := ∑ q, W p q * x q

theorem finite_budget (W : ι → ι → ℚ) (b : ι → ℚ)
    (column : ∀ q, b q + ∑ p, W p q = 1) (x : ι → ℚ) (N : ℕ) :
    (∑ j ∈ range N, ∑ q, b q * ((step W)^[j] x) q) +
      (∑ q, ((step W)^[N] x) q) = ∑ q, x q := by
  have one (y : ι → ℚ) : (∑ q, b q * y q) + (∑ p, step W y p) = ∑ q, y q := by
    unfold step
    rw [sum_comm (f := fun p q => W p q * y q), ← sum_add_distrib]
    apply sum_congr rfl
    intro q _
    rw [← sum_mul, ← add_mul, column q, one_mul]
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, Function.iterate_succ_apply', add_assoc, one, ih]

theorem finite_upper (W : ι → ι → ℚ) (b : ι → ℚ)
    (column : ∀ q, b q + ∑ p, W p q = 1) (x : ι → ℚ)
    (hw : ∀ p q, 0 ≤ W p q) (hx : ∀ q, 0 ≤ x q) (N : ℕ) :
    (∑ j ∈ range N, ∑ q, b q * ((step W)^[j] x) q) ≤ ∑ q, x q := by
  have pos : ∀ q, 0 ≤ ((step W)^[N] x) q := by
    induction N with
    | zero => exact hx
    | succ k ih =>
      intro q
      rw [Function.iterate_succ_apply']
      exact sum_nonneg fun r _ => mul_nonneg (hw q r) (ih r)
  exact (le_add_of_nonneg_right (sum_nonneg fun q _ => pos q)).trans_eq
    (finite_budget W b column x N)

#print axioms finite_budget
#print axioms finite_upper
end SeedWalk
