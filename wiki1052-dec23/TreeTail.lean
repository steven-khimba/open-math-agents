import Mathlib.Tactic
namespace TreeTail1052

theorem affine_update (a b c d z : ℚ) :
    c * (a*z-b) - d = (c*a)*z - (c*b+d) := by ring

theorem negative_at_cut (x a b : ℝ) (hx : x ≤ 0) (ha : 0 < a) (hb : 0 < b) :
    a*x-b < 0 := by nlinarith

theorem height_union (H p s z r w : ℝ)
    (hcontact : H-s ≤ p+r+w) (hsave : r+s ≤ z) :
    H-p ≤ z+w := by linarith

theorem tail_fraction (H f p t z w : ℝ) (hf : 2 ≤ f) (hp : f*p=H)
    (hpos : 0 ≤ p) (hbalance : t+z ≤ H+w) (hheight : H-p ≤ z+w) :
    2*t ≤ H+4*w := by nlinarith

#print axioms affine_update
#print axioms negative_at_cut
#print axioms height_union
#print axioms tail_fraction
end TreeTail1052
