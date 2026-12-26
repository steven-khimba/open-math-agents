import Mathlib.Tactic
namespace ColumnLoss1052
-- For every fixed odd part m, the exponent of two can be chosen
-- to give a reverse source -1 at the missing prime.
theorem hit {F : Type*} [Field F] (b m y : F) (q : ℕ)
    (gen : ∀ a : F, a ≠ 0 → ∃ i : ℕ, 1 ≤ i ∧ i < q ∧ b^i = a)
    (hm : m ≠ 0) (hy : y ≠ -1) :
    ∃ i : ℕ, 1 ≤ i ∧ i < q ∧ b^i*m*(-1)-1=y := by
  have hn : y+1 ≠ 0 := by intro h; apply hy; linear_combination h
  obtain ⟨i,hi,hu,he⟩ := gen (-(y+1)/m) (div_ne_zero (neg_ne_zero.mpr hn) hm)
  refine ⟨i, hi, hu, ?_⟩
  rw [he,div_mul_cancel₀ _ hm]
  ring

theorem two_steps {ι : Type*} [Fintype ι] (A : ι → ι → ℝ)
    (δ : ℝ) (hd : 0 ≤ δ) (hd' : δ ≤ 1) (dead : Finset ι)
    (nonneg : ∀ x y, 0 ≤ A x y)
    (empty : ∀ y ∈ dead, ∑ x, A x y = 0)
    (bd : ∀ y, ∑ x, A x y ≤ 1+δ/8)
    (escape : ∀ y ∉ dead, δ ≤ ∑ x ∈ dead, A x y)
    (y : ι) : ∑ x, (∑ z, A z x)*A x y ≤ 1-δ/2 := by
  classical
  have h : ∑ x, (∑ z, A z x)*A x y ≤
      ∑ x, ((1+δ/8)*A x y - (if x ∈ dead then A x y else 0)) := by
    apply Finset.sum_le_sum
    intro x _
    split_ifs with hx
    · rw [empty x hx]
      nlinarith [nonneg x y]
    · rw [sub_zero]
      exact mul_le_mul_of_nonneg_right (bd x) (nonneg x y)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_filter,
      show Finset.univ.filter (fun x => x ∈ dead) = dead by ext; simp] at h
  by_cases hy : y ∈ dead
  · rw [empty y hy] at h
    linarith [show 0 ≤ ∑ x ∈ dead, A x y from Finset.sum_nonneg fun i _ => nonneg i y]
  · nlinarith [escape y hy,mul_le_mul_of_nonneg_left (bd y) (show 0 ≤ 1+δ/8 by linarith)]

#print axioms hit
#print axioms two_steps
end ColumnLoss1052
