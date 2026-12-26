import Mathlib.Tactic
namespace TreeRamification1052

theorem tensor_order (a b : ℤ) (ha : 0 ≤ a) (hb : -1 ≤ b)
    (h : a = 0 → 0 ≤ b) : 0 ≤ a + b := by omega

theorem no_unramified_root (e v : ℕ) (he : 2 ≤ e) : e * v ≠ 1 := by
  intro h
  have hv : 0 < v := Nat.pos_of_mul_pos_left (by omega : 0 < e * v)
  nlinarith

theorem crossing_slope (b start slope : ℝ) (hb : 0 < b) (hs : 0 < start)
    (h : start ≤ -b*slope) : slope < 0 := by
  by_contra! h'
  nlinarith

theorem zero_propagates (m x y : ℝ) (hx : x = 0) : m*x*y-1 < 0 := by
  rw [hx]
  norm_num

#print axioms tensor_order
#print axioms no_unramified_root
#print axioms crossing_slope
#print axioms zero_propagates
end TreeRamification1052
