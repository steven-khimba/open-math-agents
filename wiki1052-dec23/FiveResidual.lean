import Mathlib.Tactic
namespace FiveResidual1052

-- Removing a row with y+1 = U*K, where K is its payment to 5.
theorem cancel (M B U K : ℝ) (hu : 0 < U) (hk : 0 < K) (hb : 0 < B) :
    (M*U/B)*((U*K-1)/(U*K)) = (M*(U*K-1))/(B*K) := by
  field_simp

theorem next_deficit (M B U K : ℤ) :
    M*(U*K-1)-B*K = K*(M*U-B)-M := by ring

-- The remaining reciprocal deficit costs at most one reciprocal per factor.
theorem tail_step (p a w : ℝ) (hp : p ≤ 1) (ha : 0 ≤ a)
    (hw : 1-p ≤ w) : 1-p*(1-a) ≤ w+a := by
  nlinarith

theorem window (N B z h : ℝ) (hN : 0 < N) (hz : 0 < z)
    (hB : B < N) (one : 1/z < 1-B/N) (tail : 1-B/N ≤ h/z) :
    N/(N-B) < z ∧ z ≤ h*N/(N-B) := by
  have hp := sub_pos.mpr hB
  all_goals
    field_simp at one tail ⊢
    constructor <;> nlinarith

-- Bound on exponent growth after taking an ordinary row.
theorem exponent_step (b k l W : ℕ) (hk : k ≤ b+l) :
    (b+k+l)*W ≤ (b+l)*(2*W) := by
  rw [← mul_assoc]
  exact Nat.mul_le_mul_right _ (by omega)

theorem final_row (b N : ℕ) (hb : 0 < b) (h : N * b = (b+1)*b) :
    N = b+1 := Nat.eq_of_mul_eq_mul_right hb h

#print axioms cancel
#print axioms next_deficit
#print axioms tail_step
#print axioms window
#print axioms exponent_step
#print axioms final_row
end FiveResidual1052
