import Mathlib

open scoped BigOperators

namespace Erdos1052

private theorem oddDivisors_image_two {m : ℕ} (hm : Odd m) :
    (2 * m).divisors \ m.divisors = m.divisors.image (2 * ·) := by
  have hm0 : m ≠ 0 := by
    rintro rfl
    norm_num at hm
  have h2m0 : 2 * m ≠ 0 := Nat.mul_ne_zero (by decide) hm0
  ext k
  simp only [Finset.mem_sdiff, Finset.mem_image, Nat.mem_divisors]
  constructor
  · intro ⟨hk, hkm⟩
    have he : Even k := by
      by_contra hn
      exact hkm ⟨(Nat.coprime_two_right.mpr (Nat.not_even_iff_odd.mp hn)).dvd_of_dvd_mul_left hk.1, hm0⟩
    obtain ⟨d, rfl⟩ := he.two_dvd
    exact ⟨d, ⟨(Nat.mul_dvd_mul_iff_left (by decide : 0 < 2)).mp hk.1, hm0⟩, rfl⟩
  · rintro ⟨d, hd, rfl⟩
    exact ⟨⟨(Nat.mul_dvd_mul_iff_left (by decide : 0 < 2)).mpr hd.1, h2m0⟩,
      fun h => hm.not_two_dvd_nat ((dvd_mul_right 2 d).trans h.1)⟩

/-- Cyclotomic factorization of the binary seed after removing the 2-part of the exponent. -/
theorem cyclotomicSeedFactorization {m : ℕ} (hm : Odd m) {x : ℤ} (hx : 1 < x) :
    (∏ d ∈ m.divisors, (Polynomial.cyclotomic (2 * d) ℤ).eval x) = x ^ m + 1 := by
  have hmpos : 0 < m := by
    rcases hm with ⟨k, rfl⟩
    omega
  have hdvd : m ∣ 2 * m := dvd_mul_left m 2
  have hn : 2 * m ≠ 0 := by positivity
  have h :=
    congrArg (Polynomial.evalRingHom x)
      (Polynomial.X_pow_sub_one_mul_prod_cyclotomic_eq_X_pow_sub_one_of_dvd ℤ hdvd hn)
  rw [oddDivisors_image_two hm, Finset.prod_image (fun a _ b _ hab => by omega)] at h
  simp only [map_mul, map_sub, map_pow, map_one, map_prod] at h
  change (Polynomial.eval x Polynomial.X ^ m - 1) *
    (∏ d ∈ m.divisors, (Polynomial.cyclotomic (2 * d) ℤ).eval x) =
      Polynomial.eval x Polynomial.X ^ (2 * m) - 1 at h
  rw [Polynomial.eval_X] at h
  have hnz : x ^ m - 1 ≠ 0 := sub_ne_zero.mpr (one_lt_pow₀ hx hmpos.ne').ne'
  apply mul_left_cancel₀ hnz
  calc
    (x ^ m - 1) * (∏ d ∈ m.divisors, (Polynomial.cyclotomic (2 * d) ℤ).eval x) =
        x ^ (2 * m) - 1 := h
    _ = (x ^ m - 1) * (x ^ m + 1) := by
      rw [mul_comm 2 m, pow_mul]
      ring

#print axioms cyclotomicSeedFactorization

end Erdos1052
