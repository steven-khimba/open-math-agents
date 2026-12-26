import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LayerPatterns1052

theorem marker (x y T e m H : ℝ)
    (hx : T - 1 - m*e - e ≤ |x|) (hy : |y| ≤ H*e)
    (budget : (H+m+1)*e+1 < T) : x+y ≠ 0 := by
  intro h
  have he : x = -y := by linarith
  rw [he, abs_neg] at hx
  linarith

theorem first_bin (k j u s b w base : ℝ)
    (hj : k+2 ≤ j) (hu : 0 < u) (hs : s < u)
    (hb : j*u ≤ b) (hw : b = max w base)
    (ht : base < (k+1)*u+s) : (k+1)*u+s < w := by
  have hl : (k+1)*u+s < b := by nlinarith
  rw [hw] at hl
  rcases max_choice w base with h|h
  · rwa [h] at hl
  · rw [h] at hl
    linarith

theorem rank_trade (m r A B h c : ℝ)
    (hr : 0 ≤ r) (hh : 0 < h)
    (base : h*h ≤ m * (r*(A+r*B))) (ms : m ≤ c*h)
    (hp : 0 ≤ A+r*B) :
    h ≤ c*(r*A+r*r*B) := by
  have ht := base.trans (mul_le_mul_of_nonneg_right ms (mul_nonneg hr hp))
  apply le_of_mul_le_mul_left _ hh
  linarith

theorem volume_cost (T p q z : ℝ)
    (ht : 0 < T) (hp : 8*p ≤ T) (hq : 8*q ≤ T)
    (hz : 8*z ≤ T) : p+q+z<T/2 := by linarith

#print axioms marker
#print axioms first_bin
#print axioms rank_trade
#print axioms volume_cost
end LayerPatterns1052
