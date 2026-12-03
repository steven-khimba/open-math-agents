import OfficialBalance
import InheritedCoreCollision

/-! A core-side prime supplying three conflicts with the binary seed at
two-adic height one. -/

open scoped BigOperators

namespace UnitaryBalance

theorem no_witness_v2a_one_of_core_supplies_three
    {q e n C p : ℕ} (hq : q.Prime) (hq2 : q ≠ 2) (hq3 : q ≠ 3)
    (hq5 : q ≠ 5) (he : e ≠ 0) (hn : Odd n) (hC : C ∣ q ^ e + 1)
    (hp : ForcedFrom C q p) (hp3 : 3 ∣ p + 1) :
    ¬ officialWitness (q ^ e) (2 * n) := by
  intro hw
  obtain ⟨S, hS, -, hB⟩ := officialCoreBalance hq hq2 he hw
  have hpr (x : ℕ) (hx : x ∈ S) : x.Prime := (hS x hx).1
  have hfive : 5 ∣ 2 ^ (2 * n) + 1 := by
    simpa [pow_mul] using (hn.nat_add_dvd_pow_add_pow (x := 4) (y := 1))
  have hfiveMem := seedPrimeIsForced hq (by decide : Nat.Prime 5)
    (by decide) (Ne.symm hq5) hpr hB hfive
  have force {x : ℕ} (hx : ForcedFrom C q x) : x ∈ S := by
    induction hx with
    | root hx hneq2 hneqq hseed =>
      have hbudget := localPrimeBudget hq hneq2 hneqq hpr hB
      have hpos := hx.factorization_pos_of_dvd (Nat.succ_ne_zero (q ^ e)) (hseed.trans hC)
      simp only [Nat.succ_eq_add_one] at hpos
      by_contra hn
      simp only [if_neg hn] at hbudget
      omega
    | step hx hneq2 hneqq hd _ ih =>
      exact ordinaryPrimeIsForced hq hx hneq2 hneqq hpr hB ih hd
  by_cases hp5 : p = 5
  · subst p
    have hbudget := localPrimeBudget hq (by decide : (5 : ℕ) ≠ 2) (Ne.symm hq5) hpr hB
    rw [if_pos hfiveMem] at hbudget
    have hseed := (by decide : Nat.Prime 5).factorization_pos_of_dvd
      (Nat.succ_ne_zero (2 ^ (2 * n))) hfive
    simp only [Nat.succ_eq_add_one] at hseed
    cases hp with
    | root _ _ _ hd =>
      have hcore := (by decide : Nat.Prime 5).factorization_pos_of_dvd
        (Nat.succ_ne_zero (q ^ e)) (hd.trans hC)
      simp only [Nat.succ_eq_add_one] at hcore
      omega
    | step _ _ _ hd parent =>
      have hpos := (by decide : Nat.Prime 5).factorization_pos_of_dvd
        (Nat.succ_ne_zero _) hd
      simp only [Nat.succ_eq_add_one] at hpos
      have hsum := Finset.single_le_sum (f := fun t => (t + 1).factorization 5)
        (fun _ _ => Nat.zero_le _) (force parent)
      omega
  · exact hp5 (ordinaryPrimeSupplierUnique hq Nat.prime_three (by decide)
      (Ne.symm hq3) hpr hB (force hp) hfiveMem hp3 (by decide))

private def primes : List (ℕ × ℕ × List (ℕ × ℕ)) :=
  [
    (46146251, 6, [(2, 1), (5, 4), (19, 1), (29, 1), (67, 1)]),
    (316955440822738177, 5, [(2, 8), (3, 2), (19, 1), (156901, 1), (46146251, 1)]),
    (2710207, 3, [(2, 1), (3, 3), (31, 1), (1619, 1)]),
    (16261243, 2, [(2, 1), (3, 1), (2710207, 1)]),
    (1260241990896941895937, 5, [(2, 8), (3, 1), (31, 1), (4013, 1), (811163, 1), (16261243, 1)]),
    (218416129, 19, [(2, 10), (3, 1), (7, 2), (1451, 1)]),
    (8745518543, 5, [(2, 1), (37, 1), (181, 1), (652943, 1)]),
    (268662329640961, 23, [(2, 11), (3, 1), (5, 1), (8745518543, 1)]),
    (11534473, 5, [(2, 3), (3, 2), (160201, 1)]),
    (692068381, 6, [(2, 2), (3, 1), (5, 1), (11534473, 1)])
  ]

private theorem primes_ok : Classify.prattOk [] primes = true := by decide +kernel

