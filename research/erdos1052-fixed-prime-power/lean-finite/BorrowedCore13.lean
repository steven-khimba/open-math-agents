import OfficialBalance

open scoped BigOperators

namespace UnitaryBalance

/-- Independently checked version of the forced-factor collision used by
Left to Solve PR 175052. -/
theorem core13_no_balance_odd_multiple_632 {m : ℕ} (hm : Odd m) :
    ¬ officialWitness (3 ^ 13) (632 * m) := by
  intro hw
  obtain ⟨S, hS, -, hE⟩ :=
    officialCoreBalance Nat.prime_three (by decide) (by decide) hw
  have hp (p : ℕ) (h : p ∈ S) : p.Prime := (hS p h).1
  let cert : Nat × Nat × List (Nat × Nat) :=
    (286297736737, 7, [(2, 5), (3, 1), (11, 1), (79, 2), (43441, 1)])
  have hPrime : Nat.Prime 286297736737 := by
    exact Classify.prattOk_sound [cert] [] (by decide +kernel) (by simp) cert (by simp)
  have hSeed : 286297736737 ∣ (2 : ℕ) ^ (632 * m) + 1 := by
    have hBase : 286297736737 ∣ (2 : ℕ) ^ 632 + 1 := by decide +kernel
    rw [pow_mul]
    exact hBase.trans (by simpa only [one_pow] using
      hm.nat_add_dvd_pow_add_pow (2 ^ 632 : ℕ) 1)
  have hP : 286297736737 ∈ S :=
    seedPrimeIsForced Nat.prime_three hPrime (by decide) (by decide) hp hE hSeed
  have hCoreFactor : 398581 ∈ S := by
    have hPrimeCore : Nat.Prime 398581 := Classify.isPrimeT_sound (by decide +kernel)
    have hPos : 0 < (3 ^ 13 + 1 : ℕ).factorization 398581 :=
      hPrimeCore.factorization_pos_of_dvd (by decide) (by decide)
    have hBudget := localPrimeBudget (r := 398581) Nat.prime_three
      (by decide) (by decide) hp hE
    by_contra hn
    rw [if_neg hn] at hBudget
    omega
  have h617 : 617 ∈ S := ordinaryPrimeIsForced Nat.prime_three (by norm_num)
    (by decide) (by decide) hp hE hCoreFactor (by decide)
  have h103 : 103 ∈ S := ordinaryPrimeIsForced Nat.prime_three (by norm_num)
    (by decide) (by decide) hp hE h617 (by decide)
  have hEq := ordinaryPrimeSupplierUnique Nat.prime_three (by norm_num : Nat.Prime 13)
    (by decide) (by decide) hp hE hP h103 (by decide) (by decide)
  exact (by decide : (286297736737 : ℕ) ≠ 103) hEq

end UnitaryBalance

#print axioms UnitaryBalance.core13_no_balance_odd_multiple_632
