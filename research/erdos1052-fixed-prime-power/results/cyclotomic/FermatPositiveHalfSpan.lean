import Mathlib

namespace UnitaryBalance

/-- A positive, nontrivial affine proxy for a Fermat seed forces a
strict half-span bound for its dyadic congruence. -/
theorem fermat_positive_proxy_lt_half {E k : ℕ} {A T : ℤ}
    (hT : 1 < T) (hle : T ≤ A)
    (hseed : A * 2 ^ k + T = (2 : ℤ) ^ E + 1) :
    2 * k < E := by
  have hA : 1 ≤ A := by omega
  have hscale := mul_le_mul_of_nonneg_right hA
    (by positivity : 0 ≤ (2 : ℤ)^k)
  simp only [one_mul] at hscale
  have hk : k ≤ E := by
    by_contra! h
    have hg : (2 : ℤ)^E ≤ 2 ^ k :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    linarith
  let m := (2 : ℤ)^(E-k) - A
  have hmEq : m * 2 ^ k = T - 1 := by
    dsimp [m]
    rw [sub_mul, ← pow_add, Nat.sub_add_cancel hk]
    linarith
  have hm : 1 ≤ m := by
    by_contra! hn
    have hnon := mul_nonpos_of_nonpos_of_nonneg (show m ≤ 0 by omega)
      (by positivity : 0 ≤ (2 : ℤ)^k)
    linarith
  have hTlarge : (2 : ℤ)^k + 1 ≤ T := by
    have hmul := mul_le_mul_of_nonneg_right hm
      (by positivity : 0 ≤ (2 : ℤ)^k)
    rw [one_mul, hmEq] at hmul
    linarith
  have hlarge := mul_le_mul_of_nonneg_right (hTlarge.trans hle)
    (by positivity : 0 ≤ (2 : ℤ)^k)
  by_contra! h
  have hp := pow_le_pow_right₀ (by norm_num : (1 : ℤ) ≤ 2) h
  rw [two_mul, pow_add] at hp
  have hpos : 0 < (2 : ℤ)^k := by positivity
  nlinarith

private theorem two_pow_four_mul_add_three_mod {n p : ℕ}
    (h : 2 ^ 4 ≡ 1 [MOD p]) : 2 ^ (4*n+3) ≡ 8 [MOD p] := by
  have heq : (2 : ℕ) ^ (4*n+3) = (2^4)^n * 8 := by
    rw [pow_add, pow_mul, show 2 ^ 3 = (8 : ℕ) by decide]
  rw [heq]
  simpa only [one_pow, one_mul] using (h.pow n).mul_right 8

/-- The two remaining odd parts one bit below half produce a composite
label whenever its dyadic valuation is three modulo four. -/
theorem positive_boundary_label_not_prime {n K : ℕ} (hK : K = 1 ∨ K = 3) :
    ¬ (K * 2 ^ (4*n+3) + 1).Prime := by
  intro hp
  have hpow : 8 ≤ (2 : ℕ) ^ (4*n+3) :=
    Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) (show 3 ≤ 4*n+3 by omega)
  rcases hK with rfl | rfl
  · have hm : 2 ^ (4*n+3) ≡ 8 [MOD 3] :=
      two_pow_four_mul_add_three_mod (by decide)
    have hdiv : 3 ∣ 1 * 2 ^ (4*n+3) + 1 := by
      apply Nat.modEq_zero_iff_dvd.mp
      exact ((hm.mul_left 1).add_right 1).trans (by decide)
    rcases hp.eq_one_or_self_of_dvd _ hdiv with hbad | hbad <;> omega
  · have hm : 2 ^ (4*n+3) ≡ 8 [MOD 5] :=
      two_pow_four_mul_add_three_mod (by decide)
    have hdiv : 5 ∣ 3 * 2 ^ (4*n+3) + 1 := by
      apply Nat.modEq_zero_iff_dvd.mp
      exact ((hm.mul_left 3).add_right 1).trans (by decide)
    rcases hp.eq_one_or_self_of_dvd _ hdiv with hbad | hbad <;> omega

end UnitaryBalance

#print axioms UnitaryBalance.fermat_positive_proxy_lt_half

#print axioms UnitaryBalance.positive_boundary_label_not_prime
