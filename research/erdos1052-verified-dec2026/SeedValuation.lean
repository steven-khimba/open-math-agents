import Mathlib

/-!
# Seed valuations are exactly one

Instantiation piece for `ExactThreeFromBudget.power_of_two_seed_contradiction_from_budget`:
with `f_p = padicValNat 2 (1 + p^(n.factorization p))`, the hypothesis
`f_p = 1` on the seed set `S` follows from the multiplicative-order congruence
`p ≡ 1 mod 4` for seed primes.

Credit: the short `a % 4 = 2 -> padicValNat 2 a = 1` argument is copied (with
its idea) from
`OMA.R_Erdos1052_erdos_1052_R1_H2_R1_H1_R1_H2_R1_H4_R1_H2_R1_H2_R1_H2_R2_H2_R2.valuation_of_two_mod_four`
(via the LTS Wiki).
-/

namespace Erdos1052SeedValuation

/-- `p ≡ 1 mod 4` forces `1 + p^e ≡ 2 mod 4` for every exponent. -/
theorem one_add_pow_mod_four {p e : ℕ} (h : p % 4 = 1) : (1 + p ^ e) % 4 = 2 := by
  have hp1 : 1 ≤ p := by omega
  have hm' : 1 ≡ p [MOD 4] := (Nat.modEq_iff_dvd' hp1).2 (by omega)
  have hm : p ≡ 1 [MOD 4] := hm'.symm
  have hp : p ^ e ≡ 1 ^ e [MOD 4] := Nat.ModEq.pow e hm
  have hp1 : p ^ e ≡ 1 [MOD 4] := by simpa using hp
  have hsum : 1 + p ^ e ≡ 1 + 1 [MOD 4] := Nat.ModEq.add_left 1 hp1
  have hres : (1 + p ^ e) % 4 ≡ 2 [MOD 4] :=
    (Nat.mod_modEq (1 + p ^ e) 4).trans (by simpa using hsum)
  exact Nat.ModEq.eq_of_lt_of_lt hres (Nat.mod_lt _ (by norm_num)) (by norm_num)

/-- For `p ≡ 1 mod 4`, `padicValNat 2 (1 + p^e) = 1`. -/
theorem valuation_one_of_mod_four {p e : ℕ} (h : p % 4 = 1) :
    padicValNat 2 (1 + p ^ e) = 1 := by
  let a := 1 + p ^ e
  have ha : a % 4 = 2 := by simpa [a] using one_add_pow_mod_four h
  have e' : a = 2 * (a / 2) := by omega
  have notEven : ¬ 2 ∣ a / 2 := by omega
  calc
    padicValNat 2 a = padicValNat 2 2 + padicValNat 2 (a / 2) :=
      (congrArg (padicValNat 2) e').trans (padicValNat.mul (by decide) (by omega))
    _ = 1 := by
      rw [padicValNat.eq_zero_of_not_dvd notEven, padicValNat_self, add_zero]

/-- `4 ∣ p - 1` gives `p ≡ 1 mod 4`. -/
theorem mod_four_eq_one_of_four_dvd_pred {p : ℕ} (hp : 1 ≤ p) (h : 4 ∣ p - 1) :
    p % 4 = 1 := by
  omega

/-- On a set of primes congruent to 1 mod 4, all seed valuations equal one. -/
theorem seed_valuations_eq_one (S : Finset ℕ) (n : ℕ)
    (hS : ∀ p ∈ S, p % 4 = 1) :
    ∀ p ∈ S, padicValNat 2 (1 + p ^ n.factorization p) = 1 := by
  intro p hp
  exact valuation_one_of_mod_four (hS p hp)


/-- The order congruence `2^(s+1) | p - 1` (`s >= 1`) gives `p ≡ 1 mod 4`. -/
theorem mod_four_eq_one_of_pow_two_dvd_pred {s p : ℕ} (hs : 1 ≤ s) (hp : 1 ≤ p)
    (h : 2 ^ (s + 1) ∣ p - 1) : p % 4 = 1 := by
  have h4pow : 2 ^ 2 ∣ 2 ^ (s + 1) := Nat.pow_dvd_pow 2 (by omega)
  have h4 : 4 ∣ p - 1 := by
    norm_num at h4pow
    exact h4pow.trans h
  exact mod_four_eq_one_of_four_dvd_pred hp h4

end Erdos1052SeedValuation

#print axioms Erdos1052SeedValuation.one_add_pow_mod_four
#print axioms Erdos1052SeedValuation.valuation_one_of_mod_four
#print axioms Erdos1052SeedValuation.mod_four_eq_one_of_four_dvd_pred
#print axioms Erdos1052SeedValuation.seed_valuations_eq_one
#print axioms Erdos1052SeedValuation.mod_four_eq_one_of_pow_two_dvd_pred
