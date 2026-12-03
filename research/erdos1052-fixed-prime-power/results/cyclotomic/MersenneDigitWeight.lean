import Mathlib

namespace UnitaryBalance

open Finset

private def sumPowers (digits : List ℕ) : ℕ :=
  (digits.map fun i => (2 : ℕ) ^ i).sum

private theorem pow_reduce_mersenne (k n : ℕ) :
    (2 : ℕ) ^ n ≡ 2 ^ (n % k) [MOD 2 ^ k - 1] := by
  have hbase : (2 : ℕ) ^ k ≡ 1 [MOD (2 : ℕ) ^ k - 1] := by
    calc
      (2 : ℕ) ^ k = ((2 : ℕ) ^ k - 1) * 1 + 1 := by
        have : 0 < (2 : ℕ) ^ k := by positivity
        omega
      _ ≡ 1 [MOD (2 : ℕ) ^ k - 1] := Nat.ModEq.modulus_mul_add
  calc
    (2 : ℕ) ^ n = 2 ^ (n % k) * (2 ^ k) ^ (n / k) := by
      rw [← pow_mul, ← pow_add, Nat.mod_add_div]
    _ ≡ 2 ^ (n % k) * 1 ^ (n / k) [MOD (2 : ℕ) ^ k - 1] :=
      (hbase.pow _).mul_left _
    _ = _ := by simp

private theorem sum_reduce_mersenne (k : ℕ) (digits : List ℕ) :
    sumPowers digits ≡ sumPowers (digits.map (· % k)) [MOD (2 : ℕ) ^ k - 1] := by
  induction digits with
  | nil => exact Nat.ModEq.rfl
  | cons i l ih =>
      simpa only [sumPowers, List.map_cons, List.sum_cons] using
        (pow_reduce_mersenne k i).add ih

private theorem duplicate_perm_front {a : ℕ} {l : List ℕ} (h : l.Duplicate a) :
    ∃ rest : List ℕ, l.Perm (a :: a :: rest) := by
  induction h with
  | cons_mem h =>
      exact ⟨_, (List.perm_cons_erase h).cons a⟩
  | @cons_duplicate y l _ ih =>
      obtain ⟨rest, perm⟩ := ih
      exact ⟨y :: rest,
        (perm.cons y).trans ((List.Perm.swap a y (a :: rest)).trans
          ((List.Perm.swap a y rest).cons a))⟩

private theorem sum_range_powers (k : ℕ) :
    ∑ i ∈ range k, (2 : ℕ) ^ i = 2 ^ k - 1 := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [Finset.sum_range_succ, ih, pow_succ]
      have : 0 < (2 : ℕ) ^ k := by positivity
      omega

private theorem mersenne_digit_bound_reduced (k : ℕ) (hk : 0 < k) (digits : List ℕ)
    (hne : digits ≠ []) (hbound : ∀ i ∈ digits, i < k)
    (hdvd : (2 : ℕ) ^ k - 1 ∣ sumPowers digits) :
    k ≤ digits.length := by
  classical
  by_cases hn : digits.Nodup
  · by_contra! hsmall
    have hsub : digits.toFinset ⊆ range k := by
      intro i hi
      exact mem_range.mpr (hbound i (List.mem_toFinset.mp hi))
    have hmissing : ∃ i ∈ range k, i ∉ digits.toFinset := by
      by_contra! h
      have heq : digits.toFinset = range k := Finset.Subset.antisymm hsub h
      have hcard := congrArg Finset.card heq
      rw [List.toFinset_card_of_nodup hn, card_range] at hcard
      omega
    obtain ⟨i, hi, hnot⟩ := hmissing
    have hlt : sumPowers digits < (2 : ℕ) ^ k - 1 := by
      rw [← sum_range_powers k, sumPowers, ← List.sum_toFinset _ hn]
      exact sum_lt_sum_of_subset hsub hi hnot (by positivity) (by
        intro j hj hj'
        exact Nat.zero_le _)
    have hpos : 0 < sumPowers digits := by
      apply List.sum_pos
      · intro x hx
        obtain ⟨i, _, rfl⟩ := List.mem_map.mp hx
        positivity
      · intro hnil
        cases digits with
        | nil => exact hne rfl
        | cons i l => simp at hnil
    exact (not_le_of_gt hlt) (Nat.le_of_dvd hpos hdvd)
  · obtain ⟨a, ha⟩ := List.exists_duplicate_iff_not_nodup.mpr hn
    obtain ⟨rest, hp⟩ := duplicate_perm_front ha
    have hlen := hp.length_eq
    let shorter := (a + 1) % k :: rest
    have hshort_bound : ∀ i ∈ shorter, i < k := by
      intro i hi
      rcases List.mem_cons.mp hi with rfl | hr
      · exact Nat.mod_lt _ hk
      · exact hbound i (hp.mem_iff.mpr (by simp [hr]))
    have hshort_dvd : (2 : ℕ) ^ k - 1 ∣ sumPowers shorter := by
      apply Nat.modEq_zero_iff_dvd.mp
      apply Nat.ModEq.trans _ hdvd.modEq_zero_nat
      have hsum : sumPowers digits = 2 ^ a + 2 ^ a + sumPowers rest := by
        simpa [sumPowers, add_assoc] using
          (hp.map fun i => (2 : ℕ) ^ i).sum_eq
      rw [hsum, ← two_mul]
      have hcarry : (2 : ℕ) * 2 ^ a = 2 ^ (a+1) := by rw [pow_succ, mul_comm]
      rw [hcarry]
      exact (pow_reduce_mersenne k (a+1)).symm.add Nat.ModEq.rfl
    have hrec := mersenne_digit_bound_reduced k hk shorter (by simp [shorter])
      hshort_bound hshort_dvd
    simp [shorter] at hrec
    simp at hlen
    omega
