import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
namespace ReturnDensity1052

theorem affine_compress (x y a A c Z : ℕ)
    (hy : y + 1 = a * x) (hx : x + c = A * Z)
    (ha : 2 ≤ a) (hc : c < A) :
    y + (a*c + 1) = a*A*Z ∧ a*c + 1 < a*A := by
  constructor
  · calc
      _ = y+1 + a*c := by omega
      _ = a*x + a*c := by rw [hy]
      _ = _ := by rw [← Nat.mul_add, hx, Nat.mul_assoc]
  · have h := Nat.mul_le_mul_left a (show c+1 ≤ A by omega)
    rw [Nat.mul_add,Nat.mul_one] at h
    omega

theorem exact_reciprocal (x c : ℝ) (hx : 0 < x) (hc : 0 < c) :
    (c/(x+c)) / (c*(1-c/(x+c))) = 1/x := by
  have hp : x+c ≠ 0 := by linarith
  have h : 1-c/(x+c) = x/(x+c) := by field_simp; ring
  rw [h]
  field_simp

theorem offset_size (A c Z : ℕ) (hc : c < A) (hz : 3 ≤ Z) :
    3*c < A*Z := by
  nlinarith
#print axioms affine_compress
#print axioms exact_reciprocal
#print axioms offset_size
end ReturnDensity1052
