import Mathlib.Tactic
namespace BoundaryCovers1052

-- The old count and log canonical height agree up to a small error.
-- The enlarged count pays for the newly added local contact.
theorem new_contact {h n e d s t ε : ℝ} (hold : n ≤ h+ε)
    (hnew : h+e ≤ n+d+ε) (hloc : s ≤ e-d+t+ε) :
    s ≤ t + 3*ε := by linarith

theorem discrepancy {h n r ε : ℝ} (hold : n ≤ h+ε)
    (hnew : h+r ≤ n+ε) : r ≤ 2*ε := by linarith

theorem reconstruct {x i l y : ℚ} (hi : i ≠ 0)
    (h : (x+1)*i = l*y) : x = l*(y/i)-1 := by
  rw [← mul_div_assoc, ← h, mul_div_cancel_right₀ _ hi]
  ring

theorem centre_order {m n : ℕ} {a v : ℚ} (h : (m:ℚ)*v = 1)
    (ha : a = (n:ℚ)*v) : a = (n:ℚ)/m := by
  have hm : (m:ℚ) ≠ 0 := by intro hz; rw [hz,zero_mul] at h; norm_num at h
  apply (eq_div_iff hm).2
  rw [ha, mul_assoc, mul_comm v, h, mul_one]

-- The weight of the contribution of one supplier, or to one receiver.
theorem capacity {ι : Type} (s : Finset ι) (b H : ι → ℝ) (M C : ℝ)
    (hm : 0 < M) (hc : 0 ≤ C)
    (hb : ∀ i ∈ s, 0 ≤ b i) (hh : ∀ i ∈ s, 0 < H i)
    (hcmp : ∀ i ∈ s, M ≤ C*H i) (hs : ∑ i ∈ s, b i ≤ M) :
    ∑ i ∈ s, b i / H i ≤ C := by
  calc
    _ ≤ ∑ i ∈ s, C * b i / M := by
      apply Finset.sum_le_sum
      intro i hi
      apply (div_le_div_iff₀ (hh i hi) hm).2
      nlinarith [mul_le_mul_of_nonneg_left (hcmp i hi) (hb i hi)]
    _ = C * (∑ i ∈ s, b i) / M := by rw [← Finset.sum_div, Finset.mul_sum]
    _ ≤ C := (div_le_iff₀ hm).2 (mul_le_mul_of_nonneg_left hs hc)

-- One earlier witness for each removed target.
theorem cover {ι τ : Type} [DecidableEq ι] (R : Finset τ) (f : τ → ι)
    (paid : ι → τ → Prop) (h : ∀ q ∈ R, paid (f q) q) :
    (R.image f).card ≤ R.card ∧ ∀ q ∈ R, ∃ i ∈ R.image f, paid i q := by
  refine ⟨Finset.card_image_le, ?_⟩
  intro q hq
  exact ⟨f q, Finset.mem_image_of_mem f hq, h q hq⟩

#print axioms new_contact
#print axioms discrepancy
#print axioms reconstruct
#print axioms centre_order
#print axioms capacity
#print axioms cover
end BoundaryCovers1052
