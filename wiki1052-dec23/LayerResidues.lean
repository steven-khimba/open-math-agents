import Mathlib.Tactic

namespace LayerResidues1052

theorem gap {D : ℤ} (hne : D ≠ 0) (h : -1 < (D : ℝ)) :
    1 ≤ D := by
  have : -1 < D := by exact_mod_cast h
  omega

theorem remove (I L a X Y L' : ℤ)
    (hX : X+1 = a*Y) (hL : a*L' = L*X) :
    a*(L' - I*Y) = (L-I)*X-I := by
  linear_combination hL + I*hX

theorem cost (v c : ℝ) (hv : 0 ≤ v) (hc : c ≤ 2+v) :
    2*(2*(3*v+6+2*(3*v+8)))+c+4 ≤ 128*(1+v) := by
  linarith

theorem recurrence (P : ℕ → ℝ) (rate E : ℝ) (he : 0 ≤ E)
    (hl : 3/2 ≤ rate) (bound : ∀ i, P (i+1) ≤ rate*P i+E)
    (n : ℕ) : P n + 2*E ≤ rate^n * (P 0 + 2*E) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, mul_comm (rate^n) rate, mul_assoc]
    nlinarith [bound n, mul_le_mul_of_nonneg_left ih (by linarith : 0 ≤ rate),
      mul_nonneg (show 0 ≤ rate - 3/2 by linarith) he]

#print axioms gap
#print axioms remove
#print axioms cost
#print axioms recurrence
end LayerResidues1052
