import Mathlib.Tactic

namespace BranchedReturns1052

theorem single_site (z U Q c D : ℤ)
    (hz : 1 < z) (odd : Odd z) (hu : 0 < U)
    (hc : c < U) (low : (2*z-2)*U+1 ≤ Q)
    (eq : D*Q = z^2-z+1) (hd : 0 < D) :
    D*(U+c)+1 < z := by
  have hq : 0 < Q := by nlinarith
  have hf : Q ≤ z^2-z+1 := by nlinarith
  have huv : 2*U ≤ z := by
    by_contra! h
    nlinarith [mul_pos (sub_pos.mpr hz) (sub_pos.mpr h)]
  have hstrict : 2*U < z := by
    obtain ⟨k, hk⟩ := odd
    omega
  have hgap : (z-1)*Q - (z^2-z+1)*(U+c) > 0 := by
    have hfpos : 0 < z^2-z+1 := by linarith
    calc
      _ ≥ (z-1)*((2*z-2)*U+1) - (z^2-z+1)*(2*U-1) := by
        exact sub_le_sub (mul_le_mul_of_nonneg_left low (by omega))
          (mul_le_mul_of_nonneg_left (by omega) hfpos.le)
      _ = z*(z-2*U) := by ring
      _ > 0 := mul_pos (by omega) (by omega)
  rw [← eq] at hgap
  apply lt_of_mul_lt_mul_right _ hq.le
  linarith

theorem threshold (b p l : ℕ) (hb : 1 ≤ b)
    (bound : 3^l ≤ 2*3^(b+p)+1) : l ≤ b+p := by
  by_contra! h
  have h1 := Nat.pow_le_pow_right (by decide : 0 < 3) h
  have h2 := Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ b+p by omega)
  rw [pow_succ] at h1
  omega

theorem doubling (B : ℕ) (P : ℕ → ℕ) (start : P 0 = 0)
    (step : ∀ i, P (i+1) ≤ B+2*P i) (m : ℕ) :
    B+P m ≤ 2^m * B := by
  induction m with
  | zero => simp [start]
  | succ m ih =>
    rw [pow_succ]
    nlinarith [step m]

#print axioms single_site
#print axioms threshold
#print axioms doubling
end BranchedReturns1052
