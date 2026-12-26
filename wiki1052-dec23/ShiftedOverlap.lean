import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ShiftedOverlap1052

theorem separate (d L Y Z t x : ℝ) (hd : 0 < d) (hy : 0 < Y)
    (sq : L^2 ≤ d) (lower : d*Y ≤ L*Z)
    (hz : 0 ≤ Z) (upper : Z < 2*t*x*Y) : d < 4*t^2*x^2 := by
  have hh := pow_le_pow_left₀ (mul_nonneg hd.le hy.le) lower 2
  have h2 := mul_le_mul_of_nonneg_right sq (sq_nonneg Z)
  have h3 : Z^2 < (2*t*x*Y)^2 := by nlinarith
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ d*Y^2 from
    mul_nonneg hd.le (sq_nonneg Y))
  nlinarith [mul_lt_mul_of_pos_left h3 hd]

theorem path_step (P B A X X' b : ℚ)
    (old : P = B*(X+1)-A) (step : X+1 = b*X') :
    P = (B*b)*(X'+1)-(A+B*b) := by
  rw [old,step]
  ring

theorem residue (P A B y q u : ℤ)
    (h : P = B*(y+1)-A) (pay : y+1 = q*u) :
    q ∣ P+A := by
  refine ⟨B*u, ?_⟩
  rw [h,pay]
  ring

theorem tail (j : ℕ) :
    ((j:ℝ)+2)/2^j =
      (2*(j:ℝ)+6)/2^j - (2*((j:ℝ)+1)+6)/2^(j+1) := by
  rw [pow_succ]
  field_simp
  ring

#print axioms separate
#print axioms path_step
#print axioms residue
#print axioms tail
end ShiftedOverlap1052
