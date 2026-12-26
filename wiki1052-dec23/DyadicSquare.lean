import Mathlib.Tactic
namespace DyadicSquare1052

theorem conic {K : Type*} [Field K] {p a b c x z : K}
    (hx : x ≠ 0) (hz : z*x=p+c) (hp : p^2=a*x^2-b*x+c^2) :
    x*(z^2-a)=2*c*z-b := by
  apply mul_right_cancel₀ hx
  linear_combination hp + (z*x+p-c)*hz

theorem local_obstruction {R : Type*} [CommRing R] {a b c x z : R}
    (hz : x*(z^2-a)=2*c*z-b) (ha : z^2=a) :
    b^2=4*a*c^2 := by
  rw [ha, sub_self, mul_zero] at hz
  have hb : b=2*c*z := by linear_combination hz
  rw [hb, ← ha]
  ring

theorem complete_square {R : Type*} [CommRing R] {p a b c x : R}
    (hp : p^2=a*x^2-b*x+c) (hd : b^2=4*a*c) :
    4*a*p^2=(2*a*x-b)^2 := by linear_combination 4*a*hp - hd

theorem aligned_discriminant (A B C t h : ℤ)
    :
    (B*h)^2-4*(A*t*h)*C=h*(B^2*h-4*A*C*t) := by ring

theorem path_square {u f g c t h : ℚ} (hu : u ≠ 0)
    (hd : (u*g)^2*h=4*(u*f)*c*t) :
    u*g^2*h=4*f*c*t := by
  apply mul_left_cancel₀ hu
  linear_combination hd

theorem absorb {H K E d : ℝ} (h1 : H ≤ K*(E+d))
    (h2 : K*d ≤ H/2+K*E) : H ≤ 4*K*E := by linarith

theorem local_cost {a b c h : ℝ} (hab : a ≤ b+c) (hc : 2*c ≤ h)
    (hh : h ≤ a) : h ≤ 2*b := by linarith

#print axioms conic
#print axioms local_obstruction
#print axioms complete_square
#print axioms aligned_discriminant
#print axioms path_square
#print axioms absorb
#print axioms local_cost
end DyadicSquare1052
