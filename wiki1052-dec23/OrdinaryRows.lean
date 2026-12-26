import Mathlib.Tactic
namespace OrdinaryRows1052

theorem forest {m f l s e : ℝ} (hl : l ≤ s+e)
    (hm : m ≤ s+l-f+e) : m ≤ 2*s-f+2*e := by linarith

theorem counts {s₀ s₁ m f r₀ r₁ t b e : ℝ}
    (hm : m ≤ 2*s₁-f+2*e) (ht : t ≤ s₀+2*f+e)
    (h₀ : r₀ ≤ s₀+2*f+t) (h₁ : r₁ ≤ s₁+2*(m-f)+m)
    (hb : b ≤ r₀+8-t) :
    r₀+r₁ ≤ 2*s₀+7*s₁-f+7*e ∧ b ≤ s₀+2*f+8 := by
  constructor <;> linarith

theorem price {L M r b f x y e : ℝ} (hL : 0 < L) (hM : 0 < M)
    (h : L ≤ 2*M) (hx : 0 ≤ x)
    (hr : r ≤ 2*x+7*y-f+7*e) (hb : b ≤ x+2*f+8) (hf : f ≤ y+e) :
    r*L+b*M ≤ (6*L+2*M)*(x+y)+6*e*L+(2*e+8)*M := by
  have hp := mul_le_mul_of_nonneg_right hr hL.le
  have hq := mul_le_mul_of_nonneg_right hb hM.le
  have hs := mul_le_mul_of_nonneg_right hf (sub_nonneg.mpr h)
  have ht : 0 ≤ x*(4*L+M) := by positivity
  linarith

theorem ratio_test : let l : ℚ := 1+1/(53949/100000)
    1+l < l^2 := by norm_num

theorem coefficient : let l : ℚ := 1+1/(53949/100000)
    (1+l)^6*l^2 < 2^15 := by norm_num

#print axioms forest
#print axioms counts
#print axioms price
#print axioms ratio_test
#print axioms coefficient
end OrdinaryRows1052
