import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Heights

theorem cut (D R U V X B : ℕ) (h : U*R+D=V) (hd : 0<D)
    (hu : U ≤ B) (hs : X*D ≤ B*V) (hb : 1 ≤ B) :
    X ≤ B*(B*R+1) := by
  have ha : U*R+D ≤ (B*R+1)*D := by
    have := Nat.mul_le_mul_right R hu
    have := Nat.mul_le_mul_left (B*R) hd
    nlinarith
  apply Nat.le_of_mul_le_mul_right _ hd
  rw [mul_assoc B (B*R+1)]
  exact hs.trans (Nat.mul_le_mul_left _ (h ▸ ha : V ≤ (B*R+1)*D))

-- W = compressed height + 3B. x, y, z are consecutive past values.
theorem one_packet (T x B r : ℚ) (hb : 0 ≤ B)
    (hc : T ≤ B+x+r) (hr : 3*r ≤ T) :
    2*(T+3*B) ≤ 3*(x+3*B) := by linarith

theorem spike (T x y B : ℚ) (hb : 0 ≤ B)
    (hc : T ≤ B+x+y) :
    T+3*B ≤ (x+3*B)+(y+3*B) := by linarith

def rate : ℚ := 153/100
def peak : ℚ := 116/100

theorem regular (w x y z u : ℚ) (hu : 0 ≤ u)
    (hx : x ≤ rate^2*u) (hy : y ≤ peak*rate*u) (hz : z ≤ peak*u)
    (h : 2*w ≤ 3*x ∨ w ≤ 2*y ∨ w ≤ 3*z) :
    w ≤ rate^3*u := by
  unfold peak rate at *
  rcases h with h | h | h <;> linarith

theorem exceptional (w x y u : ℚ) (hu : 0 ≤ u)
    (hx : x ≤ rate^2*u) (hy : y ≤ peak*rate*u) (h : w ≤ x+y) :
    w ≤ peak*rate^3*u := by
  unfold peak rate at *
  linarith

theorem after_spike (w z u : ℚ) (hu : 0 ≤ u)
    (hz : z ≤ peak*u) (h : w ≤ 3*z) : w ≤ rate^3*u := by
  unfold peak rate at *
  linarith

#print axioms cut
#print axioms one_packet
#print axioms spike
#print axioms regular
#print axioms exceptional
#print axioms after_spike
end Heights
