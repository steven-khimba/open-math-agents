import Mathlib

open Filter Polynomial

namespace Erdos1052

/-- A lower-degree integer remainder cannot be divisible by the evaluation of
the divisor at arbitrarily large integer arguments unless it is zero. -/
theorem integer_remainder_eq_zero (P R : ℤ[X]) (hdegree : R.degree < P.degree)
    (hdiv : ∀ M : ℤ, ∃ n ≥ M, P.eval n ∣ R.eval n) : R = 0 := by
  by_contra hR
  let f : ℤ →+* ℝ := Int.castRingHom ℝ
  let p : ℝ[X] := P.map f
  let r : ℝ[X] := R.map f
  have hf : Function.Injective f := Int.cast_injective
  have hdegree' : r.degree < p.degree := by
    change (R.map f).degree < (P.map f).degree
    simpa only [degree_map_eq_of_injective hf] using hdegree
  have hr : r ≠ 0 := by
    exact fun h => hR ((Polynomial.map_eq_zero_iff hf).mp h)
  have hsmall : ∀ᶠ n : ℝ in atTop, ‖r.eval n‖ ≤ (1 / 2 : ℝ) * ‖p.eval n‖ :=
    (r.isLittleO_atTop_of_degree_lt p hdegree').def (by norm_num)
  have hnonzero := r.eventually_atTop_not_isRoot hr
  have hinteger : ∀ᶠ n : ℤ in atTop,
      (‖r.eval (n : ℝ)‖ ≤ (1 / 2 : ℝ) * ‖p.eval (n : ℝ)‖) ∧
      ¬r.IsRoot (n : ℝ) :=
    (tendsto_intCast_atTop_atTop : Tendsto (fun n : ℤ => (n : ℝ)) atTop atTop).eventually
      (hsmall.and hnonzero)
  obtain ⟨M, hM⟩ := eventually_atTop.1 hinteger
  obtain ⟨n, hn, k, hk⟩ := hdiv M
  rcases hM n hn with ⟨hs, hz⟩
  change r.eval (n : ℝ) ≠ 0 at hz
  have hpr : p.eval (n : ℝ) = ((P.eval n : ℤ) : ℝ) := Polynomial.eval_map_apply f n
  have hrr : r.eval (n : ℝ) = ((R.eval n : ℤ) : ℝ) := Polynomial.eval_map_apply f n
  rw [hrr, hpr, hk, Int.cast_mul, norm_mul] at hs
  rw [hrr, hk, Int.cast_mul] at hz
  have hp0 : ‖((P.eval n : ℤ) : ℝ)‖ ≠ 0 :=
    fun h => hz (by rw [norm_eq_zero.mp h, zero_mul])
  have hk0 : k ≠ 0 := fun h => hz (by simp [h])
  have hk1 : 1 ≤ ‖(k : ℝ)‖ := by
    rw [Real.norm_eq_abs, ← Int.cast_abs]
    exact_mod_cast Int.one_le_abs hk0
  have hp1 : 0 < ‖((P.eval n : ℤ) : ℝ)‖ := lt_of_le_of_ne (norm_nonneg _) hp0.symm
  have hcontr := mul_le_mul_of_nonneg_left hk1 hp1.le
  linarith

/-- Clearing a fixed division denominator lets unbounded evaluation
divisibility imply polynomial divisibility by the same divisor. -/
theorem dvd_cleared_polynomial (P H Q R : ℤ[X]) (d : ℤ)
    (hdivmod : C d * H = P * Q + R) (hdegree : R.degree < P.degree)
    (hdiv : ∀ M : ℤ, ∃ n ≥ M, P.eval n ∣ H.eval n) :
    P ∣ C d * H := by
  have hr : R = 0 := by
    apply integer_remainder_eq_zero P R hdegree
    intro M
    obtain ⟨n, hn, k, hk⟩ := hdiv M
    refine ⟨n, hn, d * k - Q.eval n, ?_⟩
    have heval : d * H.eval n = P.eval n * Q.eval n + R.eval n := by
      simpa using congrArg (Polynomial.eval n) hdivmod
    rw [hk] at heval
    linear_combination -heval
  exact ⟨Q, by simpa [hr] using hdivmod⟩

end Erdos1052

#print axioms Erdos1052.integer_remainder_eq_zero
#print axioms Erdos1052.dvd_cleared_polynomial
