import FermatObstructions
import ClassifyExtra

open scoped BigOperators

namespace UnitaryBalance

def officialWitness (c a : ℕ) : Prop :=
  let b := 2 ^ a * c
  let u := ∏ q ∈ b.primeFactors, (1 + q ^ b.factorization q)
  5 ≤ a ∧ ∃ S : Finset ℕ, 4 ≤ S.card ∧ S ⊆ Finset.Icc 3 u ∧
    (∀ p ∈ S, p.Prime ∧ ¬ p ∣ b) ∧
    u * (∏ p ∈ S, (1 + p)) = (2 * b) * ∏ p ∈ S, p

lemma singlePrimePower {c : ℕ} (hc : Odd c)
    (hpow : ∀ p ∈ c.primeFactors, 2 ≤ c.factorization p)
    (hcard : c.primeFactors.card = 1) :
    ∃ q e : ℕ, q.Prime ∧ q ≠ 2 ∧ 2 ≤ e ∧ c = q ^ e := by
  obtain ⟨q, hq⟩ := Finset.card_eq_one.mp hcard
  have hmem : q ∈ c.primeFactors := by simp [hq]
  have hprime := Nat.prime_of_mem_primeFactors hmem
  have hne : q ≠ 2 := by
    intro he
    have hd := Nat.dvd_of_mem_primeFactors hmem
    rw [he] at hd
    exact (Nat.not_even_iff_odd.mpr hc) (even_iff_two_dvd.mpr hd)
  refine ⟨q, c.factorization q, hprime, hne, hpow q hmem, ?_⟩
  have h := Nat.prod_primeFactors_pow_factorization hc.pos.ne'
  rw [hq, Finset.prod_singleton] at h
  exact h

lemma officialCoreIdentity {q e a : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hq2 : q ≠ 2) (he : e ≠ 0) (ha0 : a ≠ 0)
    (hE : (∏ p ∈ (2 ^ a * q ^ e).primeFactors,
        (1 + p ^ (2 ^ a * q ^ e).factorization p)) * (∏ p ∈ S, (1 + p)) =
      (2 * (2 ^ a * q ^ e)) * ∏ p ∈ S, p) :
    (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p := by
  have hpow2 : (2 : ℕ) ^ a ≠ 0 := pow_ne_zero _ (by decide)
  have hpowq : q ^ e ≠ 0 := pow_ne_zero _ hq.ne_zero
  have h2not : 2 ∉ ({q} : Finset ℕ) := by simp [Ne.symm hq2]
  have hpf : (2 ^ a * q ^ e).primeFactors = {2, q} := by
    rw [Nat.primeFactors_mul hpow2 hpowq, Nat.primeFactors_prime_pow ha0 Nat.prime_two,
      Nat.primeFactors_prime_pow he hq]
    rfl
  have hfac (p : ℕ) : (2 ^ a * q ^ e).factorization p =
      (if 2 = p then a else 0) + (if q = p then e else 0) := by
    rw [Nat.factorization_mul hpow2 hpowq, Nat.prime_two.factorization_pow, hq.factorization_pow]
    simp [Finsupp.single_apply, eq_comm]
  have hsum : (∏ p ∈ (2 ^ a * q ^ e).primeFactors,
      (1 + p ^ (2 ^ a * q ^ e).factorization p)) = (1 + 2 ^ a) * (1 + q ^ e) := by
    rw [hpf, Finset.prod_insert h2not, Finset.prod_singleton, hfac, hfac]
    simp [hq2, Ne.symm hq2]
  rw [hsum] at hE
  simpa [add_comm, pow_succ, mul_assoc, mul_comm, mul_left_comm] using hE

lemma officialCoreBalance {q e a : ℕ} (hq : q.Prime) (hq2 : q ≠ 2) (he : e ≠ 0)
    (hw : officialWitness (q ^ e) a) :
    ∃ S : Finset ℕ, (∀ p ∈ S, p.Prime ∧ p ≠ 2) ∧ q ∉ S ∧
      (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
        2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p := by
  obtain ⟨ha, S, -, -, hS, hE⟩ := hw
  have ha0 : a ≠ 0 := by omega
  have h2dvd : 2 ∣ 2 ^ a * q ^ e := dvd_mul_of_dvd_left (dvd_pow_self _ ha0) _
  have hqdvd : q ∣ 2 ^ a * q ^ e := dvd_mul_of_dvd_right (dvd_pow_self _ he) _
  refine ⟨S, fun p hp => ⟨(hS p hp).1, fun heq => (hS p hp).2 (heq ▸ h2dvd)⟩,
    fun hqS => (hS q hqS).2 hqdvd, ?_⟩
  exact officialCoreIdentity hq hq2 he ha0 hE

theorem official_no_balance_v2_9 {c m : ℕ} (hc : Odd c)
    (hpow : ∀ p ∈ c.primeFactors, 2 ≤ c.factorization p)
    (hcard : c.primeFactors.card = 1) (hm : Odd m) :
    ¬ officialWitness c (2 ^ 9 * m) := by
  intro hw
  obtain ⟨q, e, hq, hq2, he, rfl⟩ := singlePrimePower hc hpow hcard
  obtain ⟨S, hS, -, hE⟩ := officialCoreBalance hq hq2 (by omega) hw
  exact FermatObstructions.no_balance_v2_9_all_cores hq hm (fun p hp => (hS p hp).1) hE

theorem official_no_balance_v2_14 {c m : ℕ} (hc : Odd c)
    (hpow : ∀ p ∈ c.primeFactors, 2 ≤ c.factorization p)
    (hcard : c.primeFactors.card = 1) (hm : Odd m)
    (hCore : 116928085873074369829035993834596371340386703423373313 ∉ c.primeFactors) :
    ¬ officialWitness c (2 ^ 14 * m) := by
  intro hw
  obtain ⟨q, e, hq, hq2, he, rfl⟩ := singlePrimePower hc hpow hcard
  obtain ⟨S, hS, -, hE⟩ := officialCoreBalance hq hq2 (by omega) hw
  have hqRoot : q ≠ 116928085873074369829035993834596371340386703423373313 := by
    rw [Nat.primeFactors_prime_pow (by omega) hq] at hCore
    simpa [eq_comm] using hCore
  exact FermatObstructions.no_balance_v2_14_except_one_core hq hqRoot hm
    (fun p hp => (hS p hp).1) hE

theorem official_no_balance_3_5_small {a : ℕ} (hmax : a ≤ 90) :
    ¬ officialWitness (3 ^ 5) a := by
  intro hw
  obtain ⟨S, hS, h3, hE⟩ := officialCoreBalance Nat.prime_three (by decide) (by decide) hw
  exact Classify.no_balance_of_case Classify.c3e5_bounded_certificate hw.1 hmax hS h3 hE

theorem official_no_balance_3_7_small {a : ℕ} (hmax : a ≤ 90) :
    ¬ officialWitness (3 ^ 7) a := by
  intro hw
  obtain ⟨S, hS, h3, hE⟩ := officialCoreBalance Nat.prime_three (by decide) (by decide) hw
  exact Classify.no_balance_of_case Classify.c3e7_bounded_certificate hw.1 hmax hS h3 hE

end UnitaryBalance

#print axioms UnitaryBalance.official_no_balance_v2_9
#print axioms UnitaryBalance.official_no_balance_v2_14
#print axioms UnitaryBalance.official_no_balance_3_5_small
#print axioms UnitaryBalance.official_no_balance_3_7_small