termination_by digits.length
decreasing_by
  simp
  simp at hlen
  omega

/-- Every nonempty representation of a multiple of a Mersenne number
as a sum of dyadic powers uses at least its Mersenne exponent many
summands. Repetitions in the list of powers are allowed. -/
theorem mersenne_dvd_sum_powers_length {k : ℕ} (hk : 0 < k) (digits : List ℕ)
    (hne : digits ≠ []) (hdvd : (2 : ℕ) ^ k - 1 ∣ (digits.map fun i => (2 : ℕ) ^ i).sum) :
    k ≤ digits.length := by
  have hdvd' : (2 : ℕ) ^ k - 1 ∣ sumPowers (digits.map (· % k)) :=
    Nat.modEq_zero_iff_dvd.mp
      ((sum_reduce_mersenne k digits).symm.trans hdvd.modEq_zero_nat)
  have h := mersenne_digit_bound_reduced k hk (digits.map (· % k))
    (by simpa using hne)
    (by intro i hi; obtain ⟨a, _, rfl⟩ := List.mem_map.mp hi; exact Nat.mod_lt _ hk) hdvd'
  simpa using h

/-- The two positive summands of a Mersenne multiple must have
enough binary digits of weight one between them. -/
theorem mersenne_dvd_add_bitIndices_length {k a b : ℕ} (hk : 0 < k)
    (hpos : 0 < a + b) (hdvd : (2 : ℕ) ^ k - 1 ∣ a + b) :
    k ≤ a.bitIndices.length + b.bitIndices.length := by
  have hsum (n : ℕ) : sumPowers n.bitIndices = n := by
    rw [sumPowers, ← List.sum_toFinset _ Nat.bitIndices_sorted.nodup]
    exact Finset.sum_toFinset_bitIndices_two_pow n
  let digits := a.bitIndices ++ b.bitIndices
  have hdigits : sumPowers digits = a + b := by
    change (List.map (fun i => (2 : ℕ) ^ i) (a.bitIndices ++ b.bitIndices)).sum = a + b
    rw [List.map_append, List.sum_append]
    exact congrArg₂ (· + ·) (hsum a) (hsum b)
  have hne : digits ≠ [] := by
    intro hnil
    rw [hnil] at hdigits
    change 0 = a + b at hdigits
    omega
  have hdvd' : (2 : ℕ) ^ k - 1 ∣ sumPowers digits := by rwa [hdigits]
  have h := mersenne_dvd_sum_powers_length hk digits hne hdvd'
  simpa [digits] using h

end UnitaryBalance

#print axioms UnitaryBalance.mersenne_dvd_sum_powers_length
#print axioms UnitaryBalance.mersenne_dvd_add_bitIndices_length
