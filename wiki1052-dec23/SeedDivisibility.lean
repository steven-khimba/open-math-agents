import Mathlib.Tactic
namespace SeedDivisibility1052

-- A zero below a vertex forces a zero at or above that point.
theorem lift_zero (f : ℝ → ℝ) (s : ℝ) (hs : 0 < s) (h : s < 1)
    (hc : ContinuousOn f (Set.Icc s 1)) (h0 : f s = -1) (h1 : 0 < f 1) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ f t = 0 := by
  obtain ⟨t, ht, he⟩ := intermediate_value_Icc h.le hc
    (show (0:ℝ) ∈ Set.Icc (f s) (f 1) from ⟨by linarith, h1.le⟩)
  refine ⟨t, hs.trans_le ht.1, lt_of_le_of_ne ht.2 ?_, he⟩
  intro e
  rw [e] at he
  linarith

theorem obstruction (Q F Y : ℝ → ℝ) (h : ∀ t > 0, F t * Q t = Y t)
    (pos : ∀ t > 0, 0 < Y t) (s : ℝ) (hs : 0 < s) (z : F s = 0) : False := by
  have he := h s hs
  rw [z,zero_mul] at he
  exact (pos s hs).ne he

-- The truncated inverse has an exact polynomial error.
theorem geom_error (x : ℝ) (n : ℕ) :
    (1-x) * (∑ i ∈ Finset.range n, x^i) = 1-x^n := by
  have h := geom_sum_mul x n
  linarith

#print axioms lift_zero
#print axioms obstruction
#print axioms geom_error
end SeedDivisibility1052
