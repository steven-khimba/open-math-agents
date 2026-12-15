import FormalConjectures.ErdosProblems.«1052»

/-!
# Valuation bookkeeping for the squarefree completion test

The arithmetic balance used by the R2 reduction determines the
multiplicity of each prime outside the fixed part of a candidate.
-/

namespace CompletionForest

theorem squarefree_product_factorization {S : Finset ℕ}
    (hprime : ∀ q ∈ S, q.Prime) (p : ℕ) :
    (∏ q ∈ S, q).factorization p = if p ∈ S then 1 else 0 := by
  rw [Nat.factorization_prod (fun q hq => (hprime q hq).ne_zero),
    Finsupp.finsetSum_apply]
  rw [Finset.sum_congr rfl (fun q hq => by
    rw [(hprime q hq).factorization, Finsupp.single_apply])]
  exact Finset.sum_ite_eq' S p (fun _ => 1)

/-- The valuation budget attached to the squarefree completion test in R2.H2. -/
theorem completion_budget {b u : ℕ} {S : Finset ℕ}
    (hb : b ≠ 0) (hprime : ∀ q ∈ S, q.Prime)
    (hbalance : u * (∏ q ∈ S, (1 + q)) = (2 * b) * ∏ q ∈ S, q) (p : ℕ) :
    (u * (∏ q ∈ S, (1 + q))).factorization p =
      (2 * b).factorization p + if p ∈ S then 1 else 0 := by
  have hprod : ∏ q ∈ S, q ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun q hq => (hprime q hq).ne_zero
  rw [hbalance, Nat.factorization_mul (Nat.mul_ne_zero (by decide) hb) hprod,
    Finsupp.add_apply, squarefree_product_factorization hprime]

theorem simple_prime_forced {b u p : ℕ} {S : Finset ℕ}
    (hb : b ≠ 0) (hp : p.Prime) (houtside : ¬ p ∣ 2 * b)
    (hprime : ∀ q ∈ S, q.Prime)
    (hbalance : u * (∏ q ∈ S, (1 + q)) = (2 * b) * ∏ q ∈ S, q)
    (hdemand : p ∣ u * ∏ q ∈ S, (1 + q)) :
    p ∈ S := by
  have hprod : ∏ q ∈ S, q ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun q hq => (hprime q hq).ne_zero
  have hpos : u * (∏ q ∈ S, (1 + q)) ≠ 0 := by
    rw [hbalance]
    exact Nat.mul_ne_zero (Nat.mul_ne_zero (by decide) hb) hprod
  have hvaluation := hp.factorization_pos_of_dvd hpos hdemand
  rw [completion_budget hb hprime hbalance,
    Nat.factorization_eq_zero_of_not_dvd houtside, zero_add] at hvaluation
  by_contra h
  simp [h] at hvaluation

theorem simple_prime_collision {b u p : ℕ} {S : Finset ℕ}
    (hb : b ≠ 0) (hp : p.Prime) (houtside : ¬ p ∣ 2 * b)
    (hprime : ∀ q ∈ S, q.Prime)
    (hbalance : u * (∏ q ∈ S, (1 + q)) = (2 * b) * ∏ q ∈ S, q) :
    ¬ p ^ 2 ∣ u * ∏ q ∈ S, (1 + q) := by
  intro hdemand
  have hprod : ∏ q ∈ S, q ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr fun q hq => (hprime q hq).ne_zero
  have hpos : u * (∏ q ∈ S, (1 + q)) ≠ 0 := by
    rw [hbalance]
    exact Nat.mul_ne_zero (Nat.mul_ne_zero (by decide) hb) hprod
  have hvaluation := (Nat.factorization_le_iff_dvd (pow_ne_zero _ hp.ne_zero) hpos).mpr hdemand p
  rw [hp.factorization_pow, Finsupp.single_eq_same, completion_budget hb hprime hbalance,
    Nat.factorization_eq_zero_of_not_dvd houtside, zero_add] at hvaluation
  split_ifs at hvaluation <;> omega

theorem simple_prime_has_supplier {b u p : ℕ} {S : Finset ℕ}
    (hprime : ∀ q ∈ S, q.Prime) (hp : p ∈ S)
    (hbalance : u * (∏ q ∈ S, (1 + q)) = (2 * b) * ∏ q ∈ S, q) :
    p ∣ u ∨ ∃ q ∈ S, p ∣ q + 1 := by
  have hP := (hprime p hp).prime
  have hproduct : p ∣ ∏ q ∈ S, q :=
    (hP.dvd_finsetProd_iff (fun q : ℕ => q)).mpr ⟨p, hp, dvd_rfl⟩
  have hdemand : p ∣ u * ∏ q ∈ S, (1 + q) := by
    rw [hbalance]
    exact dvd_mul_of_dvd_right hproduct _
  rcases hP.dvd_or_dvd hdemand with hu | hs
  · exact Or.inl hu
  · obtain ⟨q, hq, hd⟩ := (hP.dvd_finsetProd_iff (fun q : ℕ => 1 + q)).mp hs
    exact Or.inr ⟨q, hq, by simpa [Nat.add_comm] using hd⟩

/-- Odd primes outside the fixed part reached by successive factorisations. -/
inductive SeedClosure (b u : ℕ) : ℕ → Prop
  | seed {p : ℕ} : p.Prime → (¬ p ∣ 2 * b) → p ∣ u → SeedClosure b u p
  | next {p q : ℕ} :
      SeedClosure b u q → p.Prime → (¬ p ∣ 2 * b) → p ∣ q + 1 → SeedClosure b u p

