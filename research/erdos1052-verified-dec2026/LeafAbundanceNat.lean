import Mathlib
import FormalConjectures.ErdosProblems.«1052»

/-!
# The frontier leaf's abundance hypothesis is automatic

The leaf `...R1.H2.R3.H2.R1.H3.R1.H2.R2.H4` assumes
`prod_{simple odd p} (p+1) < 2 * prod_{simple odd p} p`, i.e.
`prod_{simple odd p} (1 + 1/p) < 2`.  This file proves the rational version
from the exact unitary product identity: the product over *all* odd prime
factors equals `2*2^a/(2^a+1) < 2`, and every omitted factor
`1 + 1/p^{e_p}` is at least 1.  So that auxiliary hypothesis of the leaf is
always satisfied; only the uniform bound on `padicValNat 2 n` is genuinely
open.

Credit: `Erdos1052Abundance.unitary_odd_reciprocal_product` from
`ReciprocalProduct.lean` (copied helper library via the LTS Wiki).
-/

open scoped BigOperators

namespace OMA.BoundedPrimeComponents

theorem upn1052_sum_all (n : ℕ) (hn : 0 < n) :
    ∑ d ∈ n.divisors.filter (fun d => d.Coprime (n / d)), d
      = (∑ i ∈ Erdos1052.properUnitaryDivisors n, i) + n := by
  have hset : n.divisors.filter (fun d => d.Coprime (n / d))
      = insert n (Erdos1052.properUnitaryDivisors n) := by
    ext d
    simp only [Finset.mem_filter, Nat.mem_divisors, Finset.mem_insert,
      Erdos1052.properUnitaryDivisors, Finset.mem_Ico]
    constructor
    · rintro ⟨⟨hd, -⟩, hc⟩
      rcases (Nat.le_of_dvd hn hd).lt_or_eq with h | h
      · right; exact ⟨⟨Nat.pos_of_dvd_of_pos hd hn, h⟩, hd, hc⟩
      · left; exact h
    · rintro (rfl | ⟨⟨_, _⟩, hd, hc⟩)
      · refine ⟨⟨dvd_rfl, hn.ne'⟩, ?_⟩
        rw [Nat.div_self hn]; exact Nat.coprime_one_right _
      · exact ⟨⟨hd, hn.ne'⟩, hc⟩
  rw [hset, Finset.sum_insert, add_comm]
  simp [Erdos1052.properUnitaryDivisors]

theorem upn1052_prod_ne_zero (n : ℕ) (T : Finset ℕ) (hT : T ⊆ n.primeFactors) :
    (∏ p ∈ T, p ^ n.factorization p) ≠ 0 :=
  Finset.prod_ne_zero_iff.2 fun _ hp =>
    pow_ne_zero _ (Nat.mem_primeFactors.1 (hT hp)).1.ne_zero

