import Mathlib.Tactic
namespace PathPeriod1052

theorem residual (C X A y I O P z t D : ℚ)
    (ht : t ≠ 0) (hD : D = C * X - A * y)
    (hx : X+1 = t*O*P) (hy : y = t*z) :
    (C*O)*(I*P) - (A*I)*z = I*(D+C)/t := by
  apply (eq_div_iff ht).mpr
  rw [hD, hy, show X = t*O*P-1 by linarith]
  ring

theorem contract (C D E t : ℚ) (hc : 0 < C) (hd : 0 < D)
    (ht : 2 ≤ t) (he : E*t = D+C) : 2*(E-C) ≤ D-C := by
  have hp : 0 < E := by
    by_contra! h
    have := mul_nonpos_of_nonpos_of_nonneg h (by linarith : 0 ≤ t)
    linarith
  nlinarith

theorem rounding (C X Y D : ℕ) (hD : 0 < D) (hc : D ≤ C)
    (h : C*X = Y+D) : Y/C+1 = X := by
  have hp : C > 0 := by omega
  have lt : Y/C < X := (Nat.div_lt_iff_lt_mul hp).2 (by rw [mul_comm]; omega)
  have lo : X ≤ Y/C+1 := by
    by_contra! hx
    have hlt : Y < (Y/C+1)*C := (Nat.div_lt_iff_lt_mul hp).1 (by omega)
    have hle := Nat.mul_le_mul_right C (show Y/C+1+1 ≤ X by omega)
    rw [Nat.add_mul, one_mul, mul_comm X C] at hle
    omega
  omega

theorem periodic (Y C r k : ℕ) (hc : 0 < C) :
    (Y+C*(2*r*k))/C+1 = Y/C+1+2*r*k := by
  rw [Nat.add_mul_div_left _ _ hc]
  omega

theorem forbidden_average (avg err : ℝ) (low : 32-32*31*err ≤ avg)
    (high : avg ≤ 16) (herr : err ≤ Real.sqrt 31 / 512) : False := by
  have h : Real.sqrt 31 ≤ 6 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 31)]
  linarith

#print axioms residual
#print axioms contract
#print axioms rounding
#print axioms periodic
#print axioms forbidden_average
end PathPeriod1052
