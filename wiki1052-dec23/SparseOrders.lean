import Mathlib.Tactic
namespace SparseOrders1052

-- The prime power recovered from a row cannot encode two half-orders.
theorem decode (x y d f : ℕ) (order : ℕ → ℕ)
    (hx : order x = 2*d) (hy : order y = 2*f) (same : x+1 = y+1) :
    d = f := by
  have h : x = y := by omega
  subst y
  omega

-- At least one row has small combined cost and position.
theorem cheap_row (b : ℕ) (hb : 0 < b) (E : ℕ → ℝ) (T c : ℝ)
    (total : ∑ i ∈ Finset.range b, E i ≤ T) :
    ∃ i ∈ Finset.range b, E i + c * i ≤ T / b + c * (b-1:ℝ) / 2 := by
  have hpos : (0:ℝ) < b := by exact_mod_cast hb
  have tri : 2 * ∑ i ∈ Finset.range b, (i : ℝ) = b * (b-1:ℝ) := by
    clear total
    clear hpos hb
    induction b with
    | zero => simp
    | succ b ih =>
      rw [Finset.sum_range_succ, Nat.cast_succ]
      nlinarith
  by_contra! h
  have more := Finset.sum_lt_sum_of_nonempty (Finset.nonempty_range_iff.mpr hb.ne') h
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Finset.sum_add_distrib,
      ← Finset.mul_sum, mul_add, mul_div_cancel₀ _ hpos.ne'] at more
  nlinarith [congrArg (fun z : ℝ => c*z) tri]

-- Optimising the average with b=ceil(x), T=c*x^2/2.
theorem round_up (b x c T : ℝ) (hb : 0 < b) (h0 : 0 ≤ x) (hx : x ≤ b) (hc : 0 ≤ c)
    (hle : b ≤ x+1) (ht : 2*T=c*x^2) :
    T/b + c*(b-1)/2 ≤ c*x := by
  rw [← le_sub_iff_add_le, div_le_iff₀ hb]
  nlinarith [mul_nonneg hc (show 0 ≤ b-(b-x)^2 by
    nlinarith [sq_nonneg (b-x), mul_nonneg (sub_nonneg.mpr hx)
      (show 0 ≤ 1-(b-x) by linarith)] )]

-- The sum of square roots of costs over the selected blocks.
theorem combine {ι : Type*} (s : Finset ι) (w : ι → ℝ) (T : ℝ)
    (budget : (s.card : ℝ) * (∑ i ∈ s, (w i)^2) ≤ T) :
    (∑ i ∈ s, w i)^2 ≤ T := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1:ℝ)) w
  simp only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one] at h
  exact h.trans budget

-- Every block occurs in at most a 1/b fraction of the partitions.
-- Sum the incidence inequality and extract a single cheap partition.
theorem select_partition {ι κ : Type*} (P : Finset ι) (D : Finset κ)
    (hp : P.Nonempty) (b : ℝ) (cost : κ → ℝ) (wt : ι → κ → ℝ)
    (nonneg : ∀ j ∈ D, 0 ≤ cost j)
    (freq : ∀ j ∈ D, b * (∑ i ∈ P, wt i j) ≤ (P.card : ℝ)) :
    ∃ i ∈ P, b * (∑ j ∈ D, wt i j * cost j) ≤ ∑ j ∈ D, cost j := by
  by_contra! h
  have more := Finset.sum_lt_sum_of_nonempty hp h
  rw [Finset.sum_const, nsmul_eq_mul, ← Finset.mul_sum, Finset.sum_comm,
    Finset.mul_sum, Finset.mul_sum] at more
  refine (not_le.mpr more) (Finset.sum_le_sum ?_)
  intro j hj
  rw [← Finset.sum_mul, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right (freq j hj) (nonneg j hj)

#print axioms select_partition
#print axioms decode
#print axioms cheap_row
#print axioms round_up
#print axioms combine
end SparseOrders1052
