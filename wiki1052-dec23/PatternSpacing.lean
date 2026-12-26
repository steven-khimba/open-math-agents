import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PatternSpacing1052

def poly (a b c x : ℤ) := a*x^2+b*x+c

theorem determinant (a b c x y z : ℤ) :
    (y-z)*poly a b c x + (z-x)*poly a b c y + (x-y)*poly a b c z =
    a*(x-y)*(x-z)*(y-z) := by
  unfold poly
  ring

theorem common (a b c x y z g : ℤ)
    (hx : g ∣ poly a b c x) (hy : g ∣ poly a b c y) (hz : g ∣ poly a b c z) :
    g ∣ a*(x-y)*(x-z)*(y-z) := by
  obtain ⟨u, hu⟩ := hx
  obtain ⟨v, hv⟩ := hy
  obtain ⟨w, hw⟩ := hz
  refine ⟨(y-z)*u+(z-x)*v+(x-y)*w, ?_⟩
  rw [← determinant a b c x y z, hu, hv, hw]
  ring

theorem reduction (x B : ℤ) :
    2*(x-1)*(B*x-1)-1-1=2*x*(B*x-(B+1)) := by ring

#print axioms determinant
#print axioms common
#print axioms reduction
end PatternSpacing1052
