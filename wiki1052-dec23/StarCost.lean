import Mathlib.Tactic
namespace StarCost1052

theorem pair_digit (x y u v : ℤ)
    (hu : x=1-u) (hv : y=1-v) :
    x*y-(1-u-v)=u*v := by rw [hu,hv]; ring

theorem second_digit (x : ℤ) :
    (1+x)*(1-x+x^2) = 1+x^3 := by ring

theorem opposite_sign (x k : ℤ) (hx : 0 < x)
    (h : 2*x=4*x*k) : False := by
  have hh : 1=2*k := mul_left_cancel₀ (show 2*x ≠ 0 by positivity)
    (by linear_combination h)
  omega

theorem repeated_share (x t e : ℝ) (hx : 1 ≤ x)
    (he : 3 ≤ e) (ht : t ≤ x+1) : x/3 ≤ x-t/e := by
  rw [le_sub_comm, div_le_iff₀ (by linarith : 0 < e)]
  nlinarith

theorem cheap_copy (x t e L : ℝ) (he : 3 ≤ e)
    (h : x-t/e < L) (ht : 0 ≤ t) : x-t < L := by
  have : t/e ≤ t := (div_le_iff₀ (by linarith : 0 < e)).mpr (by nlinarith)
  linarith

theorem price (x y c L : ℝ) (hx : L ≤ x) (hy : L ≤ y)
    (h : x+y ≤ c) : 2*L ≤ c := by linarith

#print axioms pair_digit
#print axioms second_digit
#print axioms opposite_sign
#print axioms repeated_share
#print axioms cheap_copy
#print axioms price
end StarCost1052