theorem upn1052_sub_mem (n : ℕ) (hn : 0 < n) (T : Finset ℕ) (hT : T ⊆ n.primeFactors) :
    (∏ p ∈ T, p ^ n.factorization p) ∈ n.divisors.filter (fun d => d.Coprime (n / d)) := by
  have hn' : (∏ p ∈ n.primeFactors \ T, p ^ n.factorization p)
      * (∏ p ∈ T, p ^ n.factorization p) = n := by
    rw [Finset.prod_sdiff hT]
    exact (Nat.prod_primeFactors_pow_factorization hn.ne').symm
  have hd0 : 0 < ∏ p ∈ T, p ^ n.factorization p :=
    Nat.pos_of_ne_zero (upn1052_prod_ne_zero n T hT)
  have hdiv : n / (∏ p ∈ T, p ^ n.factorization p)
      = ∏ p ∈ n.primeFactors \ T, p ^ n.factorization p := by
    exact Nat.div_eq_of_eq_mul_left hd0 hn'.symm
  simp only [Finset.mem_filter, Nat.mem_divisors]
  refine ⟨⟨Dvd.intro_left _ hn', hn.ne'⟩, ?_⟩
  rw [hdiv]
  apply Nat.Coprime.prod_left
  intro p hp
  apply Nat.Coprime.prod_right
  intro q hq
  rw [Finset.mem_sdiff] at hq
  have hpP := (Nat.mem_primeFactors.1 (hT hp)).1
  have hqP := (Nat.mem_primeFactors.1 hq.1).1
  apply Nat.Coprime.pow
  rw [Nat.coprime_primes hpP hqP]
  rintro rfl
  exact hq.2 hp

theorem upn1052_fact_ne (n p : ℕ) (hp : p ∈ n.primeFactors) : n.factorization p ≠ 0 := by
  have h := Nat.mem_primeFactors.1 hp
  exact (Nat.Prime.factorization_pos_of_dvd h.1 h.2.2 h.2.1).ne'

theorem upn1052_pf_prod (n : ℕ) (T : Finset ℕ) (hT : T ⊆ n.primeFactors) :
    (∏ p ∈ T, p ^ n.factorization p).primeFactors = T := by
  ext p
  rw [Nat.mem_primeFactors]
  constructor
  · rintro ⟨hp, hdvd, -⟩
    obtain ⟨q, hq, hpq⟩ := (Prime.dvd_finsetProd_iff hp.prime _).1 hdvd
    have hqP := (Nat.mem_primeFactors.1 (hT hq)).1
    rw [(Nat.prime_dvd_prime_iff_eq hp hqP).1 (hp.dvd_of_dvd_pow hpq)]
    exact hq
  · intro hp
    have hpP := Nat.mem_primeFactors.1 (hT hp)
    refine ⟨hpP.1, ?_, upn1052_prod_ne_zero n T hT⟩
    exact dvd_trans (dvd_pow_self p (upn1052_fact_ne n p (hT hp)))
      (Finset.dvd_prod_of_mem _ hp)

theorem upn1052_right_inv (n : ℕ) (hn : 0 < n) (d : ℕ)
    (hd : d ∈ n.divisors.filter (fun d => d.Coprime (n / d))) :
    ∏ p ∈ d.primeFactors, p ^ n.factorization p = d := by
  simp only [Finset.mem_filter, Nat.mem_divisors] at hd
  obtain ⟨⟨hd, -⟩, hc⟩ := hd
  have hd0 : d ≠ 0 := ne_zero_of_dvd_ne_zero hn.ne' hd
  have hq0 : n / d ≠ 0 := (Nat.div_pos (Nat.le_of_dvd hn hd) (Nat.pos_of_ne_zero hd0)).ne'
  conv_rhs => rw [Nat.prod_primeFactors_pow_factorization hd0]
  apply Finset.prod_congr rfl
  intro p hp
  have hp' := Nat.mem_primeFactors.1 hp
  have hnd : n = d * (n / d) := (Nat.mul_div_cancel' hd).symm
  have hz : (n / d).factorization p = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro h
    have := Nat.dvd_gcd hp'.2.1 h
    rw [Nat.Coprime.gcd_eq_one hc] at this
    exact hp'.1.not_dvd_one this
  have h2 : n.factorization p = d.factorization p := by
    conv_lhs => rw [hnd]
    rw [Nat.factorization_mul hd0 hq0, Finsupp.add_apply, hz, add_zero]
  rw [h2]

theorem upn1052_sum_eq_prod (n : ℕ) (hn : 0 < n) :
    ∑ d ∈ n.divisors.filter (fun d => d.Coprime (n / d)), d
      = ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
  rw [Finset.prod_one_add]
  symm
  apply Finset.sum_nbij' (fun T => ∏ p ∈ T, p ^ n.factorization p) (fun d => d.primeFactors)
  · intro T hT
    rw [Finset.mem_powerset] at hT
    exact upn1052_sub_mem n hn T hT
  · intro d hd
    simp only [Finset.mem_filter, Nat.mem_divisors] at hd
    rw [Finset.mem_powerset]
    exact Nat.primeFactors_mono hd.1.1 hn.ne'
  · intro T hT
    rw [Finset.mem_powerset] at hT
    exact upn1052_pf_prod n T hT
  · intro d hd
    exact upn1052_right_inv n hn d hd
  · intro T _
    rfl

theorem upn1052_formula (n : ℕ) (h : Erdos1052.IsUnitaryPerfect n) :
    ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n := by
  rw [← upn1052_sum_eq_prod n h.2, upn1052_sum_all n h.2, h.1]
  ring

/-- If each factor is at least m + 1, the product of the successors differs
from the product of the factors by a controlled multiplicative amount. -/
private theorem tail_product (T : Finset ℕ) (x : ℕ → ℕ) (m : ℕ)
    (least : ∀ i ∈ T, m + 1 ≤ x i) :
    (m + 1) * (∏ i ∈ T, (x i + 1)) ≤ (m + 2 ^ T.card) * (∏ i ∈ T, x i) := by
  induction T using Finset.induction_on with
  | empty => simp
  | @insert i T hi ih =>
    have h := ih fun j hj => least j (Finset.mem_insert_of_mem hj)
    have hm := Nat.le_mul_of_pos_right m (by positivity : 0 < 2 ^ T.card)
    have hx := Nat.mul_le_mul_left (2 ^ T.card) (least i (Finset.mem_insert_self ..))
    have step : (m + 2 ^ T.card) * (x i + 1) ≤ (m + 2 ^ (T.card + 1)) * x i := by
      rw [pow_succ]
      nlinarith only [hm, hx]
    rw [Finset.prod_insert hi, Finset.prod_insert hi, Finset.card_insert_of_notMem hi]
    calc
      _ = ((m + 1) * ∏ j ∈ T, (x j + 1)) * (x i + 1) := by ring
      _ ≤ ((m + 2 ^ T.card) * ∏ j ∈ T, x j) * (x i + 1) := Nat.mul_le_mul_right _ h
      _ = ((m + 2 ^ T.card) * (x i + 1)) * ∏ j ∈ T, x j := by ring
      _ ≤ _ := by simpa only [Nat.mul_assoc] using Nat.mul_le_mul_right (∏ j ∈ T, x j) step

/-- After removing a smallest component q, the new numerator is a * (q + 1).
Scaling both numerators by C makes the new one at most the square of the old one. -/
private theorem product_bound (T : Finset ℕ) (x : ℕ → ℕ) (a b C : ℕ)
    (ha : 0 < a) (hc : 2 ^ T.card ≤ C) (pos : ∀ i ∈ T, 0 < x i)
    (balance : a * (∏ i ∈ T, (x i + 1)) = b * (∏ i ∈ T, x i)) :
    b * (∏ i ∈ T, x i) * C ≤ (a * C) ^ (2 ^ T.card) := by
  induction T using Finset.strongInductionOn generalizing a b with
  | _ T ih =>
    rcases T.eq_empty_or_nonempty with rfl | hT
    · simp_all
    obtain ⟨s, hs, least⟩ := T.exists_min_image x hT
    obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (pos s hs).ne'
    let P := ∏ i ∈ T, x i
    let Q := ∏ i ∈ T, (x i + 1)
    change a * Q = b * P at balance
    have gap : a < b := by
      have h := Nat.mul_lt_mul_of_pos_left
        (Finset.prod_lt_prod_of_nonempty pos (fun i _ => Nat.lt_succ_self (x i)) hT) ha
      change a * P < a * Q at h
      rw [balance] at h
      exact lt_of_not_ge fun hba => (not_lt_of_ge (Nat.mul_le_mul_right P hba)) h
    have tail : (m + 1) * Q ≤ (m + 2 ^ T.card) * P :=
      tail_product T x m fun i hi => by simpa only [hm] using least i hi
    have ratio : (m + 1) * b ≤ a * (m + 2 ^ T.card) :=
      (Nat.mul_le_mul_right_iff (Finset.prod_pos pos)).mp (calc
        ((m + 1) * b) * P = (m + 1) * (b * P) := by ring
        _ = a * ((m + 1) * Q) := by rw [← balance]; ring
        _ ≤ a * ((m + 2 ^ T.card) * P) := Nat.mul_le_mul_left _ tail
        _ = _ := by ring)
    have small : x s + 1 ≤ a * C := by
      have h := Nat.mul_le_mul_left (m + 1) (show a + 1 ≤ b from gap)
      rw [hm]
      exact (show m + 1 + 1 ≤ a * 2 ^ T.card by nlinarith only [ratio, h, ha]).trans
        (Nat.mul_le_mul_left _ hc)
    have split : (a * (x s + 1)) * (∏ j ∈ T.erase s, (x j + 1)) =
        (b * x s) * (∏ j ∈ T.erase s, x j) := by
      rw [Nat.mul_assoc, Nat.mul_assoc, Finset.mul_prod_erase T (fun j => x j + 1) hs,
        Finset.mul_prod_erase T x hs]
      exact balance
    have rem := ih (T.erase s) (Finset.erase_ssubset hs) (a * (x s + 1)) (b * x s)
      (by positivity) ((Nat.pow_le_pow_right (by decide) (Finset.card_le_card (Finset.erase_subset s T))).trans hc)
      (fun j hj => pos j (Finset.mem_of_mem_erase hj)) split
    have square : a * (x s + 1) * C ≤ (a * C) ^ 2 := by
      simpa only [pow_two, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using
        Nat.mul_le_mul_left (a * C) small
    calc
      _ = (b * x s) * (∏ j ∈ T.erase s, x j) * C := by
        rw [Nat.mul_assoc b (x s), Finset.mul_prod_erase T x hs]
      _ ≤ _ := rem
      _ ≤ ((a * C) ^ 2) ^ (2 ^ (T.erase s).card) := Nat.pow_le_pow_left square _
      _ = _ := by rw [← pow_mul, ← Finset.card_erase_add_one hs, pow_succ' 2]

theorem valuation_bound (K n : ℕ) (h : Erdos1052.IsUnitaryPerfect n)
    (card : n.primeFactors.card ≤ K) : padicValNat 2 n ≤ (2 ^ K) ^ (2 ^ K) := by
  let x (p : ℕ) := p ^ n.factorization p
  have pos (p : ℕ) (hp : p ∈ n.primeFactors) : 0 < x p :=
    pow_pos (Nat.prime_of_mem_primeFactors hp).pos _
  have form := upn1052_formula n h
  have hc := Nat.pow_le_pow_right (by decide : 0 < 2) card
  have eqn : 1 * (∏ p ∈ n.primeFactors, (x p + 1)) = 2 * (∏ p ∈ n.primeFactors, x p) := by
    simpa only [one_mul, x, Nat.add_comm _ 1, ← Nat.prod_primeFactors_pow_factorization h.2.ne'] using form
  have bound := product_bound n.primeFactors x 1 2 (2 ^ K) (by decide) hc pos eqn
  rw [one_mul, ← Nat.prod_primeFactors_pow_factorization h.2.ne'] at bound
  calc
    padicValNat 2 n ≤ n := Nat.padicValNat_le_self n
    _ ≤ 2 * n * 2 ^ K := by
      have := Nat.le_mul_of_pos_right (2 * n) (by positivity : 0 < 2 ^ K)
      omega
    _ ≤ _ := bound.trans (Nat.pow_le_pow_right (by positivity) hc)

end OMA.BoundedPrimeComponents

namespace Erdos1052Abundance

/-- The unitary abundancy identity in rational form. -/
theorem unitary_reciprocal_product (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n) :
    ∏ p ∈ n.primeFactors, (1 + (((p ^ n.factorization p : ℕ) : ℚ))⁻¹) = 2 := by
  let X : ℕ → ℚ := fun p => (p ^ n.factorization p : ℕ)
  have hn0 : n ≠ 0 := hn.2.ne'
  have hprod_nat : n = ∏ p ∈ n.primeFactors, p ^ n.factorization p :=
    Nat.prod_primeFactors_pow_factorization hn0
  have hXne : ∀ p ∈ n.primeFactors, X p ≠ 0 := by
    intro p hp
    have hpp : 0 < p := (Nat.prime_of_mem_primeFactors hp).pos
    simp [X, hpp.ne']
  have hform : ∏ p ∈ n.primeFactors, (1 + X p) = (2 * n : ℚ) := by
    have h := OMA.BoundedPrimeComponents.upn1052_formula n hn
    simpa [X] using (show
      (∏ p ∈ n.primeFactors, (1 + ((p ^ n.factorization p : ℕ) : ℚ))) = (2 * n : ℚ) from by
        exact_mod_cast h)
  have hprod : (∏ p ∈ n.primeFactors, X p) = (n : ℚ) := by
    calc
      ∏ p ∈ n.primeFactors, X p =
          ((∏ p ∈ n.primeFactors, p ^ n.factorization p : ℕ) : ℚ) := by
        simp only [X]
        exact (Nat.cast_prod (fun p => p ^ n.factorization p) n.primeFactors).symm
      _ = (n : ℚ) := by rw [← hprod_nat]
  calc
    ∏ p ∈ n.primeFactors, (1 + (X p)⁻¹) =
        ∏ p ∈ n.primeFactors, ((1 + X p) / X p) := by
      apply Finset.prod_congr rfl
      intro p hp
      have hx := hXne p hp
      field_simp
      ring
    _ = (∏ p ∈ n.primeFactors, (1 + X p)) / (∏ p ∈ n.primeFactors, X p) := by
      exact Finset.prod_div_distrib (fun p => 1 + X p) X
    _ = 2 := by
      rw [hform, hprod]
      have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn0
      field_simp


/-- `log 2 ≤ sum 1/p` over the distinct primes of a unitary perfect number:
    the first consequence of the reciprocal product identity. -/
theorem unitary_reciprocal_sum_ge_log_two (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n) :
    Real.log 2 ≤ ∑ p ∈ n.primeFactors, ((p : ℝ)⁻¹) := by
  let X : ℕ → ℚ := fun p => (p ^ n.factorization p : ℕ)
  have hQ : ∏ p ∈ n.primeFactors, (1 + (X p)⁻¹) = 2 := by
    simpa [X] using Erdos1052Abundance.unitary_reciprocal_product n hn
  have hR : ∏ p ∈ n.primeFactors, (1 + (((X p : ℚ) : ℝ))⁻¹) = (2 : ℝ) := by
    have hc := congrArg (fun q : ℚ => (q : ℝ)) hQ
    push_cast at hc
    simpa using hc
  have hXpos : ∀ p ∈ n.primeFactors, (0 : ℝ) < ((X p : ℚ) : ℝ) := by
    intro p hp
    have hppR : (0 : ℝ) < p := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).pos
    simpa [X] using pow_pos hppR (n.factorization p)
  have hlog : Real.log 2 = ∑ p ∈ n.primeFactors, Real.log (1 + (((X p : ℚ) : ℝ))⁻¹) := by
    rw [← hR]
    apply Real.log_prod
    intro p hp
    have hx := hXpos p hp
    positivity
  calc
    Real.log 2 = ∑ p ∈ n.primeFactors, Real.log (1 + (((X p : ℚ) : ℝ))⁻¹) := hlog
    _ ≤ ∑ p ∈ n.primeFactors, (((X p : ℚ) : ℝ))⁻¹ := by
      apply Finset.sum_le_sum
      intro p hp
      have hx := hXpos p hp
      have h := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (((X p : ℚ) : ℝ))⁻¹)
      linarith
    _ ≤ ∑ p ∈ n.primeFactors, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      have hpp : 0 < p := (Nat.prime_of_mem_primeFactors hp).pos
      have he : 1 ≤ n.factorization p :=
        Nat.Prime.factorization_pos_of_dvd (Nat.prime_of_mem_primeFactors hp) hn.2.ne'
          (Nat.mem_primeFactors.mp hp).2.1
      have hle : p ≤ p ^ n.factorization p := by
        simpa using (Nat.pow_le_pow_right hpp he)
      have hxcast : (((X p : ℚ) : ℝ)) = (p ^ n.factorization p : ℝ) := by simp [X]
      rw [hxcast]
      exact inv_anti₀ (by exact_mod_cast hpp) (by exact_mod_cast hle)

/-- Exact reciprocal product over the odd primes of a unitary perfect number
    (the seed/complement part of the paper's balance equation). -/
theorem unitary_odd_reciprocal_product (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    (ha : 1 ≤ n.factorization 2) :
    ∏ p ∈ n.primeFactors.erase 2, (1 + (((p ^ n.factorization p : ℕ) : ℚ))⁻¹)
      = (2 * (2 ^ n.factorization 2 : ℚ)) / ((2 ^ n.factorization 2 : ℚ) + 1) := by
  let X : ℕ → ℚ := fun p => (p ^ n.factorization p : ℕ)
  have hn0 : n ≠ 0 := hn.2.ne'
  have h2dvd : 2 ^ 1 ∣ n :=
    (Nat.Prime.pow_dvd_iff_le_factorization Nat.prime_two hn0).mpr ha
  have h2mem : 2 ∈ n.primeFactors := by
    rw [Nat.mem_primeFactors]
    exact ⟨Nat.prime_two, by simpa using h2dvd, hn0⟩
  have hfull : (1 + (X 2)⁻¹) *
      (∏ p ∈ n.primeFactors.erase 2, (1 + (X p)⁻¹)) = 2 := by
    rw [Finset.mul_prod_erase n.primeFactors (fun p => 1 + (X p)⁻¹) h2mem]
    simpa [X] using Erdos1052Abundance.unitary_reciprocal_product n hn
  have hX2 : X 2 = (2 ^ n.factorization 2 : ℚ) := by simp [X]
  rw [hX2] at hfull
  have hden : (1 + ((2 ^ n.factorization 2 : ℚ))⁻¹) ≠ 0 := by positivity
  calc
    ∏ p ∈ n.primeFactors.erase 2, (1 + (X p)⁻¹) =
        2 / (1 + ((2 ^ n.factorization 2 : ℚ))⁻¹) := by
      apply (eq_div_iff hden).2
      rw [mul_comm]
      exact hfull
    _ = (2 * (2 ^ n.factorization 2 : ℚ)) /
        ((2 ^ n.factorization 2 : ℚ) + 1) := by
      have hx : (2 ^ n.factorization 2 : ℚ) ≠ 0 := by positivity
      field_simp

end Erdos1052Abundance

namespace Erdos1052LeafAbundance

/-- The simple-odd reciprocal factor product is below 2. -/
theorem simple_reciprocal_product_lt_two (n : ℕ)
    (hn : Erdos1052.IsUnitaryPerfect n) (ha : 1 ≤ n.factorization 2) :
    ∏ p ∈ (n.primeFactors.erase 2).filter (fun p => n.factorization p = 1),
        (1 + ((p : ℚ))⁻¹) < 2 := by
  let U := n.primeFactors.erase 2
  let S := U.filter (fun p => n.factorization p = 1)
  let g : ℕ → ℚ := fun p => 1 + (((p ^ n.factorization p : ℕ) : ℚ))⁻¹
  have hfull := Erdos1052Abundance.unitary_odd_reciprocal_product n hn ha
  have hfull' : ∏ p ∈ U, g p < 2 := by
    have hfac : n.factorization 2 = padicValNat 2 n := Nat.factorization_def n Nat.prime_two
    rw [hfac] at hfull
    have hpos : (0 : ℚ) < (2 ^ padicValNat 2 n : ℕ) := by positivity
    have hlt : (2 * (2 ^ padicValNat 2 n : ℚ)) /
        ((2 ^ padicValNat 2 n : ℚ) + 1) < 2 := by
      have hx : (0 : ℚ) < ((2 ^ padicValNat 2 n : ℕ) : ℚ) := by exact_mod_cast hpos
      field_simp
      nlinarith
    simpa [U, g] using (show (∏ p ∈ n.primeFactors.erase 2,
       (1 + (((p ^ n.factorization p : ℕ) : ℚ))⁻¹)) < 2 from hfull ▸ hlt)
  have hle : ∏ p ∈ S, g p ≤ ∏ p ∈ U, g p := by
    apply Finset.prod_le_prod_of_subset_of_one_le
    · exact Finset.filter_subset _ _
    · intro p hp
      positivity
    · intro p hp hps
      have hnonneg : (0 : ℚ) ≤ (((p ^ n.factorization p : ℕ) : ℚ))⁻¹ := by positivity
      dsimp [g]
      linarith
  have hSsimple : ∀ p ∈ S, (1 + ((p : ℚ))⁻¹) = g p := by
    intro p hp
    have hpS : p ∈ U.filter (fun p => n.factorization p = 1) := by simpa [S] using hp
    have hp1 : n.factorization p = 1 := (Finset.mem_filter.mp hpS).2
    simp [g, hp1]
  calc
    ∏ p ∈ (n.primeFactors.erase 2).filter (fun p => n.factorization p = 1),
        (1 + ((p : ℚ))⁻¹) = ∏ p ∈ S, g p := by
      apply Finset.prod_congr rfl
      intro p hp
      exact hSsimple p hp
    _ ≤ ∏ p ∈ U, g p := hle
    _ < 2 := hfull'

end Erdos1052LeafAbundance

namespace Erdos1052LeafAbundanceNat

/-- The literal frontier-leaf abundance hypothesis
    `prod (p+1) < 2 * prod p` holds automatically for unitary perfect `n`. -/
theorem leaf_abundance_hypothesis (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    (ha : 1 ≤ n.factorization 2) :
    (∏ p ∈ (n.primeFactors.erase 2).filter (fun p => n.factorization p = 1), (p + 1)) <
      2 * ∏ p ∈ (n.primeFactors.erase 2).filter (fun p => n.factorization p = 1), p := by
  let S := (n.primeFactors.erase 2).filter (fun p => n.factorization p = 1)
  let P1 : ℕ := ∏ p ∈ S, (p + 1)
  let P0 : ℕ := ∏ p ∈ S, p
  have hSprime : ∀ p ∈ S, p.Prime := by
    intro p hp
    have hpS : p ∈ (n.primeFactors.erase 2).filter (fun p => n.factorization p = 1) := by
      simpa only [S] using hp
    rcases Finset.mem_filter.mp hpS with ⟨hpmem, _⟩
    exact (Nat.mem_primeFactors.mp (Finset.mem_erase.mp hpmem).2).1
  have hP0pos : 0 < P0 := by
    dsimp [P0]
    apply Finset.prod_pos
    intro p hp
    exact (hSprime p hp).pos
  have hfactor : ∀ p ∈ S, (1 + ((p : ℚ))⁻¹) = ((p + 1 : ℕ) : ℚ) / (p : ℚ) := by
    intro p hp
    have hp0 : (p : ℚ) ≠ 0 := by exact_mod_cast (hSprime p hp).ne_zero
    field_simp
    push_cast
    ring
  have hprod_eq : ∏ p ∈ S, (1 + ((p : ℚ))⁻¹) = (P1 : ℚ) / (P0 : ℚ) := by
    calc
      ∏ p ∈ S, (1 + ((p : ℚ))⁻¹) = ∏ p ∈ S, (((p + 1 : ℕ) : ℚ) / (p : ℚ)) := by
        apply Finset.prod_congr rfl
        intro p hp
        exact hfactor p hp
      _ = (∏ p ∈ S, ((p + 1 : ℕ) : ℚ)) / (∏ p ∈ S, (p : ℚ)) := by
        exact Finset.prod_div_distrib _ _
      _ = (P1 : ℚ) / (P0 : ℚ) := by simp [P1, P0]
  have hlt := Erdos1052LeafAbundance.simple_reciprocal_product_lt_two n hn ha
  rw [hprod_eq] at hlt
  have hP0q : (0 : ℚ) < (P0 : ℚ) := by exact_mod_cast hP0pos
  rw [div_lt_iff₀ hP0q] at hlt
  norm_num at hlt
  have hnat : P1 < 2 * P0 := by exact_mod_cast hlt
  simpa [S, P1, P0] using hnat

end Erdos1052LeafAbundanceNat

#print axioms Erdos1052LeafAbundanceNat.leaf_abundance_hypothesis
