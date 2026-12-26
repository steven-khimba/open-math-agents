import Mathlib.Tactic
namespace DoubleLabels1052

theorem reduced_factor {a b R T : ℕ} (hb : b ≠ 0) (co : Nat.Coprime b a)
    (eq : a * R = b * T) : ∃ w, R = b*w ∧ T = a*w := by
  obtain ⟨w, hw⟩ := co.dvd_of_dvd_mul_left (show b ∣ a*R from ⟨T,eq⟩)
  refine ⟨w,hw,?_⟩
  apply mul_left_cancel₀ hb
  rw [← eq,hw]
  ring

theorem two_roundings (H r A E err : ℝ)
    (ha : A + err < H) (he : E + err < H)
    (lo : H ≤ max (r+E) A + err)
    (hi : H ≤ max E (H-r+A) + err) :
    H ≤ A+E+2*err := by
  rcases le_total (r+E) A with h|h
  · rw [max_eq_right h] at lo
    linarith
  rw [max_eq_left h] at lo
  rcases le_total E (H-r+A) with g|g
  · rw [max_eq_right g] at hi
    linarith
  rw [max_eq_left g] at hi
  linarith

theorem cost (D m : ℝ) (hm : 0 ≤ m) (hd : 2*m ≤ D) :
    4*m*(2*D-m) ≤ 3*D^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (show 0 ≤ 3*D-2*m by linarith)]

end DoubleLabels1052
#print axioms DoubleLabels1052.reduced_factor
#print axioms DoubleLabels1052.two_roundings
#print axioms DoubleLabels1052.cost
