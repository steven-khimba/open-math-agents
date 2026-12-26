import Mathlib.Tactic
namespace PathSpacing1052

theorem prepend (A B C I O X Y Z : ℤ)
    (tail : C*Y=A*Z-B) (edge : I*(X+1)=O*Y) :
    (I*C)*X=(O*A)*Z-(O*B+I*C) := by
  linear_combination O*tail + C*edge

theorem cross (X Y A B C D E F Z W : ℤ)
    (left : C*X=A*Z-B) (right : F*Y=D*W-E) :
    A*Z*(E+F)-D*W*(B+C) =
      C*(X-1)*(E+F)-F*(Y-1)*(B+C) := by
  linear_combination -(E+F)*left+(B+C)*right

theorem square_bound (H V D : ℝ) (hh : 0 < H) (hv : 0 ≤ V)
    (hd : H ≤ 2*D) (hc : H ≤ H/2+(D/H+3)*V) :
    H^2 ≤ 14*D*V := by
  have a := mul_le_mul_of_nonneg_left hc hh.le
  rw [mul_add H, ← mul_assoc H (D/H+3), mul_add H, mul_div_cancel₀ _ hh.ne'] at a
  nlinarith [mul_le_mul_of_nonneg_right hd hv]

#print axioms prepend
#print axioms cross
#print axioms square_bound
end PathSpacing1052
