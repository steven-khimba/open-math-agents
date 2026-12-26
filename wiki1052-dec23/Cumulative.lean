import Mathlib.Tactic
namespace Cumulative1052

-- One interval of the multiplicative recurrence.
theorem step (old nextV v t : ℝ) (hp : 0 < old)
    (h : nextV / old - 1 ≤ v / old * t) :
    nextV - old ≤ v * t := by
  field_simp at h
  nlinarith

theorem telescope (n : ℕ) (u w : ℕ → ℝ)
    (h : ∀ i < n, u (i+1) - u i ≤ w i) :
    u n - u 0 ≤ ∑ i ∈ Finset.range n, w i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := h n (by omega)
    linarith

theorem odd_case (m v : ℝ) (hm : 0 ≤ m) (hv : v ≤ 3/4)
    (h : 16/15 - 1 ≤ v*m) : 4/45 ≤ m := by nlinarith

theorem small_case (m v : ℝ) (hm : 0 ≤ m) (hv : v ≤ 3/4)
    (h : 2/(2-1/20000000000) - 1 ≤ v*m) : 1/30000000000 ≤ m := by
  have hh : v*m ≤ 3/4*m := mul_le_mul_of_nonneg_right hv hm
  linarith

#print axioms step
#print axioms telescope
#print axioms odd_case
#print axioms small_case
end Cumulative1052
