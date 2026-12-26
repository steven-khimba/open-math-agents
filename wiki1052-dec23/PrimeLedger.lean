import Mathlib.Tactic
namespace PrimeLedger1052

theorem eliminate {I I' D D' D'' K K' X X' : ℤ}
    (h : D*X=I+K*D') (u : K*I'=I*(X+1)) (v : D'*X'=I'+K'*D'')
    (s : ℤ) :
    K*D'*(X'+s)=D*X^2+(D-K*D')*X+K*(K'*D''-(1-s)*D') := by
  linear_combination K*v + u - (X+1)*h

theorem cost_F {g b f g' b' : ℝ} (hb : 0 < b) (hb' : 0 < b')
    (he : b'=2*b-f) (hu : g+b-f ≤ g') :
    (g/b+1-f/b)/(2-f/b) ≤ g'/b' := by
  have hp : 0 < 2-f/b := by
    rw [sub_div' hb.ne']
    rw [← he]
    positivity
  apply (div_le_div_iff₀ hp hb').2
  field_simp
  nlinarith [mul_le_mul_of_nonneg_right hu hb'.le, congrArg (fun x : ℝ => g'*x) he]

theorem priced_interval {x y m h k w d : ℝ} (hg : y-x=m-d)
    (ht : w ≤ k-h) (hc : -1 ≤ d+0.16*w-0.08*m) :
    y-x ≤ 0.92*m+0.16*(k-h)+1 := by linarith

theorem end_bound {x m i h j : ℝ} (hi : j ≤ m-i+1)
    (hx : x ≤ 0.92*(i-1)+0.16*(j-h)+2) :
    x ≤ 0.92*m-0.16*h-0.76*(m-i)+2 := by linarith

theorem AA {b H k f v w z : ℝ} (hl : b-f+k-1 ≤ H)
    (hk : 0 ≤ k) (hh : 2*H ≤ k+f+2*v+max H w+z) :
    b ≤ 2*f+2*v+z+1 ∨ 2*b ≤ 3*f+2*v+w+z+2 := by
  rcases le_total H w with h|h
  · rw [max_eq_right h] at hh
    right; linarith
  · rw [max_eq_left h] at hh
    left; linarith

#print axioms eliminate
#print axioms cost_F
#print axioms priced_interval
#print axioms end_bound
#print axioms AA
end PrimeLedger1052
