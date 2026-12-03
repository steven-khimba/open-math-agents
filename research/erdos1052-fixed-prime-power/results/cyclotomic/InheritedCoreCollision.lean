import Balance

open scoped BigOperators

namespace UnitaryBalance

/-- An ordinary prime forced by a root of a fixed core factor, by repeated
descent along prime divisors of shifts. -/
inductive ForcedFrom (C q : ℕ) : ℕ → Prop
  | root {r : ℕ} : r.Prime → r ≠ 2 → r ≠ q → r ∣ C → ForcedFrom C q r
  | step {r p : ℕ} : r.Prime → r ≠ 2 → r ≠ q → r ∣ p + 1 →
      ForcedFrom C q p → ForcedFrom C q r

/-- There are two demands for the same ordinary prime: from the core
twice, from one shift twice, from the core and a shift, or from two
distinct shifts. -/
def RepeatedCoreDemand (C q r : ℕ) : Prop :=
  r ^ 2 ∣ C ∨
    (∃ p, ForcedFrom C q p ∧ r ^ 2 ∣ p + 1) ∨
    (r ∣ C ∧ ∃ p, ForcedFrom C q p ∧ r ∣ p + 1) ∨
    ∃ p t, p ≠ t ∧ ForcedFrom C q p ∧ ForcedFrom C q t ∧ r ∣ p + 1 ∧ r ∣ t + 1

/-- A collision forced by a divisor of the core shift rules out every
binary exponent. The divisor may be much smaller than the full shift. -/
theorem incompatible_of_inherited_core_collision {q e a C r : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hr : r.Prime) (hr2 : r ≠ 2) (hrq : r ≠ q)
    (hC : C ∣ q ^ e + 1) (hCollision : RepeatedCoreDemand C q r)
    (hS : ∀ p ∈ S, p.Prime)
    (hB : (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  have membership {p : ℕ} (h : ForcedFrom C q p) : p ∈ S := by
    induction h with
    | root hp hp2 hpq hd =>
      have hpos := hp.factorization_pos_of_dvd (Nat.succ_ne_zero (q ^ e)) (hd.trans hC)
      have hbudget := localPrimeBudget hq hp2 hpq hS hB
      simp only [Nat.succ_eq_add_one] at hpos
      by_contra hn
      rw [if_neg hn] at hbudget
      omega
    | step hp hp2 hpq hd _ ih =>
      exact ordinaryPrimeIsForced hq hp hp2 hpq hS hB ih hd
  have hbudget := localPrimeBudget hq hr2 hrq hS hB
  have hsum (p : ℕ) (hp : p ∈ S) :
      (p + 1).factorization r ≤ ∑ t ∈ S, (t + 1).factorization r :=
    Finset.single_le_sum (f := fun t => (t + 1).factorization r)
      (fun _ _ => Nat.zero_le _) hp
  rcases hCollision with hz | ⟨p, hp, hd⟩ | ⟨hd, p, hp, hpd⟩ |
    ⟨p, t, hne, hp, ht, hpd, htd⟩
  · have htwo := (hr.pow_dvd_iff_le_factorization (Nat.succ_ne_zero (q^e))).mp (hz.trans hC)
    simp only [Nat.succ_eq_add_one] at *
    split_ifs at hbudget <;> omega
  · have htwo := (hr.pow_dvd_iff_le_factorization (Nat.succ_ne_zero p)).mp hd
    have hs := hsum p (membership hp)
    simp only [Nat.succ_eq_add_one] at *
    split_ifs at hbudget <;> omega
  · have hone := hr.factorization_pos_of_dvd (Nat.succ_ne_zero (q^e)) (hd.trans hC)
    have htwo := hr.factorization_pos_of_dvd (Nat.succ_ne_zero p) hpd
    have hs := hsum p (membership hp)
    simp only [Nat.succ_eq_add_one] at *
    split_ifs at hbudget <;> omega
  · exact hne (ordinaryPrimeSupplierUnique hq hr hr2 hrq hS hB
      (membership hp) (membership ht) hpd htd)

/-- Example replay: the forced branches through 13 and 601 both supply 7. -/
theorem core_five_six_collision : RepeatedCoreDemand (5 ^ 6 + 1) 5 7 := by
  apply Or.inr
  apply Or.inr
  apply Or.inr
  exact ⟨13, 601, by norm_num, ForcedFrom.root (by norm_num) (by norm_num) (by norm_num) (by norm_num),
    ForcedFrom.root (by norm_num) (by norm_num) (by norm_num) (by norm_num), by norm_num, by norm_num⟩

/-- The core divisor relation used for all odd-multiple inheritance. -/
theorem core_shift_dvd_of_odd_cofactor (q d k : ℕ) (hk : Odd k) :
    q ^ d + 1 ∣ q ^ (d * k) + 1 := by
  simpa only [one_pow, pow_mul] using
    (hk.nat_add_dvd_pow_add_pow (x := q ^ d) (y := 1))

end UnitaryBalance

#print axioms UnitaryBalance.incompatible_of_inherited_core_collision
#print axioms UnitaryBalance.core_five_six_collision
#print axioms UnitaryBalance.core_shift_dvd_of_odd_cofactor
