import OMAReductions.R_Erdos1052_erdos_1052_R1

/-! A unitary perfect number is uniquely determined by its 2-component and repeated odd
prime powers. A missing odd prime may only be supplied by a fixed component or by a larger
odd prime of exponent one. -/

namespace OMA.Erdos1052CoreUniqueness

open OMA.R_Erdos1052_erdos_1052_R1 (prod_eq_two_mul)
open scoped BigOperators

private theorem same_exponent_of_mem {n m q : ℕ} (hn : n ≠ 0) (hm : m ≠ 0)
    (hrep : ∀ p, p.Prime → p ≠ 2 →
      (2 ≤ n.factorization p ∨ 2 ≤ m.factorization p) → n.factorization p = m.factorization p)
    (hqn : q ∈ n.primeFactors) (hqm : q ∈ m.primeFactors) (hq2 : q ≠ 2) :
    n.factorization q = m.factorization q := by
  have hq := Nat.prime_of_mem_primeFactors hqn
  have hnq := hq.factorization_pos_of_dvd hn (Nat.dvd_of_mem_primeFactors hqn)
  have hmq := hq.factorization_pos_of_dvd hm (Nat.dvd_of_mem_primeFactors hqm)
  by_cases hlarge : 2 ≤ n.factorization q ∨ 2 ≤ m.factorization q
  · exact hrep q hq hq2 hlarge
  · omega

