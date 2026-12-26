import Mathlib.Tactic
namespace StrictReturn1052

theorem size_gap (a f s u c g v d b z : ℝ)
    (hs : s=a+f+v) (hu : u+b=a+1-c+d+z) (hg : g=a+s+u) :
    g=3*a+d+f+v+z+1-c-b := by linarith

theorem seed_power (x y m : ℝ) (hy : 0 ≤ y) (hx : x= m*y)
    (hm : 2 ≤ m) : x ≤ 2*(x-y) := by nlinarith

theorem descend (x y u v w i o : ℚ)
    (h : i*(x+1)=o*y) (hx : u*x=v+w) :
    (u*o)*y = i*v + i*(w+u) := by
  linear_combination -u*h + i*hx

theorem positive_shift (x b c : ℝ) (hx : 0 ≤ x) (hb : 0 ≤ b) (hc : 0 < c) :
    0 < b*x+c := by positivity

#print axioms size_gap
#print axioms seed_power
#print axioms descend
#print axioms positive_shift
end StrictReturn1052
