import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LayerDensity1052

theorem truncation (u w f f₀ δ : ℝ) (hw : 0 < w) (hu : w ≤ 4*u)
    (hd : 0 < δ) (loss : 8*δ ≤ f-f₀) (over : u*f-w ≤ w*δ) :
    u*f₀ < w := by
  have hp : 0 < u := by linarith
  nlinarith [mul_le_mul_of_nonneg_left loss hp.le,
    mul_le_mul_of_nonneg_right hu hd.le]

theorem small_lift (x y m : ℤ) (h : m ∣ x-y) (lo : -m < x-y)
    (hi : x-y < m) : x = y := by
  obtain ⟨k,hk⟩ := h
  have hm : 0 < m := by linarith
  rcases lt_trichotomy k 0 with neg|zero|pos
  · have h1 : k ≤ -1 := by omega
    nlinarith
  · rw [zero,mul_zero] at hk
    linarith
  · have h1 : 1 ≤ k := by omega
    nlinarith

theorem endpoint (F M k : ℤ) (hm : 0 < M) (h : F = 1+M+2*M*k)
    (h' : 2*M ∣ F-1) : False := by
  obtain ⟨j,hj⟩ := h'
  have hz : M * (1+2*k-2*j) = 0 := by linarith
  have := (mul_eq_zero.mp hz).resolve_left hm.ne'
  omega

#print axioms truncation
#print axioms small_lift
#print axioms endpoint
end LayerDensity1052
