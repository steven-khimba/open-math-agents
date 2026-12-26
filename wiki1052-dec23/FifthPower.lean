import Mathlib.Tactic
namespace FifthPower1052

theorem deep_budget (a g m r y t err : ℝ)
    (lo : 3*a+m-err ≤ g) (hi : g ≤ 3*a+2*t+err)
    (rem : r+y ≤ m) (hr : t-1 ≤ r) (hy : t-2 ≤ y) :
    m-r-y ≤ 2*err+3 ∧ r ≤ t+2*err+2 ∧ y ≤ t+2*err+1 := by
  constructor
  · linarith
  constructor <;> linarith

theorem excess (g a t d m e z : ℝ)
    (lo : 3*a+t+m+z-e ≤ g) (hi : g ≤ 3*a+t+d+e)
    (hm : d-e ≤ m) (hz : 0 ≤ z) : z ≤ 3*e ∧ m ≤ d+2*e := by
  constructor <;> linarith

theorem descend (p q : ℕ) (hp : 1 < p) (h : 2*q ≤ p+1) : q < p := by omega

theorem repeat_cost (p e t : ℝ) (hp : 0 ≤ p) (he : 2 ≤ e)
    (h : t ≤ p+1) : p-1 ≤ e*p-t := by nlinarith

theorem fifth (a t d g : ℝ) (ht : (1-d/3)*a ≤ t)
    (bound : 3*a+2*t+d*a ≤ g) : (5+d/3)*a ≤ g := by nlinarith

#print axioms deep_budget
#print axioms excess
#print axioms descend
#print axioms repeat_cost
#print axioms fifth
end FifthPower1052