private theorem primeFactors_subset_of_seed_dvd {n m : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (hm : Erdos1052.IsUnitaryPerfect m)
    (h2mem : 2 ∈ n.primeFactors → 2 ∈ m.primeFactors)
    (hseed : 1 + 2 ^ n.factorization 2 ∣ 1 + 2 ^ m.factorization 2)
    (hrep : ∀ p, p.Prime → p ≠ 2 →
      (2 ≤ n.factorization p ∨ 2 ≤ m.factorization p) → n.factorization p = m.factorization p) :
    n.primeFactors ⊆ m.primeFactors := by
  classical
  by_contra hsub
  have hD : (n.primeFactors \ m.primeFactors).Nonempty := by
    by_contra hnD
    apply hsub
    intro q hqn
    by_contra hqm
    exact hnD ⟨q, Finset.mem_sdiff.mpr ⟨hqn, hqm⟩⟩
  let p := (n.primeFactors \ m.primeFactors).max' hD
  have hp_mem := Finset.mem_sdiff.mp (Finset.max'_mem _ hD)
  have hpn : p ∈ n.primeFactors := hp_mem.1
  have hpm : p ∉ m.primeFactors := hp_mem.2
  have hp := Nat.prime_of_mem_primeFactors hpn
  have mem_of_exp {q : ℕ} (hq : q.Prime) (he : 1 ≤ m.factorization q) :
      q ∈ m.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨hq, (hq.dvd_iff_one_le_factorization hm.2.ne').mpr he, hm.2.ne'⟩
  have hp2 : p ≠ 2 := by
    intro hp_eq
    have h2n : 2 ∈ n.primeFactors := hp_eq ▸ hpn
    exact hpm (hp_eq.symm ▸ h2mem h2n)
  have hpdiv : p ∣ ∏ q ∈ n.primeFactors, (1 + q ^ n.factorization q) := by
    rw [prod_eq_two_mul hn]
    exact (Nat.dvd_of_mem_primeFactors hpn).mul_left 2
  obtain ⟨q, hqn, hsupplies⟩ := (Prime.dvd_finsetProd_iff hp.prime _).mp hpdiv
  have hq := Nat.prime_of_mem_primeFactors hqn
  have hqexp := hq.factorization_pos_of_dvd hn.2.ne' (Nat.dvd_of_mem_primeFactors hqn)
  have transfer (hqm : q ∈ m.primeFactors)
      (hq_supplies : p ∣ 1 + q ^ m.factorization q) : False := by
    have hdiv := hq_supplies.trans
      (Finset.dvd_prod_of_mem (fun r => 1 + r ^ m.factorization r) hqm)
    rw [prod_eq_two_mul hm] at hdiv
    rcases hp.dvd_mul.mp hdiv with hp_dvd_two | hp_dvd_m
    · exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp hp_dvd_two)
    · exact hpm (Nat.mem_primeFactors.mpr ⟨hp, hp_dvd_m, hm.2.ne'⟩)
  by_cases hq2 : q = 2
  · subst q
    exact transfer (h2mem hqn) (hsupplies.trans hseed)
  by_cases hlarge : 2 ≤ n.factorization q
  · have heq := hrep q hq hq2 (Or.inl hlarge)
    exact transfer (mem_of_exp hq (by omega)) (heq ▸ hsupplies)
  have hsimple : n.factorization q = 1 := by omega
  rw [hsimple, pow_one] at hsupplies
  have hqeven : 2 ∣ 1 + q := even_iff_two_dvd.mp (by
    simpa only [add_comm 1] using (hq.odd_of_ne_two hq2).add_one)
  have hdiv := (hp.odd_of_ne_two hp2).coprime_two_left.mul_dvd_of_dvd_of_dvd hqeven hsupplies
  have hmax : p < q := by
    have := Nat.le_of_dvd (by omega : 0 < 1 + q) hdiv
    have := hp.two_le
    omega
  have hqm : q ∈ m.primeFactors := by
    by_contra hnot
    exact (not_le_of_gt hmax)
      (Finset.le_max' _ _ (Finset.mem_sdiff.mpr ⟨hqn, hnot⟩))
  have hqe := same_exponent_of_mem hn.2.ne' hm.2.ne' hrep hqn hqm hq2
  exact transfer hqm (by simpa only [← hqe, hsimple, pow_one] using hsupplies)

private theorem primeFactors_subset_of_same_core {n m : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (hm : Erdos1052.IsUnitaryPerfect m)
    (h2 : n.factorization 2 = m.factorization 2)
    (hrep : ∀ p, p.Prime → p ≠ 2 →
      (2 ≤ n.factorization p ∨ 2 ≤ m.factorization p) → n.factorization p = m.factorization p) :
    n.primeFactors ⊆ m.primeFactors := by
  refine primeFactors_subset_of_seed_dvd hn hm ?_ (by rw [h2]) hrep
  intro h2n
  have hpos := Nat.prime_two.factorization_pos_of_dvd hn.2.ne' (Nat.dvd_of_mem_primeFactors h2n)
  have h2m := (Nat.prime_two.dvd_iff_one_le_factorization hm.2.ne').mpr (by omega)
  exact Nat.mem_primeFactors.mpr ⟨Nat.prime_two, h2m, hm.2.ne'⟩

/-- With the repeated odd prime powers fixed, all old prime factors are retained when the
exponent of 2 is multiplied by an odd number. -/
theorem primeFactors_subset_of_odd_exponent_multiple {n m k : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (hm : Erdos1052.IsUnitaryPerfect m)
    (hk : Odd k) (hexp : m.factorization 2 = n.factorization 2 * k)
    (hrep : ∀ p, p.Prime → p ≠ 2 →
      (2 ≤ n.factorization p ∨ 2 ≤ m.factorization p) → n.factorization p = m.factorization p) :
    n.primeFactors ⊆ m.primeFactors := by
  refine primeFactors_subset_of_seed_dvd hn hm ?_ ?_ hrep
  · intro h2n
    have hpos := Nat.prime_two.factorization_pos_of_dvd hn.2.ne' (Nat.dvd_of_mem_primeFactors h2n)
    have hprod : 0 < n.factorization 2 * k := Nat.mul_pos hpos hk.pos
    exact Nat.mem_primeFactors.mpr
      ⟨Nat.prime_two, (Nat.prime_two.dvd_iff_one_le_factorization hm.2.ne').mpr (by omega), hm.2.ne'⟩
  · simpa only [hexp, pow_mul, one_pow] using hk.nat_add_dvd_pow_add_pow 1 (2 ^ n.factorization 2)

/-- The factors of exponent one are forced by the binary component and the repeated odd
prime powers. -/
theorem eq_of_same_repeated_core {n m : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (hm : Erdos1052.IsUnitaryPerfect m)
    (h2 : n.factorization 2 = m.factorization 2)
    (hrep : ∀ p, p.Prime → p ≠ 2 →
      (2 ≤ n.factorization p ∨ 2 ≤ m.factorization p) → n.factorization p = m.factorization p) :
    n = m := by
  have hnm := primeFactors_subset_of_same_core hn hm h2 hrep
  have hmn := primeFactors_subset_of_same_core hm hn h2.symm
    (fun p hp hp2 h => (hrep p hp hp2 h.symm).symm)
  apply Nat.eq_of_factorization_eq hn.2.ne' hm.2.ne'
  intro p
  by_cases hpt : p = 2
  · simpa only [hpt] using h2
  by_cases hpn : p ∈ n.primeFactors
  · exact same_exponent_of_mem hn.2.ne' hm.2.ne' hrep hpn (hnm hpn) hpt
  have hpm : p ∉ m.primeFactors := fun h => hpn (hmn h)
  rw [Finsupp.notMem_support_iff.mp (Nat.support_factorization n ▸ hpn),
    Finsupp.notMem_support_iff.mp (Nat.support_factorization m ▸ hpm)]

/-- The binary exponent and the odd factors of exponent at least two. -/
def coreSignature (n : ℕ) : ℕ × (ℕ →₀ ℕ) :=
  (n.factorization 2, n.factorization.filter fun p => p ≠ 2 ∧ 2 ≤ n.factorization p)

theorem coreSignature_injOn : Set.InjOn coreSignature {n | Erdos1052.IsUnitaryPerfect n} := by
  intro n hn m hm h
  have hfirst := congrArg (fun s : ℕ × (ℕ →₀ ℕ) => s.1) h
  refine eq_of_same_repeated_core hn hm hfirst fun p _ hp2 hrep => ?_
  have hcoeff := congrArg (fun s : ℕ × (ℕ →₀ ℕ) => s.2 p) h
  change (n.factorization.filter fun q => q ≠ 2 ∧ 2 ≤ n.factorization q) p =
    (m.factorization.filter fun q => q ≠ 2 ∧ 2 ≤ m.factorization q) p at hcoeff
  simp only [Finsupp.filter_apply] at hcoeff
  split at hcoeff <;> split at hcoeff <;> omega

theorem finite_iff_finite_core_signatures :
    {n | Erdos1052.IsUnitaryPerfect n}.Finite ↔
      (coreSignature '' {n | Erdos1052.IsUnitaryPerfect n}).Finite :=
  (Set.finite_image_iff coreSignature_injOn).symm

end OMA.Erdos1052CoreUniqueness

#print axioms OMA.Erdos1052CoreUniqueness.eq_of_same_repeated_core
#print axioms OMA.Erdos1052CoreUniqueness.finite_iff_finite_core_signatures
#print axioms OMA.Erdos1052CoreUniqueness.primeFactors_subset_of_odd_exponent_multiple
