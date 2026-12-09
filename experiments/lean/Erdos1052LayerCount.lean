import Mathlib

/-!
Erdős 1052: the number of cyclotomic layers of `2^a + 1`.

The standard factorisation is `2^a + 1 = prod over d | 2a, d not| a of
Phi_d(2)`.  The combinatorial content of
`erdos1052-layer-count-of-a-new.md` is that the index set has exactly
`tau (oddpart a)` elements.  This file kernel-checks the equivalent
divisor count: among the divisors of `2a`, exactly `#(oddpart a).divisors`
do not divide `a`.
-/

namespace OMA

/-- `padicValNat 2 (2 * a) = padicValNat 2 a + 1` for `a ≠ 0`. -/
lemma padicValNat_two_mul_two {a : ℕ} (ha : a ≠ 0) :
    padicValNat 2 (2 * a) = padicValNat 2 a + 1 := by
  have h2 : padicValNat 2 2 = 1 := padicValNat.self (by norm_num)
  rw [padicValNat.mul (by norm_num) ha, h2]
  omega

/-- The divisors of `2a` that do not divide `a` are exactly the divisors of
the odd part `a / 2^(v2 a)`, scaled by `2^(v2 a + 1)`.  Hence their count is
`#(odd part a).divisors`, the number of cyclotomic layers of `2^a + 1`. -/
theorem card_divisors_two_mul_sdiff_divisors (a : ℕ) (ha : a ≠ 0) :
    (Nat.divisors (2 * a) \ Nat.divisors a).card
      = (Nat.divisors (a / 2 ^ padicValNat 2 a)).card := by
  have h2a : 2 * a ≠ 0 := Nat.mul_ne_zero (by norm_num) ha
  have hsub : Nat.divisors a ⊆ Nat.divisors (2 * a) := by
    intro d hd
    rw [Nat.mem_divisors] at hd ⊢
    obtain ⟨hdvd, -⟩ := hd
    exact ⟨by rw [Nat.mul_comm]; exact dvd_mul_of_dvd_left hdvd 2, h2a⟩
  rw [Finset.card_sdiff, Finset.inter_eq_left.mpr hsub]
  set s := padicValNat 2 a with hs
  set M := a / 2 ^ s with hM
  have hdvd : 2 ^ s ∣ a := by rw [hs]; exact pow_padicValNat_dvd
  have hsM : 2 ^ s * M = a := Nat.mul_div_cancel' hdvd
  have hM0 : M ≠ 0 := by
    intro h
    rw [h, mul_zero] at hsM
    exact ha hsM.symm
  have hnot : ¬ 2 ^ (s + 1) ∣ a := by
    have h := pow_succ_padicValNat_not_dvd (p := 2) ha
    simpa [hs] using h
  have hModd : Odd M := by
    rw [Nat.odd_iff]
    by_contra h
    have h2M : 2 ∣ M := by omega
    have : 2 ^ (s + 1) ∣ a := by
      rw [← hsM, pow_succ]
      exact mul_dvd_mul_left (2 ^ s) h2M
    exact hnot this
  have hcop : (2 ^ (s + 1)).Coprime M := (Nat.coprime_two_left.mpr hModd).pow_left (s + 1)
  have hcop' : (2 ^ s).Coprime M := (Nat.coprime_two_left.mpr hModd).pow_left s
  have h2aeq : 2 * a = 2 ^ (s + 1) * M := by
    rw [← hsM, pow_succ]
    ring
  have hcard_pow : ∀ k : ℕ, (Nat.divisors (2 ^ k)).card = k + 1 := by
    intro k
    rw [Nat.divisors_prime_pow (by norm_num : Nat.Prime 2) k, Finset.card_map,
      Finset.card_range]
  have hcard2a : (Nat.divisors (2 * a)).card = (s + 2) * (Nat.divisors M).card := by
    rw [h2aeq, Nat.Coprime.card_divisors_mul hcop, hcard_pow]
  have hcarda : (Nat.divisors a).card = (s + 1) * (Nat.divisors M).card := by
    rw [← hsM, Nat.Coprime.card_divisors_mul hcop', hcard_pow]
  rw [hcard2a, hcarda, Nat.card_divisors hM0, ← Nat.sub_mul, show s + 2 - (s + 1) = 1 by omega,
    one_mul]

end OMA
