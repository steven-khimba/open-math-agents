import Mathlib.Tactic
namespace CollectiveReturns1052

theorem reach (S : ℕ → ℝ) (B L : ℝ)
    (init : S 0 = 0) (hB : 0 ≤ B)
    (step : ∀ i, S (i+1) ≤ S i + B * (S i + L)) (n : ℕ) :
    S n + L ≤ (1+B)^n * L := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    rw [pow_succ]
    have h := mul_le_mul_of_nonneg_left ih (show 0 ≤ 1+B by linarith)
    linarith [step n]

-- Incoming and outgoing log totals have a common internal part.
theorem cancel (I M J E A : ℝ) (col : E = I + J)
    (row : M + J = E + A) (abundance : A < 1) :
    M < I + 1 := by linarith

-- Charge each zero-cost group to at most one slot per ordered pair.
theorem sum_cost {ι : Type} (s : Finset ι) (w z t : ι → ℝ) (r H : ℝ)
    (localBound : ∀ i ∈ s, t i ≤ 2*w i + z i)
    (exceptional : ∑ i ∈ s, z i ≤ r*(r-1))
    (cost : ∑ i ∈ s, w i < H+1) :
    ∑ i ∈ s, t i < 2*(H+1)+r*(r-1) := by
  have h := Finset.sum_le_sum localBound
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at h
  linarith

#print axioms reach
#print axioms cancel
#print axioms sum_cost
end CollectiveReturns1052
