import Mathlib.Tactic
namespace DivisorBudget1052

-- A normalised layer near one cannot hide a separated non-unit.
theorem separation (a r e : ℝ) (ha : 1 ≤ a) (he : 0 < e)
    (close : |a-r| ≤ e) (far : 3*e ≤ |r-1|) : 1+2*e ≤ a := by
  rw [abs_le] at close
  rcases le_abs.mp far with h|h <;> linarith

-- If even support is sparse, its deficit supplies a factor from each prime.
theorem parity (t b p : ℕ) (h : t = b+2*p)
    (d : ℕ) (h1 : b*d ≤ t*(d-2)) (h2 : 2 ≤ d) :
    t ≤ p*d := by
  have ht : t*(d-2)+2*t = t*d := by
    rw [mul_comm 2, ← Nat.mul_add, Nat.sub_add_cancel h2]
  nlinarith

theorem cube (t p d : ℕ) (ht : t ≤ p*d) (hd : d^3 ≤ t) :
    t^2 ≤ p^3 := by
  by_cases h : t = 0
  · simp [h]
  have h1 : t^3 ≤ (p*d)^3 := Nat.pow_le_pow_left ht _
  rw [mul_pow] at h1
  have h2 := h1.trans (Nat.mul_le_mul_left (p^3) hd)
  exact Nat.le_of_mul_le_mul_right (by simpa [pow_succ] using h2) (by omega : 0<t)

theorem odd_tail (x : ℝ) (hx : 8 ≤ x) :
    2/(3*x*(1-1/(2*x))) < 9/(10*x) := by
  have pos : 0 < x := by linarith
  have h : 0 < 1-1/(2*x) := by
    rw [sub_pos,div_lt_iff₀ (by positivity)]
    linarith
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  field_simp
  linarith

#print axioms separation
#print axioms parity
#print axioms cube
#print axioms odd_tail
end DivisorBudget1052
