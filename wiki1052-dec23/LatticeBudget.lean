import Mathlib.Tactic
namespace LatticeBudget1052

-- The chain errors are 0, r, r+s.
theorem chain_width (r s E x y : ℝ)
    (hr : |r| ≤ E) (hs : |s| ≤ E) (ht : |r+s| ≤ E)
    (hx : x = 0 ∨ x = r ∨ x = r+s) (hy : y = 0 ∨ y = r ∨ y = r+s) :
    x-y ≤ E := by
  rw [abs_le] at hr hs ht
  rcases hx with h|h|h <;> rcases hy with g|g|g <;> linarith

-- Coincident degrees of two negative terms, after scaling.
theorem chain_collision (x y z : ℝ)
    (hx : |x| ≤ 4) (hy : |y| ≤ 4) (hz : |z| ≤ 5) :
    x^2 + (y+z)^2 ≤ 97 := by
  have ha : |y+z| ≤ 9 := by linarith [abs_add_le y z]
  have hb := pow_le_pow_left₀ (abs_nonneg x) hx 2
  have hc := pow_le_pow_left₀ (abs_nonneg (y+z)) ha 2
  rw [sq_abs] at hb hc
  linarith

theorem fork_collision (x y z w : ℝ)
    (hx : |x| ≤ 2) (hy : |y| ≤ 2) (hz : |z| ≤ 2) (hw : |w| ≤ 1) :
    x^2 + (y+z)^2 + w^2 ≤ 21 := by
  have ha : |y+z| ≤ 4 := by linarith [abs_add_le y z]
  have hb := pow_le_pow_left₀ (abs_nonneg x) hx 2
  have hc := pow_le_pow_left₀ (abs_nonneg (y+z)) ha 2
  have hd := pow_le_pow_left₀ (abs_nonneg w) hw 2
  rw [sq_abs] at hb hc hd
  linarith

theorem volume :
    (473/200 : ℚ)^3 > 66/5 ∧ (331/100 : ℚ)^4 > 120 ∧
    (21 : ℕ)^5 < 2^22 ∧ (97 : ℕ)^5 < 2^33 := by norm_num

theorem all_bound (x D S : ℝ) (hx : 0 < x)
    (h : x^4 ≤ S + 10/3*x^3*D) (hs : S ≤ 4*x^4/9) :
    x ≤ 6*D := by
  apply le_of_mul_le_mul_right _ (pow_pos hx 3)
  nlinarith
theorem outside_two_mod_four (x D S : ℝ) (hx : 0 < x)
    (h : x^4 ≤ S + 10/3*x^3*D) (hs : S ≤ x^4/6) :
    x ≤ 4*D := by
  apply le_of_mul_le_mul_right _ (pow_pos hx 3)
  nlinarith
#print axioms chain_width
#print axioms chain_collision
#print axioms fork_collision
#print axioms volume
#print axioms all_bound
#print axioms outside_two_mod_four
end LatticeBudget1052
