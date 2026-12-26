import Mathlib.Tactic
namespace PowerPath1052

theorem cost (X A B C m z : ℕ) (eq : C*X+B=A*z)
    (hx : m ∣ X-1) (pos : 1 ≤ X) (hz : m ∣ z) (hc : 0 < C) :
    m ≤ B+C := by
  have ha : m ∣ C*X+B := eq.symm ▸ dvd_mul_of_dvd_right hz A
  have hb : m ∣ C*(X-1) := dvd_mul_of_dvd_right hx C
  have hd := Nat.dvd_sub ha hb
  rw [Nat.mul_sub, mul_one, show C*X+B-(C*X-C)=B+C by
    have := Nat.mul_le_mul_left C pos
    simp only [mul_one] at this
    omega] at hd
  exact Nat.le_of_dvd (by omega) hd

theorem scaled (H V N c L : ℝ) (hc : 1 ≤ c) (hv : 1 ≤ V)
    (hl : L ≤ V + (c-1)) (h : c*H^2 ≤ 14*N*V)
     : L*H^2 ≤ 14*N*V^2 := by
  have h1 : L ≤ c*V := by nlinarith
  calc
    _ ≤ c*V*H^2 := mul_le_mul_of_nonneg_right h1 (sq_nonneg _)
    _ = c*H^2*V := by ring
    _ ≤ 14*N*V*V := mul_le_mul_of_nonneg_right h (by linarith)
    _ = _ := by ring

#print axioms cost
#print axioms scaled
end PowerPath1052
