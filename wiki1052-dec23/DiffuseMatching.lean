import Mathlib.Tactic
namespace DiffuseMatching1052

theorem block (first lastS mid internal exit : ℝ)
    (link : exit ≤ first) (endLink : exit ≤ lastS)
    (cases : internal ≤ mid + lastS ∨ internal ≤ first + mid) :
    internal + exit ≤ first + mid + lastS := by
  rcases cases with h|h <;> linarith

theorem rotateCosts {α : Type*} (V : Finset α) (loss : α → ℝ)
    (ne : V.Nonempty) (T : ℝ) (total : ∑ i ∈ V, loss i ≤ T) :
    ∃ i ∈ V, (V.card : ℝ) * loss i ≤ T := by
  by_contra! h
  have cmp := Finset.sum_lt_sum_of_nonempty ne h
  rw [Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum] at cmp
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left total (by positivity))) cmp

theorem combine (M retained S R err cut : ℝ)
    (lost : M - retained ≤ cut)
    (pieces : retained ≤ S + err) (capacity : S ≤ R - 2 + err) :
    2 + M ≤ R + cut + 2*err := by linarith

theorem heavy {α : Type*} (V : Finset α) (t H : α → ℝ)
    (C : ℝ) (big : ∀ i ∈ V, C*t i ≤ H i) :
    C * (∑ i ∈ V, t i) ≤ ∑ i ∈ V, H i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum big

#print axioms block
#print axioms rotateCosts
#print axioms combine
#print axioms heavy
end DiffuseMatching1052
