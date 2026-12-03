import Mathlib

namespace FrontierVisitPolynomial

theorem three_paths {L r : ℝ} (hr : 0 ≤ r) (hrL : r ≤ L)
    (hvisit : 1 + L * (2 - L) * r ≤ r * (L - 1)) :
    0 ≤ L ^ 3 - L ^ 2 - L - 1 := by
  let a := L - 1 - L * (2 - L)
  have hra : 1 ≤ r * a := by
    dsimp [a]
    nlinarith only [hvisit]
  have ha : 0 ≤ a := by
    by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos hr h.le]
  have hLa : 1 ≤ L * a := hra.trans (mul_le_mul_of_nonneg_right hrL ha)
  dsimp [a] at hLa
  nlinarith only [hLa]

theorem four_paths {L r : ℝ} (hL : 0 ≤ L) (hL2 : L ≤ 2) (hrL : r ≤ L)
    (hderiv : L * (2 - L) * (1 + 2 * L) ≤ L - 1)
    (hvisit : 1 + L * (2 - L) * (r + r ^ 2) ≤ r * (L - 1)) :
    0 ≤ L ^ 4 - L ^ 3 - L ^ 2 - L - 1 := by
  have ha : 0 ≤ L * (2 - L) := mul_nonneg hL (sub_nonneg.mpr hL2)
  have hb : L * (2 - L) * (1 + L + r) ≤ L - 1 := by
    refine le_trans (mul_le_mul_of_nonneg_left ?_ ha) hderiv
    linarith
  have hgap := mul_nonneg (sub_nonneg.mpr hrL) (sub_nonneg.mpr hb)
  nlinarith only [hgap, hvisit]

#print axioms three_paths
#print axioms four_paths
end FrontierVisitPolynomial
