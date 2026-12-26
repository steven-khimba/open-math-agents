import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace VirtualPairs1052

theorem collision (d L Y H G : ℝ) (hd : 0 < d) (hy : 0 < Y)
    (sq : L^2 ≤ 2*d) (lower : d*Y ≤ L*(H+G))
     : d*Y^2 ≤ 2*(H+G)^2 := by
  have t := pow_le_pow_left₀ (mul_nonneg hd.le hy.le) lower 2
  have u := mul_le_mul_of_nonneg_right sq (sq_nonneg (H+G))
  apply le_of_mul_le_mul_left _ hd
  nlinarith

theorem separated (d Y H G x : ℝ) (hy : 0 < Y) 
    (hd : 32*x^2 < d) (hH : H < 2*x*Y) (hG : G < 2*x*Y)
    (hs : 0 ≤ H+G) (bound : d*Y^2 ≤ 2*(H+G)^2) : False := by
  have hh : H+G ≤ 4*x*Y := by linarith
  have t := pow_le_pow_left₀ hs hh 2
  have u := mul_lt_mul_of_pos_right hd (sq_pos_of_pos hy)
  nlinarith

theorem tail (j : ℕ) :
    ((j:ℝ)+1)/2^j =
      (2*(j:ℝ)+4)/2^j - (2*((j:ℝ)+1)+4)/2^(j+1) := by
  rw [pow_succ]
  field_simp
  ring

theorem trim (x d y : ℕ) (h : Odd y) : x^d+1 ∣ x^(d*y)+1 := by
  rw [pow_mul]
  simpa only [one_pow] using h.nat_add_dvd_pow_add_pow (x^d) 1

#print axioms collision
#print axioms separated
#print axioms tail
#print axioms trim
end VirtualPairs1052
