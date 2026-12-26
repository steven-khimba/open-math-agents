import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LayerForest1052

theorem product_step (s y f : ℝ) (hy : 0 ≤ y)
    (hf : 1+s+s^2/2 ≤ f) : (1-y)*(1+(s+y)+(s+y)^2/2) ≤ f := by
  have h : 0 ≤ y*(s+y)^2 := mul_nonneg hy (sq_nonneg _)
  nlinarith [sq_nonneg y]

theorem undershoot (x s f : ℝ) (hx : 0 < x)
    (hf : 1+s+s^2/2 ≤ f) (ht : f ≤ 1+x+x^2/4) : s < x := by
  by_contra! h
  nlinarith [sq_pos_of_pos hx, mul_nonneg (sub_nonneg.mpr h) hx.le]

theorem unary (v u y : ℝ) (hv : 0 ≤ v) (hy : 0 ≤ y)
    (he : u = v*(1-y)) : u ≤ v ∧ v-u = v*y := by
  constructor
  · nlinarith
  · linarith

theorem gap (T e g : ℕ) (Q W : ℕ) (he : e ≤ T) (hg : g ≤ T)
    (lt : W * 2^g < Q * 2^e) :
    2^g * 2^e ≤ (Q * 2^e - W * 2^g) * 2^T := by
  obtain ⟨i,hi⟩ := Nat.exists_eq_add_of_le he
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le hg
  have aux : W * 2^i < Q * 2^j := by
    apply Nat.lt_of_mul_lt_mul_right (a := 2^e * 2^g)
    calc
      W * 2^i * (2^e * 2^g) = W * 2^g * 2^T := by rw [hi,pow_add]; ring
      _ < Q * 2^e * 2^T := Nat.mul_lt_mul_of_pos_right lt (by positivity)
      _ = Q * 2^j * (2^e * 2^g) := by rw [hj,pow_add]; ring
  rw [Nat.sub_mul, Nat.le_sub_iff_add_le]
  calc
    _ = (1 + W * 2^i) * (2^e * 2^g) := by rw [hi,pow_add]; ring
    _ ≤ Q * 2^j * (2^e * 2^g) := Nat.mul_le_mul_right _ (by omega)
    _ = _ := by rw [hj,pow_add]; ring
  exact Nat.mul_le_mul_right _ lt.le

#print axioms product_step
#print axioms undershoot
#print axioms unary
#print axioms gap
end LayerForest1052
