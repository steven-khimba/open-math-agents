import ProductSizeBound
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Data.Set.Finite.Lattice

namespace Erdos1052

open Finset

/-- The generic rational-product bound applied to the components of a
candidate in the fixed-odd-core balance. -/
theorem exponent_lt_of_forest_card {a c M : ℕ} (ha : 1 ≤ a) (hc : Odd c)
    {S : Finset ℕ} (hS : ∀ p ∈ S, p.Prime ∧ ¬ p ∣ 2^a*c)
    (hcard : S.card ≤ M)
    (hbal : (2^a+1)*(c+1)*(∏ p ∈ S, (p+1)) =
      2*(2^a*c)*(∏ p ∈ S, p)) :
    a < (2*(M+2))^(2^(M+2)-1) := by
  let T := insert (2^a) (insert c S)
  have hcS : c ∉ S := fun h => (hS c h).2 (dvd_mul_left c (2^a))
  have h2S : 2^a ∉ S := fun h => (hS _ h).2 (dvd_mul_right (2^a) c)
  have h2c : 2^a ≠ c := by
    intro h
    have d : 2 ∣ c := h ▸ dvd_pow_self 2 (by omega : a ≠ 0)
    exact (Nat.not_even_iff_odd.mpr hc) (even_iff_two_dvd.mpr d)
  have h2T : 2^a ∉ insert c S := by simpa [mem_insert, h2c] using h2S
  have htcard : T.card = S.card+2 := by
    simp [T, card_insert_of_notMem h2T, card_insert_of_notMem hcS]
  have htp : ∀ x ∈ T, 0 < x := by
    intro x hx
    simp only [T, mem_insert] at hx
    rcases hx with rfl|rfl|hs
    · positivity
    · exact hc.pos
    · exact (hS x hs).1.pos
  have htprod : (∏ x ∈ T, x) = 2^a*c*(∏ p ∈ S, p) := by
    simp [T, prod_insert h2T, prod_insert hcS, mul_assoc]
  have htplus : (∏ x ∈ T, (x+1)) = (2^a+1)*(c+1)*(∏ p ∈ S, (p+1)) := by
    simp [T, prod_insert h2T, prod_insert hcS, mul_assoc]
  have h := BlankenshipProductBound.product_bound T htp (by
    rw [htprod, htplus, hbal]
    ac_rfl)
  have hle : 2^a ≤ (∏ x ∈ T, x) := by
    have hpos : 1 ≤ c * ∏ p ∈ S, p :=
      Nat.one_le_of_lt (Nat.mul_pos hc.pos (Finset.prod_pos fun p hp => (hS p hp).1.pos))
    rw [htprod, mul_assoc]
    simpa using Nat.mul_le_mul_left (2^a) hpos
  have htM : T.card ≤ M+2 := by omega
  calc
    a < 2^a := Nat.lt_two_pow_self
    _ ≤ (∏ x ∈ T, x) := hle
    _ ≤ (2*T.card)^(2^T.card-1) := h
    _ ≤ (2*(M+2))^(2^T.card-1) := Nat.pow_le_pow_left (by omega) _
    _ ≤ (2*(M+2))^(2^(M+2)-1) := Nat.pow_le_pow_right (by positivity)
      (Nat.sub_le_sub_right (Nat.pow_le_pow_right (by decide) htM) 1)

/-- The fixed-core balance has finitely many exponents if its ordinary-prime
forest has uniformly bounded cardinality. -/
theorem finite_forest_exponents_of_card (c M : ℕ) (hc : Odd c) :
    {a : ℕ | 1 ≤ a ∧ ∃ S : Finset ℕ, S.card ≤ M ∧
        (∀ p ∈ S, p.Prime ∧ ¬ p ∣ 2^a*c) ∧
        (2^a+1)*(c+1)*(∏ p ∈ S, (p+1)) =
          2*(2^a*c)*(∏ p ∈ S, p)}.Finite := by
  apply (Set.finite_lt_nat ((2*(M+2))^(2^(M+2)-1))).subset
  rintro a ⟨ha, S, hcard, hS, hbal⟩
  exact exponent_lt_of_forest_card ha hc hS hcard hbal


