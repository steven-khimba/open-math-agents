import Mathlib

/-!
# An upper bound on `omega(n)` in terms of the size of `n`

Dual to `OmegaGrowth.omega_grows_with_size` (a lower bound from Goto's bound):
for any `n ≠ 0`, the number of odd prime factors is at most `Nat.log 2 n`.
Indeed `3^m <= prod_{odd p} p <= n` (each odd prime is at least 3 and the
product of distinct prime factors divides `n`), so `2^m <= n` and
`m <= log_2 n`. Together the two results sandwich `omega_odd` between
`~log_2 log_2 n` and `log_2 n`; a *uniform* bound remains the open step.
-/

namespace Erdos1052OmegaUpperBound

private theorem prod_primes_dvd (N : ℕ) (S : Finset ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ N) : (∏ p ∈ S, p) ∣ N := by
  classical
  revert hS
  induction S using Finset.induction_on with
  | empty =>
      intro hS
      simp
  | @insert a T haT ih =>
      intro hS
      rw [Finset.prod_insert haT]
      have haN : a ∣ N := (hS a (by simp)).2
      have hT : ∀ p ∈ T, p.Prime ∧ p ∣ N := fun p hp => hS p (by simp [hp])
      have hTN : (∏ p ∈ T, p) ∣ N := ih hT
      have hcop : a.Coprime (∏ p ∈ T, p) := by
        rw [Nat.coprime_prod_right_iff]
        intro p hp
        exact (Nat.coprime_primes (hS a (by simp)).1 (hT p hp).1).2 (by
          intro heq
          subst heq
          exact haT hp)
      exact hcop.mul_dvd_of_dvd_of_dvd haN hTN

/-- `(n.primeFactors.erase 2).card <= Nat.log 2 n` for `n != 0`. -/
theorem odd_omega_le_log_two (n : ℕ) (hn0 : n ≠ 0) :
    (n.primeFactors.erase 2).card ≤ Nat.log 2 n := by
  let U := n.primeFactors.erase 2
  have hprime : ∀ p ∈ U, 3 ≤ p := by
    intro p hp
    change p ∈ (n.primeFactors).erase 2 at hp
    have herase := Finset.mem_erase.mp hp
    have hpf := Nat.mem_primeFactors.mp herase.2
    have hp2 : 2 ≤ p := hpf.1.two_le
    omega
  have hS : ∀ p ∈ U, p.Prime ∧ p ∣ n := by
    intro p hp
    change p ∈ (n.primeFactors).erase 2 at hp
    have hpf := Nat.mem_primeFactors.mp (Finset.mem_erase.mp hp).2
    exact ⟨hpf.1, hpf.2.1⟩
  have h3prod : (3 : ℕ) ^ U.card ≤ ∏ p ∈ U, p := by
    calc
      (3 : ℕ) ^ U.card = ∏ _p ∈ U, 3 := (Finset.prod_const (3 : ℕ)).symm
      _ ≤ ∏ p ∈ U, p := Finset.prod_le_prod' hprime
  have hprod_dvd : (∏ p ∈ U, p) ∣ n := prod_primes_dvd n U hS
  have hprod_le : (∏ p ∈ U, p) ≤ n := Nat.le_of_dvd (by omega) hprod_dvd
  have h2prod : (2 : ℕ) ^ U.card ≤ (3 : ℕ) ^ U.card :=
    Nat.pow_le_pow_left (by norm_num : (2 : ℕ) ≤ 3) U.card
  have h2n : (2 : ℕ) ^ U.card ≤ n := h2prod.trans (h3prod.trans hprod_le)
  exact Nat.le_log_of_pow_le (by norm_num : 1 < 2) h2n

end Erdos1052OmegaUpperBound

#print axioms Erdos1052OmegaUpperBound.odd_omega_le_log_two
