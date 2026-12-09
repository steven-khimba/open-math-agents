import Mathlib

/-!
Erdős 1052: layer primes of `2^a + 1` when `a` is even.

If `r` is a primitive prime of the layer `d = 2^(s+1) * c` with `s = v2(a)`,
then `d ∣ r - 1` (`ord_r(2) = d` and Fermat).  For `s >= 1` this gives
`r = 1 mod 4`, and then:

* the component `r^e` has dyadic cost exactly one for every `e >= 1`;
* `r + 1` is not a power of two, so `r` is never a Mersenne terminal.

This is Theorem 2 of `erdos1052-layer-count-of-a-new.md`.
-/

namespace OMA

/-- A prime whose multiplicative order of 2 is `2^(s+1) * c` with `s >= 1`
is `1` modulo `4`. -/
theorem mod_four_eq_one_of_orderOf_two {r s c : ℕ} (hr : r.Prime) (hs : 1 ≤ s)
    (hc : 0 < c) (hord : orderOf (2 : ZMod r) = 2 ^ (s + 1) * c) : r % 4 = 1 := by
  have hr2 : 2 ≤ r := hr.two_le
  have hpos_exp : 0 < 2 ^ (s + 1) * c := by positivity
  have hrne : r ≠ 2 := by
    rintro rfl
    have h1 : (2 : ZMod 2) ^ (2 ^ (s + 1) * c) = 1 := by
      rw [← hord]
      exact pow_orderOf_eq_one 2
    rw [show (2 : ZMod 2) = 0 by decide, zero_pow (by omega)] at h1
    exact zero_ne_one h1
  have hne : (2 : ZMod r) ≠ 0 := by
    intro h
    have hd : r ∣ 2 := (ZMod.natCast_eq_zero_iff 2 r).mp h
    rcases (Nat.dvd_prime Nat.prime_two).mp hd with h1 | h1
    · exact hr.ne_one h1
    · exact hrne h1
  have hdvd : 2 ^ (s + 1) * c ∣ r - 1 := by
    rw [← hord]
    exact @ZMod.orderOf_dvd_card_sub_one r ⟨hr⟩ 2 hne
  have h4 : (4 : ℕ) ∣ r - 1 := by
    have h4d : (4 : ℕ) ∣ 2 ^ (s + 1) := by
      have h : (2 : ℕ) ^ (s + 1) = 4 * 2 ^ (s - 1) := by
        rw [show s + 1 = 2 + (s - 1) by omega, pow_add]
        norm_num
      exact ⟨2 ^ (s - 1), h⟩
    exact h4d.trans ((dvd_mul_right _ _).trans hdvd)
  have hpos : 0 < r := hr.pos
  have hre : r = (r - 1) + 1 := by omega
  rw [hre, Nat.add_mod, Nat.mod_eq_zero_of_dvd h4]

/-- For odd `r = 1 mod 4`, the component `r^e` (`e >= 1`) has dyadic cost
exactly one. -/
theorem padicValNat_two_pow_add_one_eq_one {r e : ℕ} (hodd : Odd r)
    (h4 : r % 4 = 1) (_he : 1 ≤ e) : padicValNat 2 (r ^ e + 1) = 1 := by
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

/-- For `r = 1 mod 4` with `r > 1`, the successor `r + 1` is not a power of
two: `r` is never a Mersenne terminal. -/
theorem not_exists_pow_two_of_mod_four {r : ℕ} (h4 : r % 4 = 1) (hr : 1 < r) :
    ¬ ∃ h, r + 1 = 2 ^ h := by
  rintro ⟨h, hh⟩
  have h2 : 2 ≤ h := by
    rcases h with _ | _ | h
    · norm_num at hh
      omega
    · norm_num at hh
      omega
    · omega
  have h4dvd : (4 : ℕ) ∣ 2 ^ h := by
    have h := Nat.pow_dvd_pow 2 h2
    norm_num at h
    exact h
  rw [← hh] at h4dvd
  have h0 : (r + 1) % 4 = 0 := Nat.mod_eq_zero_of_dvd h4dvd
  rw [Nat.add_mod, h4] at h0
  norm_num at h0

/-- Theorem 2: at even `a`, every layer prime is `1 mod 4`, its component has
dyadic cost one for every exponent, and it is never a Mersenne terminal. -/
theorem layer_prime_cost_one_and_not_terminal {r s c : ℕ} (hr : r.Prime)
    (hs : 1 ≤ s) (hc : 0 < c) (hord : orderOf (2 : ZMod r) = 2 ^ (s + 1) * c) :
    r % 4 = 1 ∧ (∀ e, 1 ≤ e → padicValNat 2 (r ^ e + 1) = 1) ∧
      ¬ ∃ h, r + 1 = 2 ^ h := by
  have h4 := mod_four_eq_one_of_orderOf_two hr hs hc hord
  have hodd : Odd r := hr.odd_of_ne_two (by
    rintro rfl
    norm_num at h4)
  refine ⟨h4, fun e he => padicValNat_two_pow_add_one_eq_one hodd h4 he, ?_⟩
  apply not_exists_pow_two_of_mod_four h4
  have := hr.two_le
  omega

end OMA
