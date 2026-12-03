import Mathlib

open scoped BigOperators

namespace UnitaryBalance

lemma factorizationBalance {q e a r : ℕ} {S : Finset ℕ}
    (hq : q.Prime)
    (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p) :
    (2 ^ a + 1).factorization r + (q ^ e + 1).factorization r +
      (∑ p ∈ S, (p + 1).factorization r) =
        (2 ^ (a + 1)).factorization r + (q ^ e).factorization r +
          (if r ∈ S then 1 else 0) := by
  have hstep : ∀ x ∈ S, (x + 1) ≠ 0 := by omega
  have hpos : ∀ x ∈ S, x ≠ 0 := fun x hx => (hS x hx).ne_zero
  have hsum : (∑ p ∈ S, p.factorization r) = if r ∈ S then 1 else 0 := by
    calc
      _ = ∑ p ∈ S, if r = p then 1 else 0 := by
        apply Finset.sum_congr rfl
        intro p hp
        rw [(hS p hp).factorization]
        simp [Finsupp.single_apply, eq_comm]
      _ = _ := by simp
  have hf := congrArg (fun n : ℕ => n.factorization r) h
  have hl₁ : 2 ^ a + 1 ≠ 0 := Nat.succ_ne_zero _
  have hl₂ : q ^ e + 1 ≠ 0 := Nat.succ_ne_zero _
  have hr₁ : 2 ^ (a + 1) ≠ 0 := pow_ne_zero _ (by decide)
  have hr₂ : q ^ e ≠ 0 := pow_ne_zero _ hq.ne_zero
  have hL : (∏ p ∈ S, (p + 1)) ≠ 0 := Finset.prod_ne_zero_iff.mpr hstep
  have hR : (∏ p ∈ S, p) ≠ 0 := Finset.prod_ne_zero_iff.mpr hpos
  rw [Nat.factorization_mul (mul_ne_zero hl₁ hl₂) hL, Nat.factorization_mul hl₁ hl₂,
    Nat.factorization_mul (mul_ne_zero hr₁ hr₂) hR, Nat.factorization_mul hr₁ hr₂] at hf
  simpa only [Finsupp.add_apply, Nat.factorization_prod_apply hstep,
    Nat.factorization_prod_apply hpos, hsum] using hf

lemma localPrimeBudget {q e a r : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hr2 : r ≠ 2) (hrq : r ≠ q)
    (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p) :
    (2 ^ a + 1).factorization r + (q ^ e + 1).factorization r +
      (∑ p ∈ S, (p + 1).factorization r) = if r ∈ S then 1 else 0 := by
  simpa [Nat.prime_two.factorization_pow, hq.factorization_pow, hr2, hrq] using
    (factorizationBalance (r := r) hq hS h)

lemma corePrimeBudget {q e a : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hq2 : q ≠ 2) (hqS : q ∉ S)
    (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p) :
    (2 ^ a + 1).factorization q + (q ^ e + 1).factorization q +
      (∑ p ∈ S, (p + 1).factorization q) = e := by
  simpa [Nat.prime_two.factorization_pow, hq.factorization_pow, hq2, hqS] using
    (factorizationBalance (r := q) hq hS h)

lemma ordinaryPrimeIsForced {q e a r p : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hr : r.Prime) (hr2 : r ≠ 2) (hrq : r ≠ q)
    (hS : ∀ u ∈ S, u.Prime)
    (h : (2 ^ a + 1) * (q ^ e + 1) * ∏ u ∈ S, (u + 1) =
      2 ^ (a + 1) * q ^ e * ∏ u ∈ S, u)
    (hp : p ∈ S) (hrp : r ∣ p + 1) : r ∈ S := by
  have hpos : 0 < (p + 1).factorization r :=
    hr.factorization_pos_of_dvd (Nat.succ_ne_zero p) hrp
  have hsum : (p + 1).factorization r ≤ ∑ u ∈ S, (u + 1).factorization r :=
    Finset.single_le_sum (f := fun u => (u + 1).factorization r)
      (fun _ _ => Nat.zero_le _) hp
  have hBudget := localPrimeBudget hq hr2 hrq hS h
  by_contra hn
  rw [if_neg hn] at hBudget
  omega

lemma seedPrimeIsForced {q e a r : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hr : r.Prime) (hr2 : r ≠ 2) (hrq : r ≠ q)
    (hS : ∀ u ∈ S, u.Prime)
    (h : (2 ^ a + 1) * (q ^ e + 1) * ∏ u ∈ S, (u + 1) =
      2 ^ (a + 1) * q ^ e * ∏ u ∈ S, u)
    (hrseed : r ∣ 2 ^ a + 1) : r ∈ S := by
  have hpos : 0 < (2 ^ a + 1).factorization r :=
    hr.factorization_pos_of_dvd (Nat.succ_ne_zero _) hrseed
  have hBudget := localPrimeBudget hq hr2 hrq hS h
  by_contra hn
  rw [if_neg hn] at hBudget
  omega

lemma ordinaryPrimeSupplierUnique {q e a r p t : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hr : r.Prime) (hr2 : r ≠ 2) (hrq : r ≠ q)
    (hS : ∀ u ∈ S, u.Prime)
    (h : (2 ^ a + 1) * (q ^ e + 1) * ∏ u ∈ S, (u + 1) =
      2 ^ (a + 1) * q ^ e * ∏ u ∈ S, u)
    (hp : p ∈ S) (ht : t ∈ S) (hrp : r ∣ p + 1) (hrt : r ∣ t + 1) : p = t := by
  by_contra hpt
  have hposP : 0 < (p + 1).factorization r :=
    hr.factorization_pos_of_dvd (Nat.succ_ne_zero p) hrp
  have hposT : 0 < (t + 1).factorization r :=
    hr.factorization_pos_of_dvd (Nat.succ_ne_zero t) hrt
  have htErase : t ∈ S.erase p := Finset.mem_erase.mpr ⟨Ne.symm hpt, ht⟩
  have hsum : (t + 1).factorization r ≤ ∑ u ∈ S.erase p, (u + 1).factorization r :=
    Finset.single_le_sum (f := fun u => (u + 1).factorization r)
      (fun _ _ => Nat.zero_le _) htErase
  have hBudget := localPrimeBudget hq hr2 hrq hS h
  rw [← Finset.sum_erase_add S (fun u => (u + 1).factorization r) hp] at hBudget
  split_ifs at hBudget <;> omega

end UnitaryBalance

#print axioms UnitaryBalance.factorizationBalance
#print axioms UnitaryBalance.ordinaryPrimeIsForced