theorem no_witness_core_eleven_height_six {u n : ℕ} (hu : Odd u) (hn : Odd n) :
    ¬ officialWitness (11 ^ (64 * u)) (2 * n) := by
  have hr : Nat.Prime 316955440822738177 :=
    Classify.prattOk_sound primes [] primes_ok (by simp)
      (316955440822738177, 5, [(2, 8), (3, 2), (19, 1), (156901, 1), (46146251, 1)])
      (by decide)
  have hc : 11 ^ 64 + 1 ∣ 11 ^ (64 * u) + 1 :=
    core_shift_dvd_of_odd_cofactor 11 64 u hu
  have hpath : ForcedFrom (11 ^ 64 + 1) 11 251 := by
    refine ForcedFrom.step (p := 316955440822738177) (by norm_num) (by decide)
      (by decide) (by decide +kernel) (ForcedFrom.root hr (by decide) (by decide) ?_)
    decide +kernel
  exact no_witness_v2a_one_of_core_supplies_three (q := 11) (by decide) (by decide)
    (by decide) (by decide) (by have := hu.pos; omega) hn hc hpath (by decide)

theorem no_witness_core_twenty_three_height_six {u n : ℕ} (hu : Odd u) (hn : Odd n) :
    ¬ officialWitness (23 ^ (64 * u)) (2 * n) := by
  have hr : Nat.Prime 1260241990896941895937 :=
    Classify.prattOk_sound primes [] primes_ok (by simp)
      (1260241990896941895937, 5, [(2, 8), (3, 1), (31, 1), (4013, 1), (811163, 1), (16261243, 1)])
      (by decide)
  have hc : 23 ^ 64 + 1 ∣ 23 ^ (64 * u) + 1 :=
    core_shift_dvd_of_odd_cofactor 23 64 u hu
  have hpath : ForcedFrom (23 ^ 64 + 1) 23 11 := by
    refine ForcedFrom.step (p := 307) (by decide) (by decide) (by decide) (by decide) ?_
    refine ForcedFrom.step (p := 1260241990896941895937) (by norm_num) (by decide)
      (by decide) (by decide +kernel) (ForcedFrom.root hr (by decide) (by decide) ?_)
    decide +kernel
  exact no_witness_v2a_one_of_core_supplies_three (q := 23) (by decide) (by decide)
    (by decide) (by decide) (by have := hu.pos; omega) hn hc hpath (by decide)

theorem no_witness_core_41_height_9 {u n : ℕ} (hu : Odd u) (hn : Odd n) :
    ¬ officialWitness (41 ^ (512 * u)) (2 * n) := by
  have hr0 : Nat.Prime 218416129 :=
    Classify.prattOk_sound primes [] primes_ok (by simp) (218416129, 19, [(2, 10), (3, 1), (7, 2), (1451, 1)]) (by decide)
  have hc : 41 ^ 512 + 1 ∣ 41 ^ (512 * u) + 1 :=
    core_shift_dvd_of_odd_cofactor 41 512 u hu
  have hpath : ForcedFrom (41 ^ 512 + 1) 41 5 := by
    refine ForcedFrom.step (p := 218416129) (by decide) (by decide)
      (by decide) (by decide) (ForcedFrom.root hr0 (by decide) (by decide) ?_)
    decide +kernel
  exact no_witness_v2a_one_of_core_supplies_three (q := 41) (by decide) (by decide)
    (by decide) (by decide) (by have := hu.pos; omega) hn hc hpath (by decide)

theorem no_witness_core_53_height_10 {u n : ℕ} (hu : Odd u) (hn : Odd n) :
    ¬ officialWitness (53 ^ (1024 * u)) (2 * n) := by
  have hr0 : Nat.Prime 268662329640961 :=
    Classify.prattOk_sound primes [] primes_ok (by simp) (268662329640961, 23, [(2, 11), (3, 1), (5, 1), (8745518543, 1)]) (by decide)
  have hr1 : Nat.Prime 692068381 :=
    Classify.prattOk_sound primes [] primes_ok (by simp) (692068381, 6, [(2, 2), (3, 1), (5, 1), (11534473, 1)]) (by decide)
  have hc : 53 ^ 1024 + 1 ∣ 53 ^ (1024 * u) + 1 :=
    core_shift_dvd_of_odd_cofactor 53 1024 u hu
  have hpath : ForcedFrom (53 ^ 1024 + 1) 53 71 := by
    refine ForcedFrom.step (p := 692068381) (by decide) (by decide)
      (by decide) (by decide) ?_
    refine ForcedFrom.step (p := 268662329640961) hr1 (by decide)
      (by decide) (by decide) (ForcedFrom.root hr0 (by decide) (by decide) ?_)
    decide +kernel
  exact no_witness_v2a_one_of_core_supplies_three (q := 53) (by decide) (by decide)
    (by decide) (by decide) (by have := hu.pos; omega) hn hc hpath (by decide)

end UnitaryBalance

#print axioms UnitaryBalance.no_witness_core_eleven_height_six
#print axioms UnitaryBalance.no_witness_core_twenty_three_height_six

#print axioms UnitaryBalance.no_witness_core_41_height_9

#print axioms UnitaryBalance.no_witness_core_53_height_10