/-- Rewrite the component product in the exact one-prime-factor H2 statement. -/
theorem one_odd_prime_component_product {a c : ℕ} (ha : a ≠ 0) (hc : Odd c)
    (hc1 : c.primeFactors.card = 1) :
    (∏ q ∈ (2^a*c).primeFactors, (1+q^(2^a*c).factorization q)) =
      (2^a+1)*(c+1) := by
  obtain ⟨q, hq⟩ := Finset.card_eq_one.mp hc1
  have hc0 : c ≠ 0 := hc.pos.ne'
  have h2a : (2 : ℕ)^a ≠ 0 := pow_ne_zero _ two_ne_zero
  have hdiv : ¬2 ∣ c := fun hd => (Nat.not_even_iff_odd.mpr hc) (even_iff_two_dvd.mpr hd)
  have hqmem : q ∈ c.primeFactors := by simp [hq]
  have hqne : q ≠ 2 := fun hh => hdiv (hh ▸ Nat.dvd_of_mem_primeFactors hqmem)
  have hqpow := Nat.prod_factorization_pow_eq_self hc0
  rw [Nat.prod_factorization_eq_prod_primeFactors, hq, Finset.prod_singleton] at hqpow
  have hpf : (2^a*c).primeFactors = insert 2 ({q} : Finset ℕ) := by
    rw [Nat.primeFactors_mul h2a hc0, Nat.primeFactors_prime_pow ha Nat.prime_two, hq]
    simp
  have hf2 : (2^a*c).factorization 2 = a := by
    rw [Nat.factorization_mul h2a hc0, Nat.Prime.factorization_pow Nat.prime_two,
      Finsupp.add_apply, Finsupp.single_eq_same,
      Nat.factorization_eq_zero_of_not_dvd hdiv, add_zero]
  have hfq : (2^a*c).factorization q = c.factorization q := by
    rw [Nat.factorization_mul h2a hc0, Nat.Prime.factorization_pow Nat.prime_two,
      Finsupp.add_apply, Finsupp.single_eq_of_ne hqne, zero_add]
  rw [hpf, Finset.prod_insert (by simpa [eq_comm] using hqne), Finset.prod_singleton,
    hf2, hfq, hqpow]
  simp [Nat.add_comm 1]

/-- The witness form of H2 admits only finitely many exponents once its
simple-prime count is bounded uniformly in the exponent. -/
theorem exact_core_exponents_finite_of_uniform_count {c : ℕ} (hc : Odd c)
    (hc1 : c.primeFactors.card = 1)
    (hcount : ∃ M : ℕ, ∀ {a : ℕ}, 5 ≤ a → ∀ {S : Finset ℕ}, 4 ≤ S.card →
      let b := 2^a*c
      let u := ∏ q ∈ b.primeFactors, (1+q^b.factorization q)
      S ⊆ Finset.Icc 3 u → (∀ p ∈ S, p.Prime ∧ ¬ p ∣ b) →
      u*(∏ p ∈ S, (1+p)) = (2*b)*∏ p ∈ S, p → S.card ≤ M) :
    {a : ℕ | let b := 2^a*c
             let u := ∏ q ∈ b.primeFactors, (1+q^b.factorization q)
             5 ≤ a ∧ ∃ S : Finset ℕ, 4 ≤ S.card ∧ S ⊆ Finset.Icc 3 u ∧
               (∀ p ∈ S, p.Prime ∧ ¬ p ∣ b) ∧
               u*(∏ p ∈ S, (1+p)) = (2*b)*∏ p ∈ S, p}.Finite := by
  obtain ⟨M, hM⟩ := hcount
  apply (finite_forest_exponents_of_card c M hc).subset
  intro a ha
  obtain ⟨ha5, S, hcard, hsub, hS, hbal⟩ := ha
  refine ⟨by omega, S, hM ha5 hcard hsub hS hbal, hS, ?_⟩
  have he := one_odd_prime_component_product (a := a) (by omega) hc hc1
  rw [he] at hbal
  simpa only [Nat.add_comm 1] using hbal

end Erdos1052

#print axioms Erdos1052.exact_core_exponents_finite_of_uniform_count
