import Mathlib

namespace UnitaryBalance

/-- An affine supplier path has smaller negative intercept than slope.
This inequality bounds any one dyadic shift by half the Fermat exponent. -/
theorem fermat_affine_transport_half_bound {h b : ℕ} {A T : ℤ}
    (hh : 4 ≤ h) (hA : 0 < A) (hT : 0 < T) (hsmall : T < 2 * A)
    (hseed : A * 2 ^ b = (2 : ℤ) ^ (2 * h) + 1 + T) :
    b ≤ h := by
  have hA1 : 1 ≤ A := by omega
  have hE4 : (4 : ℤ) ≤ 2 ^ (2 * h) := by
    exact le_trans (by norm_num : (4 : ℤ) ≤ 2 ^ (2 : ℕ))
      (pow_le_pow_right₀ (by norm_num) (by omega))
  have hbE : b ≤ 2 * h := by
    by_contra! hb
    have hgrow : (2 : ℤ) ^ (2 * h + 1) ≤ 2 ^ b :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    rw [pow_succ] at hgrow
    have hpos : 0 ≤ (2 : ℤ)^b - 2 := by linarith
    have hcross := mul_le_mul_of_nonneg_right hA1 hpos
    simp only [one_mul, mul_sub] at hcross
    linarith
  let m := A - (2 : ℤ) ^ (2 * h - b)
  have heq : m * 2 ^ b = T + 1 := by
    dsimp [m]
    rw [sub_mul, ← pow_add, Nat.sub_add_cancel hbE, hseed]
    ring
  have hm : 1 ≤ m := by
    by_contra! hm
    have hnon := mul_nonpos_of_nonpos_of_nonneg (show m ≤ 0 by omega)
      (by positivity : 0 ≤ (2 : ℤ)^b)
    linarith
  have hc : (2 ^ b - 2 : ℤ) * m ≤ 2 ^ (2 * h - b) * 2 := by
    have hAt : A = m + (2 : ℤ) ^ (2 * h - b) := by dsimp [m]; ring
    rw [sub_mul, mul_comm ((2 : ℤ)^b) m, heq]
    omega
  by_contra! hb
  have hpow : (2 : ℤ) ^ (h + 1) ≤ 2 ^ b :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  rw [pow_succ] at hpow
  have h4 : (4 : ℤ) ≤ 2 ^ h := by
    exact le_trans (by norm_num : (4 : ℤ) ≤ 2 ^ (2 : ℕ))
      (pow_le_pow_right₀ (by norm_num) (by omega))
  have hpos : 0 ≤ (2 : ℤ)^b - 2 := by linarith
  have hcross := mul_le_mul_of_nonneg_left hm hpos
  simp only [mul_one] at hcross
  have hsmallpow : (2 : ℤ) ^ (2 * h - b + 1) ≤ 2 ^ h :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  rw [pow_succ] at hsmallpow
  linarith

/-- At equality in the half bound the marked vertex has odd shift part one. -/
theorem fermat_affine_boundary_odd_part_one {h : ℕ} {A T K : ℤ}
    (hh : 4 ≤ h) (hT : 0 < T) (hsmall : T < 2 * A)
    (hK : 0 < K) (hodd : Odd K) (hprod : K * T < 2 * A)
    (hseed : A * 2 ^ h = (2 : ℤ) ^ (2 * h) + 1 + T) :
    K = 1 := by
  let X := (2 : ℤ)^h
  have hX : 16 ≤ X := by
    exact le_trans (by norm_num : (16 : ℤ) ≤ 2 ^ (4 : ℕ))
      (pow_le_pow_right₀ (by norm_num) hh)
  have heq : A * X = X * X + 1 + T := by
    rw [show 2 * h = h + h by omega, pow_add] at hseed
    exact hseed
  let m := A - X
  have hmEq : m * X = T + 1 := by
    dsimp [m]
    rw [sub_mul, heq]
    ring
  have hm : 1 ≤ m := by
    by_contra! h
    have := mul_nonpos_of_nonpos_of_nonneg (show m ≤ 0 by omega) (show 0 ≤ X by omega)
    linarith
  have hAt : A = X + m := by dsimp [m]; ring
  have hmTwo : m ≤ 2 := by
    by_contra! h
    have hmul := mul_le_mul_of_nonneg_right (show (3 : ℤ) ≤ m by omega)
      (show 0 ≤ X - 2 by omega)
    rw [mul_sub, mul_sub, hmEq] at hmul
    linarith
  have hTmin : X - 1 ≤ T := by
    have hmul := mul_le_mul_of_nonneg_right hm (show 0 ≤ X by omega)
    rw [one_mul, hmEq] at hmul
    linarith
  have hKTwo : K ≤ 2 := by
    by_contra! h
    have hmul := mul_le_mul_of_nonneg_right (show (3 : ℤ) ≤ K by omega) hT.le
    linarith
  obtain ⟨j, hj⟩ := hodd
  omega

/-- The complementary factor divides a much shorter sum once a large
transported shift has been extracted. -/
theorem fermat_affine_complement_dvd {P m : ℤ} {b d : ℕ}
    (hA : P ∣ (2 : ℤ) ^ (b + d) + m)
    (hT : P ∣ (2 : ℤ)^b * m - 1) : P ∣ m^2 + 2^d := by
  have ha := dvd_mul_of_dvd_left hA m
  have ht := dvd_mul_of_dvd_left hT ((2 : ℤ)^d)
  have heq : m^2 + (2 : ℤ)^d =
      ((2 : ℤ)^(b+d) + m) * m - (2^b*m-1) * 2^d := by
    rw [pow_add]
    ring
  rw [heq]
  exact dvd_sub ha ht

end UnitaryBalance

#print axioms UnitaryBalance.fermat_affine_transport_half_bound
#print axioms UnitaryBalance.fermat_affine_boundary_odd_part_one
#print axioms UnitaryBalance.fermat_affine_complement_dvd
