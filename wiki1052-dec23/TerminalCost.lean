import Mathlib.Tactic

namespace TerminalCost1052

theorem path_edge (X Y I : ℝ) (hi : 0 < I) (hy : 3 ≤ Y/I)
    (hx : 2*(Y/I)-1 ≤ X) : 1/X ≤ (2/3)*I/Y := by
  have hp : 0 < X := by linarith
  have h := (le_div_iff₀ hi).mp hy
  have h' := (div_le_iff₀ hi).mp (show Y/I ≤ (X+1)/2 by linarith)
  have hY : 0 < Y := by linarith
  rw [div_le_div_iff₀ hp hY]
  nlinarith

-- At the next unary parent the reciprocal abundance telescopes.
theorem next_parent (X T P : ℝ) (ht : 0 < T) (hx : 0 < X) (hp : 0 < P) :
    X/P * ((T*X-1)/((T*X-1)+1)) = (T*X-1)/(T*P) := by
  rw [sub_add_cancel]
  field_simp

theorem shift_step (X T P u g : ℝ) (ht : 0 < T) (hp : 0 < P)
    (ha : X/P = u-g) : (T*X-1)/(T*P) = u-(g+1/(T*P)) := by
  rw [← sub_sub, ← ha]
  field_simp

theorem two_chains (k u w g h : ℝ) (hu : 0 < u) (hw : 0 < w) :
    k*u*w*(1-g/u)*(1-h/w) = k*(u-g)*(w-h) := by
  field_simp

theorem one_weight :
    let x := (101:ℚ)/200
    4/3*(x/(1-x^2)+(x/(1-x)-x/(1-x^2))/8) < 1 := by
  norm_num

theorem two_weights :
    let x := (18:ℚ)/25
    let a := x/(1-x^4)
    let b := a*x^2
    let f3 := 1/(1-b)
    let f2 := 1+a*f3
    let f1 := (1+b*f2)/(1-a)
    let f4 := 1+a*f2+b*f1
    a < 1 ∧ b < 1 ∧ f1 < 165 ∧ f2 < 165 ∧ f3 < 165 ∧ f4 < 165 ∧
      1+x/(1-x)*165 < 500 ∧ x/(1-x)/3^8*(1+3/7) < 1/500 := by
  norm_num

theorem exponents :
    let d := (1:ℚ)/25
    let e := (1:ℚ)/100000
    1-d+e+99/100*(d+e) < 1 ∧
    4/5+199/100*(d+e) < 1 ∧
    1-d+e+96/100*(d+e)+27*e < 1 := by
  norm_num

#print axioms path_edge
#print axioms next_parent
#print axioms shift_step
#print axioms two_chains
#print axioms one_weight
#print axioms two_weights
#print axioms exponents
end TerminalCost1052
