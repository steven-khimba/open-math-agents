import Mathlib.Tactic
namespace CommonSupply1052

-- Ordered subsets: contraction by grouping disjoint coordinate blocks.
theorem blocks (d budget : ℝ) (r k : ℕ) (hk : 0 < k) (hkr : k ≤ r)
    (hd : 0 ≤ d) (hb : (↑(r / k) : ℝ) * d ≤ budget) :
    (r : ℝ) * d ≤ 2 * k * budget := by
  have hm : r < (r / k + 1) * k := Nat.div_lt_iff_lt_mul hk |>.mp (by omega)
  have ho : 1 ≤ r / k := (Nat.le_div_iff_mul_le hk).mpr (by simpa)
  have hx : r ≤ 2 * k * (r / k) := by
    calc
      r ≤ (r / k + 1) * k := hm.le
      _ ≤ (2 * (r / k)) * k := Nat.mul_le_mul_right _ (by omega)
      _ = _ := by ring
  have hr : (r:ℝ) ≤ 2 * k * (↑(r / k) : ℝ) := by exact_mod_cast hx
  calc
    _ ≤ 2 * k * (↑(r / k) : ℝ) * d := mul_le_mul_of_nonneg_right hr hd
    _ = 2 * k * ((↑(r / k) : ℝ) * d) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hb (by positivity)

theorem deficit (x y z : ℝ) (h : x ≤ y) :
    max (z-y) 0 ≤ |z-x| := by
  exact max_le (le_trans (by linarith : z-y ≤ z-x) (le_abs_self _)) (abs_nonneg _)

theorem common (N d C eps : ℝ) (hd : 0 < d) (hn : 0 < N)
    (h : |d*C/N-1| ≤ eps) :
    (1-eps)*N/d ≤ C := by
  rw [div_le_iff₀ hd]
  have hl := (abs_le.mp h).1
  have hh : 1-eps ≤ d*C/N := by linarith
  rw [le_div_iff₀ hn] at hh
  linarith
#print axioms blocks
#print axioms deficit
#print axioms common
end CommonSupply1052
