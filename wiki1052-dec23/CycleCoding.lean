import Mathlib.Tactic
namespace CycleCoding1052

theorem label_cost (u rep src pay : ℝ) (h : 2*rep + src ≤ u) :
    rep + (src+pay)/2 ≤ (u+pay)/2 := by linarith

theorem ratio (x y : ℝ) (hx : 1 ≤ x) (hy : 2 ≤ y) :
    9 * (2*x+y) ≤ 4*(x+y)^2 := by
  nlinarith [sq_nonneg (x+y-3)]

theorem tally (u pay : ℝ) (hu : u ≤ 31/20) (hp : pay ≤ 11/25) :
    (u+pay)/2 ≤ 199/200 := by linarith

theorem representative {α : Type*} (s : Finset α) (w : α → ℝ)
    (r : α) (low : ∀ q ∈ s, w r ≤ w q) (large : 2 ≤ s.card)
    (hn : 0 ≤ w r) : 2 * w r ≤ ∑ q ∈ s, w q := by
  calc
    2 * w r ≤ (s.card : ℝ) * w r := by
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast large) hn
    _ = ∑ _q ∈ s, w r := by simp
    _ ≤ _ := Finset.sum_le_sum low

theorem tangent (x y h w : ℝ) (hx : 1 ≤ x) (hy : 2 ≤ y+w)
    (hs : h^2 ≤ 2*x+y) : 3/2*h ≤ x+y+5/8*w := by
  nlinarith [sq_nonneg (h-2)]

end CycleCoding1052
#print axioms CycleCoding1052.tangent
#print axioms CycleCoding1052.label_cost
#print axioms CycleCoding1052.ratio
#print axioms CycleCoding1052.tally
#print axioms CycleCoding1052.representative
