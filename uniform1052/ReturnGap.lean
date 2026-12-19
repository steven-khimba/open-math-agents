import Mathlib

/-! Arithmetic step for the marked-payment estimate. The series construction
    must separately supply a strict remainder and a common denominator. -/
namespace Uniform1052

theorem marked_gap {b x D N : ℕ} {K : ℝ} (hb : 0 < b) (hD : 0 < D)
    (hpos : 0 < (x : ℝ) - (N : ℝ) / D)
    (htail : (x : ℝ) - (N : ℝ) / D ≤ K / b) :
    (b : ℝ) ≤ K * D := by
  have hd : (0 : ℝ) < D := by exact_mod_cast hD
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  have h : N < x * D := by
    exact_mod_cast (div_lt_iff₀ hd).mp (sub_pos.mp hpos)
  have h1 : (N : ℝ) + 1 ≤ (x : ℝ) * D := by exact_mod_cast h
  have h2 : (1 : ℝ) / D ≤ (x : ℝ) - (N : ℝ) / D := by
    apply (div_le_iff₀ hd).mpr
    rw [sub_mul, div_mul_cancel₀ _ hd.ne']
    linarith
  simpa only [one_mul] using (div_le_div_iff₀ hd hb').mp (h2.trans htail)

theorem marked_output {b x U M d : ℕ} (hU : U ≤ M)
    (h : b ≤ 2 * (U * (U / 2)^d)) :
    b * 2^d * x^(d+1) ≤ 2 * (M*x)^(d+1) := by
  have h1 : b * 2^d ≤ 2 * M^(d+1) := by
    calc
      _ ≤ 2 * (U * (U / 2)^d) * 2^d := Nat.mul_le_mul_right _ h
      _ = 2 * ((U / 2 * 2)^d * U) := by rw [mul_pow]; ring
      _ ≤ 2 * (M^d * M) := by
        exact Nat.mul_le_mul_left _ (Nat.mul_le_mul
          (Nat.pow_le_pow_left ((Nat.div_mul_le_self U 2).trans hU) _) hU)
      _ = _ := by rw [pow_succ]
  rw [mul_pow, ← mul_assoc]
  exact Nat.mul_le_mul_right _ h1

#print axioms marked_gap
#print axioms marked_output
end Uniform1052