theorem supplier_lt {p q : ℕ} (hp : 3 ≤ p) (hpodd : Odd p) (hqodd : Odd q)
    (hd : p ∣ q + 1) :
    p < q := by
  obtain ⟨k, hk⟩ := hd
  by_contra! h
  have hk1 : k = 1 := by
    by_contra hk1
    rcases Nat.eq_zero_or_pos k with rfl | hkpos
    · simp at hk
    · have htwo : 2 ≤ k := by omega
      have hbound := Nat.mul_le_mul_left p htwo
      omega
  have heq : p = q + 1 := by simpa [hk1] using hk.symm
  obtain ⟨i, hi⟩ := hpodd
  obtain ⟨j, hj⟩ := hqodd
  omega

theorem mem_iff_seedClosure {b u p : ℕ} {S : Finset ℕ}
    (hb : b ≠ 0) (hS : ∀ q ∈ S, q.Prime ∧ ¬ q ∣ 2 * b)
    (hbalance : u * (∏ q ∈ S, (1 + q)) = (2 * b) * ∏ q ∈ S, q) :
    p ∈ S ↔ SeedClosure b u p := by
  classical
  have hprime : ∀ q ∈ S, q.Prime := fun q hq => (hS q hq).1
  have hne2 : ∀ q ∈ S, q ≠ 2 := by
    rintro q hq rfl
    exact (hS 2 hq).2 (dvd_mul_right 2 b)
  have hall : ∀ q ∈ S, SeedClosure b u q := by
    by_contra! h
    let T := S.filter fun q => ¬ SeedClosure b u q
    obtain ⟨q, hq, hmiss⟩ := h
    have hT : T.Nonempty := ⟨q, Finset.mem_filter.mpr ⟨hq, hmiss⟩⟩
    let r := T.max' hT
    have hrT : r ∈ T := Finset.max'_mem T hT
    have ⟨hr, hrmiss⟩ := Finset.mem_filter.mp hrT
    obtain ⟨hrprime, hrout⟩ := hS r hr
    rcases simple_prime_has_supplier hprime hr hbalance with hseed | ⟨q, hq, hdiv⟩
    · exact hrmiss (.seed hrprime hrout hseed)
    · have hlt : r < q := supplier_lt
        (by have := hrprime.two_le; have := hne2 r hr; omega)
        (hrprime.odd_of_ne_two (hne2 r hr))
        ((hprime q hq).odd_of_ne_two (hne2 q hq)) hdiv
      by_cases hreach : SeedClosure b u q
      · exact hrmiss (.next hreach hrprime hrout hdiv)
      · exact (not_lt_of_ge (Finset.le_max' T q (Finset.mem_filter.mpr ⟨hq, hreach⟩))) hlt
  refine ⟨hall p, fun h => ?_⟩
  induction h with
  | seed hp hout hu =>
      exact simple_prime_forced hb hp hout hprime hbalance (dvd_mul_of_dvd_left hu _)
  | @next p q _ hp hout hd hq =>
      have hdiv : p ∣ 1 + q := by simpa [Nat.add_comm] using hd
      have hprod : p ∣ ∏ r ∈ S, (1 + r) :=
        (hp.prime.dvd_finsetProd_iff (fun r : ℕ => 1 + r)).mpr ⟨q, hq, hdiv⟩
      exact simple_prime_forced hb hp hout hprime hbalance (dvd_mul_of_dvd_right hprod _)

/-- A collision between two reached rows excludes every completion of this seed. -/
theorem no_completion_of_reached_collision {b u p q r : ℕ} {S : Finset ℕ}
    (hb : b ≠ 0) (hS : ∀ s ∈ S, s.Prime ∧ ¬ s ∣ 2 * b)
    (hp : p.Prime) (hout : ¬ p ∣ 2 * b) (hqr : q ≠ r)
    (hq : SeedClosure b u q) (hr : SeedClosure b u r)
    (hpq : p ∣ q + 1) (hpr : p ∣ r + 1) :
    u * (∏ s ∈ S, (1 + s)) ≠ (2 * b) * ∏ s ∈ S, s := by
  intro hbalance
  classical
  have hqS := (mem_iff_seedClosure hb hS hbalance).mpr hq
  have hrS := (mem_iff_seedClosure hb hS hbalance).mpr hr
  have hr' : r ∈ S.erase q := Finset.mem_erase.mpr ⟨hqr.symm, hrS⟩
  have hdiv : p ^ 2 ∣ ∏ s ∈ S, (1 + s) := by
    rw [← Finset.mul_prod_erase S (fun s => 1 + s) hqS,
      ← Finset.mul_prod_erase (S.erase q) (fun s => 1 + s) hr', ← mul_assoc, pow_two]
    exact dvd_mul_of_dvd_left
      (Nat.mul_dvd_mul (by simpa [Nat.add_comm] using hpq)
        (by simpa [Nat.add_comm] using hpr)) _
  exact simple_prime_collision hb hp hout (fun s hs => (hS s hs).1) hbalance
    (dvd_mul_of_dvd_right hdiv _)

#print axioms completion_budget
#print axioms simple_prime_forced
#print axioms simple_prime_collision
#print axioms simple_prime_has_supplier
#print axioms mem_iff_seedClosure
#print axioms no_completion_of_reached_collision

end CompletionForest
