import Mathlib.Tactic
namespace Capacity1052

-- A product of fixed length lands in just one sign class.
theorem product_sign {A : Type*} [CommRing A] (K : ℕ) {ι : Type*}
    (z : ι → A) (s : Finset ι) (h : ∀ i ∈ s, z i ^ K = -1) :
    (∏ i ∈ s, z i)^K = (-1:A)^s.card := by
  rw [← Finset.prod_pow]
  calc
    _ = ∏ _i ∈ s, (-1:A) := Finset.prod_congr rfl h
    _ = _ := by simp

-- A column split into three weight ranges above 2/K.
theorem column (top middle lower u : ℝ)
    (ht : top ≤ 1) (hm : middle ≤ 9*u) (hl : lower ≤ 8*u^2) :
    top + middle + lower ≤ 1 + 9*u + 8*u^2 := by linarith

-- Fractional charging to the largest b rows with threshold t.
theorem threshold (excess total cutoff weight b : ℝ)
    (h : total ≤ excess + cutoff * weight)
    (ht : 0 ≤ cutoff) (hw : weight ≤ b) :
    total ≤ excess + cutoff*b := by nlinarith

theorem absorbed (count b loss c K : ℝ)
    (h : count*(1-loss) ≤ c*b + 2*b/K*count)
    (hk : 0 < K) (hn : 0 < count) :
    (1-loss)*K ≤ (2+c*K/count)*b := by
  field_simp at h ⊢
  nlinarith

#print axioms product_sign
#print axioms column
#print axioms threshold
#print axioms absorbed
end Capacity1052
