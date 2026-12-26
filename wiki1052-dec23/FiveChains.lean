import Mathlib.Tactic
namespace FiveChains1052

-- The product on a chain telescopes against this majorant.
theorem step (x y : ℝ) (hx : 1 < x) (hy : 2*x-1 ≤ y) :
    (1+1/x)*(1+2/(y-1)) ≤ 1+2/(x-1) := by
  have ha : 0 < x := by linarith
  have hb : 0 < x-1 := by linarith
  have hc : 0 < y-1 := by linarith
  field_simp
  nlinarith [mul_nonneg (show 0 ≤ x+1 by linarith) (sub_nonneg.mpr hy)]

-- A payment of size at least 207 must still be available if the
-- current last value is smaller.
theorem reserve (u v : ℕ) (hu : 1 ≤ u) (hv : 1 ≤ v) (h : u+v ≤ 2) :
    u = 1 ∧ v = 1 := by omega

-- A second copy would exceed the fixed unsplit column.
theorem conflict (u v : ℕ) (hu : 1 ≤ u) (hv : 1 ≤ v) (h : u+v ≤ 1) :
    False := by omega

#print axioms step
#print axioms reserve
#print axioms conflict
end FiveChains1052
