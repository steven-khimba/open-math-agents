import Mathlib

namespace UnitaryBalance

private theorem dyadic_order_dvd_pred {p s : ℕ} [Fact p.Prime] (hp : p ≠ 2)
    {x : ZMod p} (h : x ^ (2 ^ s : ℕ) = -1) :
    2 ^ (s + 1) ∣ p - 1 := by
  let : Fact (2 < p) := ⟨lt_of_le_of_ne (Fact.out : p.Prime).two_le hp.symm⟩
  let : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hx : x ≠ 0 := by
    intro hz
    rw [hz, zero_pow (by positivity : (2 ^ s : ℕ) ≠ 0)] at h
    exact neg_ne_zero.mpr one_ne_zero h.symm
  have hnot : ¬ x ^ (2 ^ s : ℕ) = 1 := by
    rw [h]
    exact ZMod.neg_one_ne_one
  have hone : x ^ (2 ^ (s + 1) : ℕ) = 1 := by
    rw [pow_succ 2, pow_mul, h]
    norm_num
  have order := orderOf_eq_prime_pow hnot hone
  rw [← order]
  exact ZMod.orderOf_dvd_card_sub_one hx

/-- A root of the core shift that represents a dyadic power modulo the root
prime must gain the corresponding extra bits in its order congruence. -/
theorem core_seed_root_power_congruence {p q s m r : ℕ} [Fact p.Prime]
    (hp : p ≠ 2) (hroot : p ∣ q ^ (2 ^ s * m) + 1)
    {x : ZMod p} (hpow : (q : ZMod p) = x ^ (2 ^ r : ℕ)) :
    2 ^ (s + r + 1) ∣ p - 1 := by
  have hcast := (ZMod.natCast_eq_zero_iff _ _).mpr hroot
  push_cast at hcast
  have hneg : (q : ZMod p) ^ (2 ^ s * m : ℕ) = -1 :=
    eq_neg_iff_add_eq_zero.mpr hcast
  rw [hpow, ← pow_mul, ← mul_assoc, ← pow_add, add_comm r s, mul_comm _ m, pow_mul] at hneg
  exact dyadic_order_dvd_pred hp hneg

/-- For a repeated prime congruent to 1 modulo 4, every ordinary core seed
root supplying that prime gains an additional dyadic bit. -/
theorem charged_core_seed_root_congruence {p q s m : ℕ} [Fact p.Prime] [Fact q.Prime]
    (hp : p ≠ 2) (hpq : p ≠ q) (hq : q % 4 = 1)
    (hroot : p ∣ q ^ (2 ^ s * m) + 1) (hcharged : q ∣ p + 1) :
    2 ^ (s + 2) ∣ p - 1 := by
  have hcast := (ZMod.natCast_eq_zero_iff _ _).mpr hcharged
  push_cast at hcast
  have hneg : (p : ZMod q) = -1 := eq_neg_iff_add_eq_zero.mpr hcast
  have hs : IsSquare (p : ZMod q) := by
    rw [hneg, ZMod.exists_sq_eq_neg_one_iff, hq]
    decide
  have hleg := (legendreSym.eq_one_iff' q (ZMod.prime_ne_zero q p hpq.symm)).mpr hs
  rw [← legendreSym.quadratic_reciprocity_one_mod_four hq hp] at hleg
  obtain ⟨x, hx⟩ := (legendreSym.eq_one_iff' p (ZMod.prime_ne_zero p q hpq)).mp hleg
  exact core_seed_root_power_congruence (s := s) (r := 1) hp hroot (by simpa [pow_two] using hx)

/-- At a charged root, the charge and ordinary children together have odd
product congruent to one modulo the additional dyadic power. -/
theorem charged_core_seed_shift_congruence {p q s m j D : ℕ} [Fact p.Prime] [Fact q.Prime]
    (hp : p ≠ 2) (hpq : p ≠ q) (hq : q % 4 = 1) (hj : 0 < j)
    (hroot : p ∣ q ^ (2 ^ s * m) + 1) (hshift : p + 1 = 2 * (q ^ j * D)) :
    2 ^ (s + 1) ∣ q ^ j * D - 1 := by
  have hcharged : q ∣ p + 1 := by
    rw [hshift, mul_left_comm]
    exact dvd_mul_of_dvd_left (dvd_pow_self q hj.ne') _
  have hbit := charged_core_seed_root_congruence hp hpq hq hroot hcharged
  have hnum : p - 1 = 2 * (q ^ j * D - 1) := by omega
  rw [hnum, show s + 2 = (s + 1) + 1 by omega, pow_succ',
    mul_dvd_mul_iff_left (by decide : (2 : ℕ) ≠ 0)] at hbit
  exact hbit

/-- Removing a common factor from the core exponent and the charge of a root
gives a signed divisibility involving only its dyadic and ordinary multiplier. -/
theorem core_seed_root_dvd_signed_multiplier {p q d E J C : ℕ} [Fact p.Prime]
    (hroot : p ∣ q ^ (d * E) + 1) (hshift : p + 1 = C * q ^ (d * J))
    (hC : 1 ≤ C) :
    p ∣ C ^ E + 1 ∨ p ∣ C ^ E - 1 := by
  let x : ZMod p := (q : ZMod p) ^ d
  have hc := (ZMod.natCast_eq_zero_iff _ _).mpr hroot
  push_cast at hc
  rw [pow_mul] at hc
  have hx : x ^ E = -1 := eq_neg_iff_add_eq_zero.mpr hc
  have hs := congrArg (fun n : ℕ => (n : ZMod p)) hshift
  push_cast at hs
  rw [ZMod.natCast_self, zero_add, pow_mul] at hs
  change (1 : ZMod p) = (C : ZMod p) * x ^ J at hs
  have h := calc
    (C : ZMod p) ^ E * (-1) ^ J = C ^ E * (x ^ E) ^ J := by rw [hx]
    _ = ((C : ZMod p) * x ^ J) ^ E := by rw [mul_pow, ← pow_mul, mul_comm E J, pow_mul]
    _ = 1 := by rw [← hs, one_pow]
  rcases Nat.even_or_odd J with hJ | hJ
  · rw [hJ.neg_one_pow, mul_one] at h
    right
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    rw [Nat.cast_sub (one_le_pow₀ hC), Nat.cast_pow, Nat.cast_one, h, sub_self]
  · rw [hJ.neg_one_pow, mul_neg_one] at h
    left
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    push_cast
    rw [← h, add_neg_cancel]

theorem core_seed_leaf_dvd_small_signed_power {p q d E J : ℕ} [Fact p.Prime]
    (hroot : p ∣ q ^ (d * E) + 1) (hleaf : p + 1 = 2 * q ^ (d * J)) :
    p ∣ 2 ^ E + 1 ∨ p ∣ 2 ^ E - 1 :=
  core_seed_root_dvd_signed_multiplier hroot hleaf (by decide)

end UnitaryBalance

#print axioms UnitaryBalance.core_seed_root_power_congruence
#print axioms UnitaryBalance.charged_core_seed_root_congruence
#print axioms UnitaryBalance.charged_core_seed_shift_congruence
#print axioms UnitaryBalance.core_seed_leaf_dvd_small_signed_power
#print axioms UnitaryBalance.core_seed_root_dvd_signed_multiplier
