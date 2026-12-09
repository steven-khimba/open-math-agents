import Mathlib

/-!
Erdős 1052, strategy A (two or more repeated odd primes): the emission lemma.

If a component `p^a` has `a` even, then `p^a + 1 = (p^(a/2))^2 + 1`, so
every odd prime factor `q` of `p^a + 1` satisfies `q = 1 mod 4`, and such a
prime has dyadic cost exactly one at every exponent.  Hence an even-exponent
component emits only to components of dyadic cost one, and a prime `3 mod 4`
can only be supplied by components of odd exponent.

The `mod 4` step follows the technique of
`OMA.R_oeis_a376337_R1_H2_R1_H2_R1_H1_R1.prime_factor_mod_four` (via LTS
Wiki), which uses `ZMod.mod_four_ne_three_of_sq_eq_neg_sq'`.
-/

namespace OMA

/-- Every odd prime factor of `p^a + 1` with `a` even is `1 mod 4`. -/
theorem odd_prime_factor_of_even_pow_add_one {p a q : ℕ} (hqP : q.Prime) (hq2 : 2 < q)
    (ha : Even a) (hdvd : q ∣ p ^ a + 1) : q % 4 = 1 := by
  obtain ⟨j, hj⟩ := ha
  have : Fact q.Prime := ⟨hqP⟩
  have hCast : ((p ^ a + 1 : ℕ) : ZMod q) = 0 := by
    rw [ZMod.natCast_eq_zero_iff]
    exact hdvd
  push_cast at hCast
  rw [show a = j * 2 by omega, pow_mul] at hCast
  have hSquare : ((p : ZMod q) ^ j) ^ 2 = -(1 : ZMod q) ^ 2 := by
    rw [one_pow]
    exact eq_neg_of_add_eq_zero_left hCast
  have hNotThree :=
    ZMod.mod_four_ne_three_of_sq_eq_neg_sq' (one_ne_zero : (1 : ZMod q) ≠ 0) hSquare
  have hOddQ : Odd q := hqP.odd_of_ne_two (by omega)
  have hOddQ' := Nat.odd_iff.mp hOddQ
  omega

/-- A prime `1 mod 4` has dyadic cost exactly one at every exponent. -/
theorem padicValNat_two_eq_one_of_mod_four_eq_one {r e : ℕ} (hr : 1 < r)
    (h4 : r % 4 = 1) : padicValNat 2 (r ^ e + 1) = 1 := by
  have hodd : Odd r := by
    rw [Nat.odd_iff]
    by_contra h
    omega
  have hpow : r ^ e % 4 = 1 := by
    rw [Nat.pow_mod, h4, Nat.one_pow, Nat.mod_eq_of_lt (by norm_num)]
  have hpos : r ^ e + 1 ≠ 0 := by positivity
  have h2 : (2 : ℕ) ∣ r ^ e + 1 := (hodd.pow.add_odd odd_one).two_dvd
  have h4nd : ¬ (4 : ℕ) ∣ r ^ e + 1 := by
    intro h
    have h0 : (r ^ e + 1) % 4 = 0 := Nat.mod_eq_zero_of_dvd h
    rw [Nat.add_mod, hpow] at h0
    norm_num at h0
  have h1 : 1 ≤ padicValNat 2 (r ^ e + 1) := by
    rw [← padicValNat_dvd_iff_le (p := 2) (n := 1) hpos]
    simpa using h2
  have hlt : padicValNat 2 (r ^ e + 1) < 2 := by
    by_contra h
    have h2le : 2 ≤ padicValNat 2 (r ^ e + 1) := by omega
    exact h4nd ((padicValNat_dvd_iff_le (p := 2) (n := 2) hpos).mpr h2le)
  omega

/-- **Emission lemma.**  If a component `p^a` has `a` even and `q` is an odd
prime factor of `p^a + 1`, then the component `q^b` has dyadic cost exactly
one for every exponent `b`. -/
theorem cost_one_of_dvd_even_pow_add_one {p a q b : ℕ} (ha : Even a)
    (hqP : q.Prime) (hq2 : 2 < q) (hdvd : q ∣ p ^ a + 1) :
    padicValNat 2 (q ^ b + 1) = 1 :=
  padicValNat_two_eq_one_of_mod_four_eq_one (by omega)
    (odd_prime_factor_of_even_pow_add_one hqP hq2 ha hdvd)

end OMA
