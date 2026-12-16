import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1
import Mathlib

/-!
# Proof of the `card ≤ 2` step after splitting the sole open Erdős 1052 leaf

Step `Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H1` bounds
`padicValNat 2 n` when the seed quotient `n / (2^a * (2^a + 1))` has at most
two distinct prime factors. We reuse the classification of
`reductions/Erdos1052.erdos_1052.R4_H1_R2_H2_R3.lean` (credit: @OortCloudd)
and its helper lemmas from `reductions/Erdos1052.erdos_1052.R4.lean`,
copied here because an LTS proof file imports only Mathlib and its target
module. The classification gives `n ∈ {6, 60, 90, 87360}`, hence `a ≤ 6`.
-/

/-! Helper library copied from `reductions/Erdos1052.erdos_1052.R4.lean` (credit: @adammcarter et al.). -/

namespace OMA.R_Erdos1052_erdos_1052_R4

/-- Uniform bound on the odd primes that divide a unitary perfect number exactly once. -/
def H1 : Prop :=
  ∃ K₁ : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
    (n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1)).card ≤ K₁

/-- Uniform bound on the odd primes that divide a unitary perfect number at least twice. -/
def H2 : Prop :=
  ∃ K₂ : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
    (n.primeFactors.filter (fun p => p ≠ 2 ∧ 2 ≤ n.factorization p)).card ≤ K₂

-- Section 0. The unitary divisor sum, written as a sum over all divisors with an indicator.

-- The unitary divisor sum is multiplicative on coprime arguments.
theorem usig_mul_of_coprime {x y : ℕ} (hxy : Nat.Coprime x y) :
    (∑ d ∈ (x * y).divisors, if Nat.Coprime d (x * y / d) then d else 0) =
      (∑ d ∈ x.divisors, if Nat.Coprime d (x / d) then d else 0) *
        (∑ d ∈ y.divisors, if Nat.Coprime d (y / d) then d else 0) := by
  rw [Nat.divisors_mul, Finset.mul_def, Finset.sum_image (fun u hu v hv huv =>
    hxy.mul_injOn_divisors hu hv huv), Finset.sum_product, Finset.sum_mul_sum]
  refine Finset.sum_congr rfl fun a ha => Finset.sum_congr rfl fun b hb => ?_
  have hax := (Nat.mem_divisors.mp ha).1
  have hby := (Nat.mem_divisors.mp hb).1
  have e1 : Nat.Coprime a (y / b) :=
    (hxy.coprime_dvd_left hax).coprime_dvd_right (Nat.div_dvd_of_dvd hby)
  have e2 : Nat.Coprime b (x / a) :=
    (hxy.symm.coprime_dvd_left hby).coprime_dvd_right (Nat.div_dvd_of_dvd hax)
  have key : Nat.Coprime (a * b) (x * y / (a * b)) ↔
      Nat.Coprime a (x / a) ∧ Nat.Coprime b (y / b) := by
    rw [← Nat.div_mul_div_comm hax hby, Nat.coprime_mul_iff_left, Nat.coprime_mul_iff_right,
      Nat.coprime_mul_iff_right]
    exact ⟨fun h => ⟨h.1.1, h.2.2⟩, fun h => ⟨⟨h.1, e1⟩, ⟨e2, h.2⟩⟩⟩
  by_cases h1 : Nat.Coprime a (x / a) <;> by_cases h2 : Nat.Coprime b (y / b)
  · rw [if_pos (key.mpr ⟨h1, h2⟩), if_pos h1, if_pos h2]
  · rw [if_neg (fun h => h2 (key.mp h).2), if_neg h2, mul_zero]
  · rw [if_neg (fun h => h1 (key.mp h).1), if_neg h1, zero_mul]
  · rw [if_neg (fun h => h1 (key.mp h).1), if_neg h1, zero_mul]

theorem usig_one : (∑ d ∈ (1 : ℕ).divisors, if Nat.Coprime d (1 / d) then d else 0) = 1 := by
  simp

-- On a prime power only the trivial divisors `1` and `p ^ k` are unitary.
theorem usig_prime_pow {p k : ℕ} (hp : p.Prime) (hk : k ≠ 0) :
    (∑ d ∈ (p ^ k).divisors, if Nat.Coprime d (p ^ k / d) then d else 0) = 1 + p ^ k := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk
  rw [Nat.divisors_prime_pow hp, Finset.sum_map]
  simp only [Function.Embedding.coeFn_mk]
  rw [Finset.sum_range_succ, Finset.sum_range_succ']
  have hmid : ∀ i ∈ Finset.range j,
      (if Nat.Coprime (p ^ (i + 1)) (p ^ (j + 1) / p ^ (i + 1)) then p ^ (i + 1) else 0) = 0 := by
    intro i hi
    rw [Finset.mem_range] at hi
    rw [Nat.pow_div (by omega) hp.pos, if_neg]
    rw [Nat.coprime_pow_left_iff (by omega), Nat.coprime_pow_right_iff (by omega), Nat.coprime_self]
    exact hp.one_lt.ne'
  rw [Finset.sum_congr rfl hmid, Nat.div_self (pow_pos hp.pos _)]
  simp

-- Product formula: the unitary divisor sum is the product of `1 + p ^ a` over `p ^ a ∥ n`.
theorem usig_eq_prod {n : ℕ} (hn : n ≠ 0) :
    (∑ d ∈ n.divisors, if Nat.Coprime d (n / d) then d else 0) =
      ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
  refine (Nat.multiplicative_factorization
    (fun m => ∑ d ∈ m.divisors, if Nat.Coprime d (m / d) then d else 0)
    (fun x y hxy => usig_mul_of_coprime hxy) usig_one hn).trans ?_
  rw [Nat.prod_factorization_eq_prod_primeFactors]
  refine Finset.prod_congr rfl fun p hp => usig_prime_pow (Nat.prime_of_mem_primeFactors hp) ?_
  exact Finsupp.mem_support_iff.mp (by rw [Nat.support_factorization]; exact hp)

-- A unitary perfect number has unitary divisor sum `2 n`.
theorem usig_of_perfect {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    (∑ d ∈ n.divisors, if Nat.Coprime d (n / d) then d else 0) = 2 * n := by
  obtain ⟨hs, hpos⟩ := h
  have hset : n.properDivisors.filter (fun d => Nat.Coprime d (n / d)) =
      Erdos1052.properUnitaryDivisors n := by
    ext d
    simp only [Finset.mem_filter, Nat.mem_properDivisors, Erdos1052.properUnitaryDivisors,
      Finset.mem_Ico]
    constructor
    · rintro ⟨⟨hd, hlt⟩, hc⟩
      exact ⟨⟨Nat.pos_of_dvd_of_pos hd hpos, hlt⟩, hd, hc⟩
    · rintro ⟨⟨-, hlt⟩, hd, hc⟩
      exact ⟨⟨hd, hlt⟩, hc⟩
  rw [← Nat.insert_self_properDivisors hpos.ne', Finset.sum_insert Nat.self_notMem_properDivisors,
    ← Finset.sum_filter, hset, hs,
    Nat.div_self hpos, if_pos (Nat.coprime_one_right n)]
  ring

-- The prime powers exactly dividing `n` multiply back to `n`.
theorem prod_ppow_eq {n : ℕ} (hn : n ≠ 0) :
    ∏ p ∈ n.primeFactors, p ^ n.factorization p = n := by
  rw [← Nat.prod_factorization_eq_prod_primeFactors]
  exact Nat.prod_factorization_pow_eq_self hn

-- Balance equation: `∏ (1 + p ^ a) = 2 n` over `p ^ a ∥ n` for a unitary perfect `n`.
theorem balance_eq {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n := by
  rw [← usig_eq_prod h.2.ne']
  exact usig_of_perfect h

-- Section 1. Finiteness of bounded-size solutions of `∏ (1 + 1 / q) = r`.

-- `(1 + x) ^ j ≤ 1 + (2 ^ j - 1) x` on `[0, 1]`.
theorem pow_le_linear {x : ℚ} (hx0 : 0 ≤ x) (hx1 : x ≤ 1) :
    ∀ j : ℕ, (1 + x) ^ j ≤ 1 + ((2 : ℚ) ^ j - 1) * x := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
    have hc : (0 : ℚ) ≤ 2 ^ j - 1 := by
      have := one_le_pow₀ (M₀ := ℚ) (a := 2) (by norm_num) (n := j)
      linarith
    have hxx : x * x ≤ x := by nlinarith
    calc (1 + x) ^ (j + 1) = (1 + x) ^ j * (1 + x) := pow_succ _ _
      _ ≤ (1 + ((2 : ℚ) ^ j - 1) * x) * (1 + x) :=
          mul_le_mul_of_nonneg_right ih (by linarith)
      _ = 1 + (2 ^ j) * x + (2 ^ j - 1) * (x * x) := by ring
      _ ≤ 1 + (2 ^ j) * x + (2 ^ j - 1) * x := by
          have := mul_le_mul_of_nonneg_left hxx hc
          linarith
      _ = 1 + ((2 : ℚ) ^ (j + 1) - 1) * x := by ring

theorem one_le_prod_aux (S : Finset ℕ) :
    1 ≤ ∏ q ∈ S, (1 + 1 / (q : ℚ)) := by
  have h := Finset.prod_le_prod (s := S) (f := fun _ : ℕ => (1 : ℚ))
    (g := fun q : ℕ => 1 + 1 / (q : ℚ)) (fun _ _ => zero_le_one) (fun q _ => by
      have : (0 : ℚ) ≤ 1 / (q : ℚ) := by positivity
      linarith)
  simpa using h

-- Bound on the least element.
theorem min_le_bound {k : ℕ} {r : ℚ} {T : Finset ℕ} (hT : T ∈ {T : Finset ℕ | T.card ≤ (k + 1) ∧ (∀ q ∈ T, 0 < q) ∧ ∏ q ∈ T, (1 + 1 / (q : ℚ)) = r}) {m : ℕ}
    (hm : m ∈ T) (hmin : ∀ q ∈ T, m ≤ q) :
    m ≤ ⌈(2 : ℚ) ^ (k + 1) / (r - 1)⌉₊ := by
  obtain ⟨hcard, hpos, hprod⟩ := hT
  have hm0 : 0 < m := hpos m hm
  have hmq : (0 : ℚ) < m := by exact_mod_cast hm0
  have hx0 : (0 : ℚ) ≤ 1 / (m : ℚ) := by positivity
  have hx1 : 1 / (m : ℚ) ≤ 1 := by
    rw [div_le_one hmq]; exact_mod_cast hm0
  -- lower bound: r ≥ 1 + 1 / m
  have hlow : 1 + 1 / (m : ℚ) ≤ r := by
    rw [← hprod, ← Finset.mul_prod_erase T _ hm]
    have h1 := one_le_prod_aux (T.erase m)
    have h2 : (0 : ℚ) ≤ 1 + 1 / (m : ℚ) := by linarith
    nlinarith
  -- upper bound: r ≤ 1 + (2 ^ (k+1) - 1) / m
  have hup : r ≤ 1 + ((2 : ℚ) ^ (k + 1) - 1) * (1 / (m : ℚ)) := by
    have h1 : r ≤ (1 + 1 / (m : ℚ)) ^ T.card := by
      rw [← hprod, ← Finset.prod_const]
      refine Finset.prod_le_prod (fun q hq => ?_) (fun q hq => ?_)
      · have : (0 : ℚ) ≤ 1 / (q : ℚ) := by positivity
        linarith
      · have hq0 : (0 : ℚ) < q := by exact_mod_cast hpos q hq
        have hmq' : (m : ℚ) ≤ q := by exact_mod_cast hmin q hq
        have : 1 / (q : ℚ) ≤ 1 / (m : ℚ) := one_div_le_one_div_of_le hmq hmq'
        linarith
    have h2 : (1 + 1 / (m : ℚ)) ^ T.card ≤ (1 + 1 / (m : ℚ)) ^ (k + 1) :=
      pow_le_pow_right₀ (by linarith) hcard
    exact h1.trans (h2.trans (pow_le_linear hx0 hx1 (k + 1)))
  have hm1 : (0 : ℚ) < 1 / (m : ℚ) := by positivity
  have hr : 0 < r - 1 := by linarith
  have key : (r - 1) * m ≤ (2 : ℚ) ^ (k + 1) := by
    have h3 : (r - 1) * m ≤ ((2 : ℚ) ^ (k + 1) - 1) * (1 / (m : ℚ)) * m :=
      mul_le_mul_of_nonneg_right (by linarith) hmq.le
    have h4 : ((2 : ℚ) ^ (k + 1) - 1) * (1 / (m : ℚ)) * m = (2 : ℚ) ^ (k + 1) - 1 := by
      field_simp
    linarith
  have hmle : (m : ℚ) ≤ (2 : ℚ) ^ (k + 1) / (r - 1) := by
    rw [le_div_iff₀ hr]; linarith
  have := hmle.trans (Nat.le_ceil _)
  exact_mod_cast this

theorem good_finite : ∀ (k : ℕ) (r : ℚ), {T : Finset ℕ | T.card ≤ k ∧ (∀ q ∈ T, 0 < q) ∧ ∏ q ∈ T, (1 + 1 / (q : ℚ)) = r}.Finite := by
  intro k
  induction k with
  | zero =>
    intro r
    refine (Set.finite_singleton (∅ : Finset ℕ)).subset ?_
    intro T hT
    exact Finset.card_eq_zero.mp (Nat.le_zero.mp hT.1)
  | succ k ih =>
    intro r
    set B := ⌈(2 : ℚ) ^ (k + 1) / (r - 1)⌉₊
    refine ((Set.finite_singleton (∅ : Finset ℕ)).union
      ((Finset.range (B + 1)).finite_toSet.biUnion fun m _ =>
        (ih (r / (1 + 1 / (m : ℚ)))).image (insert m))).subset ?_
    intro T hT
    rcases T.eq_empty_or_nonempty with hE | hne
    · exact Or.inl hE
    right
    set m := T.min' hne
    have hm : m ∈ T := T.min'_mem hne
    have hmin : ∀ q ∈ T, m ≤ q := fun q hq => T.min'_le q hq
    have hB := min_le_bound hT hm hmin
    obtain ⟨hcard, hpos, hprod⟩ := hT
    simp only [Set.mem_iUnion, Set.mem_image, Finset.coe_range, Set.mem_Iio]
    refine ⟨m, by omega, T.erase m, ⟨?_, ?_, ?_⟩, Finset.insert_erase hm⟩
    · rw [Finset.card_erase_of_mem hm]; omega
    · exact fun q hq => hpos q (Finset.mem_of_mem_erase hq)
    · have hmq : (0 : ℚ) < m := by exact_mod_cast hpos m hm
      have hf : (0 : ℚ) < 1 + 1 / (m : ℚ) := by positivity
      rw [eq_div_iff hf.ne', mul_comm]
      exact (Finset.mul_prod_erase T (fun q : ℕ => 1 + 1 / (q : ℚ)) hm).trans hprod

theorem injOn_ppow (n : ℕ) : Set.InjOn (fun p => p ^ n.factorization p) n.primeFactors := by
  intro p hp q hq hpq
  have hpp := Nat.prime_of_mem_primeFactors hp
  have hqp := Nat.prime_of_mem_primeFactors hq
  have hfp : n.factorization p ≠ 0 :=
    Finsupp.mem_support_iff.mp (by rw [Nat.support_factorization]; exact hp)
  have h1 : p ∣ q ^ n.factorization q := by
    simp only at hpq
    rw [← hpq]; exact dvd_pow_self p hfp
  exact (Nat.prime_dvd_prime_iff_eq hpp hqp).mp (hpp.dvd_of_dvd_pow h1)

theorem mem_good {n K : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (hK : n.primeFactors.card ≤ K) :
    n.primeFactors.image (fun p => p ^ n.factorization p) ∈ {T : Finset ℕ | T.card ≤ K ∧ (∀ q ∈ T, 0 < q) ∧ ∏ q ∈ T, (1 + 1 / (q : ℚ)) = 2} ∧
      ∏ q ∈ n.primeFactors.image (fun p => p ^ n.factorization p), q = n := by
  have hn : n ≠ 0 := h.2.ne'
  have hinj := injOn_ppow n
  refine ⟨⟨?_, ?_, ?_⟩, ?_⟩
  · exact Finset.card_image_le.trans hK
  · intro q hq
    obtain ⟨p, hp, rfl⟩ := Finset.mem_image.mp hq
    exact pow_pos (Nat.prime_of_mem_primeFactors hp).pos _
  · rw [Finset.prod_image hinj]
    have hpos : ∀ p ∈ n.primeFactors, ((p ^ n.factorization p : ℕ) : ℚ) ≠ 0 := fun p hp => by
      exact_mod_cast (pow_pos (Nat.prime_of_mem_primeFactors hp).pos _).ne'
    rw [Finset.prod_congr rfl (fun p hp => by
      rw [add_comm (1 : ℚ), div_add_one (hpos p hp)])]
    rw [Finset.prod_div_distrib]
    have e1 : ∏ p ∈ n.primeFactors, ((1 : ℚ) + ((p ^ n.factorization p : ℕ) : ℚ)) = 2 * n := by
      have := congrArg (Nat.cast : ℕ → ℚ) (balance_eq h)
      push_cast at this ⊢
      exact this
    have e2 : ∏ p ∈ n.primeFactors, ((p ^ n.factorization p : ℕ) : ℚ) = n := by
      have := congrArg (Nat.cast : ℕ → ℚ) (prod_ppow_eq hn)
      push_cast at this ⊢
      exact this
    rw [e1, e2]
    have : (n : ℚ) ≠ 0 := by exact_mod_cast hn
    field_simp
  · rw [Finset.prod_image hinj]
    exact prod_ppow_eq hn

-- Finitely many unitary perfect numbers have at most `K` distinct prime factors.
theorem finite_of_primeFactors_card_le (K : ℕ) :
    {n : ℕ | Erdos1052.IsUnitaryPerfect n ∧ n.primeFactors.card ≤ K}.Finite := by
  refine ((good_finite K 2).image (fun T => ∏ q ∈ T, q)).subset ?_
  rintro n ⟨h, hK⟩
  obtain ⟨hg, he⟩ := mem_good h hK
  exact ⟨_, hg, he⟩

-- Every prime factor is `2`, an odd prime of exponent `1`, or an odd prime of exponent at least `2`.
theorem card_primeFactors_le_split (n : ℕ) :
    n.primeFactors.card ≤ 1 + (n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1)).card +
      (n.primeFactors.filter (fun p => p ≠ 2 ∧ 2 ≤ n.factorization p)).card := by
  have hsub : n.primeFactors ⊆ ({2} : Finset ℕ) ∪
      n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1) ∪
      n.primeFactors.filter (fun p => p ≠ 2 ∧ 2 ≤ n.factorization p) := by
    intro p hp
    have h1 : n.factorization p ≠ 0 :=
      Finsupp.mem_support_iff.mp (by rw [Nat.support_factorization]; exact hp)
    simp only [Finset.mem_union, Finset.mem_singleton, Finset.mem_filter]
    by_cases h2 : p = 2
    · exact Or.inl (Or.inl h2)
    · rcases (show n.factorization p = 1 ∨ 2 ≤ n.factorization p by omega) with h | h
      · exact Or.inl (Or.inr ⟨hp, h2, h⟩)
      · exact Or.inr ⟨hp, h2, h⟩
  refine (Finset.card_le_card hsub).trans ?_
  refine (Finset.card_union_le _ _).trans ?_
  have := Finset.card_union_le ({2} : Finset ℕ)
    (n.primeFactors.filter (fun p => p ≠ 2 ∧ n.factorization p = 1))
  rw [Finset.card_singleton] at this
  omega

theorem main : H1 → H2 → type_of% @Erdos1052.erdos_1052 := by
  intro h1 h2
  obtain ⟨K₁, hK₁⟩ := h1
  obtain ⟨K₂, hK₂⟩ := h2
  refine (finite_of_primeFactors_card_le (1 + K₁ + K₂)).subset ?_
  intro n hn
  refine ⟨hn, ?_⟩
  have := card_primeFactors_le_split n
  have a := hK₁ n hn
  have b := hK₂ n hn
  omega

end OMA.R_Erdos1052_erdos_1052_R4

/-! Classification declarations copied from `reductions/Erdos1052.erdos_1052_R4_H1_R2_H2_R3.lean` (credit: @OortCloudd), trimmed to the dependency closure of `binary_exponent_le_six_of_two_prime_seed_quotient`. -/
namespace OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3

/-- A uniform bound on the number of dyadic intervals containing a prime
whose exponent in the unitary perfect number is one. -/
def H1 : Prop := ∃ K : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
  ((n.primeFactors.filter (fun p => n.factorization p=1)).image Nat.log2).card≤K

/-- A uniform bound on the number of dyadic intervals containing a prime
whose exponent in the unitary perfect number is greater than one. -/
def H2 : Prop := ∃ K : ℕ, ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n →
  ((n.primeFactors.filter (fun p => n.factorization p≠1)).image Nat.log2).card≤K

section

private lemma inverse_product_loss (S : Finset ℕ) (w : ℕ → ℕ) :
    1-(∑ p∈S,1/((w p:ℚ)+1)) ≤ ∏ p∈S,(w p:ℚ)/((w p:ℚ)+1) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | insert p S np ih =>
    rw [Finset.sum_insert np,Finset.prod_insert np]
    let s := ∑q∈S,1/((w q:ℚ)+1)
    have nn : 0 ≤ s := Finset.sum_nonneg (fun _ _ => by positivity)
    have z := mul_le_mul_of_nonneg_left ih (by positivity : 0≤(w p:ℚ)/((w p:ℚ)+1))
    have r : (w p:ℚ)/((w p:ℚ)+1)=1-1/((w p:ℚ)+1) := by field_simp; ring
    apply le_trans _ z
    rw [r]
    change 1-(1/((w p:ℚ)+1)+s)≤_
    nlinarith [mul_nonneg nn (by positivity : 0≤1/((w p:ℚ)+1))]


private lemma odd_inverse_product_bounds {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    let w := fun p : ℕ => p^n.factorization p
    let V := ∏ p∈n.primeFactors.erase 2,(w p:ℚ)/((w p:ℚ)+1)
    V ≤ (1+1/(2:ℚ)^n.factorization 2)/2 ∧ V≤3/4 := by
  classical
  let w := fun p : ℕ => p^n.factorization p
  let f := fun p : ℕ => (w p:ℚ)/((w p:ℚ)+1)
  let V := ∏ p∈n.primeFactors.erase 2,f p
  have num : (∏ p∈n.primeFactors,(w p:ℚ))=n := by
    exact_mod_cast OMA.R_Erdos1052_erdos_1052_R4.prod_ppow_eq h.2.ne'
  have den : (∏ p∈n.primeFactors,((w p:ℚ)+1))=2*n := by
    simpa only [add_comm] using (show (∏p∈n.primeFactors,(1+(w p:ℚ)))=2*n by
      exact_mod_cast OMA.R_Erdos1052_erdos_1052_R4.balance_eq h)
  have bal : (∏ p∈n.primeFactors,f p)=1/2 := by
    rw [show (∏ p∈n.primeFactors,f p)=(∏ p∈n.primeFactors,(w p:ℚ))/(∏ p∈n.primeFactors,((w p:ℚ)+1)) from Finset.prod_div_distrib ..,num,den]
    have nz : (n:ℚ)≠0 := by exact_mod_cast h.2.ne'
    field_simp
  change V ≤ _ ∧ V ≤ _
  by_cases h2 : 2∈n.primeFactors
  · have epos := Nat.prime_two.factorization_pos_of_dvd h.2.ne' (Nat.dvd_of_mem_primeFactors h2)
    have wn : 2 ≤ w 2 := Nat.le_self_pow (by omega) _
    have wr : (2:ℚ) ≤ w 2 := by exact_mod_cast wn
    have wp : (0:ℚ)<w 2 := by linarith
    rw [←Finset.mul_prod_erase _ _ h2] at bal
    change (w 2:ℚ)/((w 2:ℚ)+1)*V = 1/2 at bal
    have veq : V=(1+1/(w 2:ℚ))/2 := by
      field_simp at bal ⊢
      linarith
    rw [veq]
    exact ⟨by simp [w],by have := one_div_le_one_div_of_le (by norm_num : (0:ℚ)<2) wr; linarith⟩
  · have v : V=1/2 := by simpa [V,Finset.erase_eq_of_notMem h2] using bal
    rw [v]
    constructor
    · linarith [show 0≤1/(2:ℚ)^n.factorization 2 by positivity]
    · norm_num



private def componentProducts : ℕ → ℕ → ℚ → Finset ℕ
  | 0, _, r => if r=1 then {1} else ∅
  | k+1, lo, r =>
    if r=1 then {1} else
    if k=0 then
      let q := ⌈1/(r-1)⌉₊
      if lo≤q ∧ q%2=1 ∧ 1+1/(q:ℚ)=r then {q} else ∅
    else
    let hi := ⌈(2:ℚ)^(k+1)/(r-1)⌉₊
    let choices := (Finset.Icc lo hi).filter (fun q : ℕ => q%2=1 ∧ r≤(1+1/(q:ℚ))^(k+1))
    choices.biUnion fun q => (componentProducts k (q+1) (r/(1+1/(q:ℚ)))).image (q*·)


private lemma componentProducts_sound (k lo : ℕ) (r : ℚ) (S : Finset ℕ)
    (card : S.card≤k) (pos : ∀ q∈S, 0<q) (low : ∀ q∈S, lo≤q)
    (odd : ∀ q∈S, q%2=1) (rat : ∏q∈S,(1+1/(q:ℚ))=r) :
    (∏q∈S,q) ∈ componentProducts k lo r := by
  classical
  induction k generalizing lo r S with
  | zero =>
    have nil := Finset.card_eq_zero.mp (by omega : S.card=0)
    subst S; simp_all [componentProducts]
  | succ k ih =>
    rcases S.eq_empty_or_nonempty with nil | ne
    · subst S; simp_all [componentProducts]
    let q := S.min' ne
    have qm : q∈S := S.min'_mem ne
    have least : ∀p∈S,q≤p := fun p m => S.min'_le p m
    have pq : (0:ℚ)<q := by exact_mod_cast pos q qm
    have one : 1<r := by
      rw [←rat,←Finset.mul_prod_erase S _ qm]
      have := OMA.R_Erdos1052_erdos_1052_R4.one_le_prod_aux (S.erase q)
      have : (0:ℚ)<1/q := by positivity
      nlinarith
    by_cases last : k=0
    · subst k
      have er : S.erase q=∅ := Finset.card_eq_zero.mp (by have := Finset.card_erase_add_one qm; omega)
      have single : S={q} := by rw [←Finset.insert_erase qm,er]; rfl
      have qr : 1+1/(q:ℚ)=r := by simpa [single] using rat
      have val : ⌈1/(r-1)⌉₊=q := by
        rw [←qr]; simp
      rw [componentProducts,if_neg (ne_of_gt one),if_pos rfl,val,if_pos ⟨low q qm,odd q qm,qr⟩,single]
      simp
    have upper := OMA.R_Erdos1052_erdos_1052_R4.min_le_bound ⟨card,pos,rat⟩ qm least
    have sharp : r ≤ (1+1/(q:ℚ))^(k+1) := by
      calc
        _ ≤ ∏_p∈S,(1+1/(q:ℚ)) := by
          rw [←rat]
          exact Finset.prod_le_prod (fun p m => by positivity) (fun p m =>
            add_le_add_right (one_div_le_one_div_of_le pq (by exact_mod_cast least p m)) _)
        _ = _ ^ S.card := by simp
        _ ≤ _ := pow_le_pow_right₀ (le_add_of_nonneg_right (by positivity)) card
    rw [componentProducts,if_neg (ne_of_gt one),if_neg last]
    apply Finset.mem_biUnion.mpr
    refine ⟨q,Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨low q qm,upper⟩,odd q qm,sharp⟩,?_⟩
    apply Finset.mem_image.mpr
    refine ⟨∏p∈S.erase q,p,?_,Finset.mul_prod_erase S (fun p : ℕ => p) qm⟩
    apply ih
    · have := Finset.card_erase_add_one qm; omega
    · exact fun p m => pos p (Finset.mem_erase.mp m).2
    · intro p m; have h := Finset.mem_erase.mp m
      have := least p h.2; omega
    · exact fun p m => odd p (Finset.mem_erase.mp m).2
    · apply (eq_div_iff (by positivity : (1+1/(q:ℚ))≠0)).mpr
      simpa only [mul_comm] using ((Finset.mul_prod_erase S (fun p : ℕ => (1+1/(p:ℚ))) qm).trans rat)

-- A unitary perfect n has at most v_2(n) + 1 odd prime factors.

private theorem odd_card_bound {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    (n.primeFactors.filter (fun p => p ≠ 2)).card ≤ padicValNat 2 n + 1 := by
  have hpos : 0 < n := h.2
  have h1 := OMA.R_Erdos1052_erdos_1052_R4.balance_eq h
  have hev : ∀ p ∈ n.primeFactors.filter (fun p => p ≠ 2), 2 ∣ 1 + p ^ n.factorization p := by
    intro p hp
    obtain ⟨hp1, hp2⟩ := Finset.mem_filter.mp hp
    have hpo : Odd p := (Nat.prime_of_mem_primeFactors hp1).odd_of_ne_two hp2
    rw [add_comm, ← even_iff_two_dvd]
    exact (hpo.pow).add_one
  have hdvd : 2 ^ (n.primeFactors.filter (fun p => p ≠ 2)).card ∣ 2 * n := by
    rw [← h1, ← Finset.prod_const]
    exact (Finset.prod_dvd_prod_of_dvd _ _ hev).trans
      (Finset.prod_dvd_prod_of_subset _ _ _ (Finset.filter_subset _ _))
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hle := (padicValNat_dvd_iff_le (by omega : 2 * n ≠ 0)).mp hdvd
  rw [padicValNat.mul (by norm_num) hpos.ne', padicValNat_self] at hle
  omega


set_option maxHeartbeats 6000000 in
set_option maxRecDepth 20000 in
/-- Complete enumeration of the cases in which the binary component is at most 16. -/

theorem classify_binary_exponent_at_most_four {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (ha : n.factorization 2 ≤ 4) : n=6 ∨ n=60 ∨ n=90 := by
  classical
  let a := n.factorization 2
  let w := fun p : ℕ => p^n.factorization p
  let O := n.primeFactors.filter (fun p => p≠2)
  let S := O.image w
  have count := odd_card_bound h
  rw [←Nat.factorization_def n Nat.prime_two] at count
  have sc : S.card≤a+1 := Finset.card_image_le.trans count
  have dat (q : ℕ) (qm : q∈S) : 3≤q ∧ q%2=1 := by
    obtain ⟨p,pm,rfl⟩ := Finset.mem_image.mp qm
    obtain ⟨pf,p2⟩ := Finset.mem_filter.mp pm
    have pp := Nat.prime_of_mem_primeFactors pf
    have ep := pp.factorization_pos_of_dvd h.2.ne' (Nat.dvd_of_mem_primeFactors pf)
    have base := pp.two_le
    exact ⟨(show 3≤p by omega).trans (Nat.le_self_pow (by omega) _),Nat.odd_iff.mp (pp.odd_of_ne_two p2).pow⟩
  have ⟨⟨_,_,rat⟩,total⟩ := OMA.R_Erdos1052_erdos_1052_R4.mem_good h (le_refl _)
  change (∏q∈n.primeFactors.image w,(1+1/(q:ℚ)))=2 at rat
  change (∏q∈n.primeFactors.image w,q)=n at total
  by_cases two : 2∈n.primeFactors
  · have az := Nat.prime_two.factorization_pos_of_dvd h.2.ne' (Nat.dvd_of_mem_primeFactors two)
    have eq : insert 2 O=n.primeFactors := by
      ext q
      simp only [Finset.mem_insert, O, Finset.mem_filter]
      by_cases hh : q=2 <;> simp_all
    have im : n.primeFactors.image w=insert (w 2) S := by change _=insert _ (O.image w); rw [←Finset.image_insert,eq]
    have fresh : w 2∉S := by
      rintro mem
      obtain ⟨p,pm,ex⟩ := Finset.mem_image.mp mem
      have pf := Finset.mem_filter.mp pm
      exact pf.2 (OMA.R_Erdos1052_erdos_1052_R4.injOn_ppow n pf.1 two ex)
    rw [im,Finset.prod_insert fresh] at rat total
    have rs : ∏q∈S,(1+1/(q:ℚ))=2/(1+1/(2:ℚ)^a) := by
      apply (eq_div_iff (by positivity : (1+1/(2:ℚ)^a)≠0)).mpr
      rw [mul_comm]
      simpa [w,a] using rat
    have ms := componentProducts_sound (a+1) 3 _ S sc (fun q m => by have := (dat q m).1; omega)
      (fun q m => (dat q m).1) (fun q m => (dat q m).2) rs
    have cert (b : ℕ) (hb : 0<b) (hb' : b≤4) :
        ∀ m∈componentProducts (b+1) 3 (2/(1+1/(2:ℚ)^b)), 2^b*m∈({6,60,90,1080,36720} : Finset ℕ) := by
      interval_cases b <;> decide +kernel
    have vals := cert a az ha _ ms
    change 2^a*(∏q∈S,q)=n at total
    rw [total] at vals
    simp only [Finset.mem_insert,Finset.mem_singleton] at vals
    rcases vals with h6 | h60 | h90 | rfl | rfl
    · exact Or.inl h6
    · exact Or.inr (Or.inl h60)
    · exact Or.inr (Or.inr h90)
    · have := OMA.R_Erdos1052_erdos_1052_R4.balance_eq h
      have bad : ¬((∏p∈(1080:ℕ).primeFactors,(1+p^(1080:ℕ).factorization p))=2*1080) := by decide +kernel
      exact (bad this).elim
    · have := OMA.R_Erdos1052_erdos_1052_R4.balance_eq h
      have bad : ¬((∏p∈(36720:ℕ).primeFactors,(1+p^(36720:ℕ).factorization p))=2*36720) := by decide +kernel
      exact (bad this).elim
  · have eq : O=n.primeFactors := Finset.filter_true_of_mem (fun q m z => two (z ▸ m))
    have az : a=0 := by
      apply Nat.factorization_eq_zero_of_not_dvd
      exact fun dv => two (Nat.mem_primeFactors.mpr ⟨Nat.prime_two,dv,h.2.ne'⟩)
    have rs : (∏q∈S,(1+1/(q:ℚ)))=2 := by simpa [S,eq] using rat
    have ms := componentProducts_sound 1 3 _ S (by omega) (fun q m => by have := (dat q m).1; omega)
      (fun q m => (dat q m).1) (fun q m => (dat q m).2) rs
    have empty : componentProducts 1 3 2=∅ := by decide +kernel
    rw [empty] at ms
    simp at ms

/-- Odd primes dividing the candidate exactly once. -/

private abbrev seedQuotient (n : ℕ) := n/(2^n.factorization 2*(2^n.factorization 2+1))
private abbrev oddBases (n : ℕ) := n.primeFactors.erase 2
private abbrev component (n p : ℕ) := p^n.factorization p
private abbrev shifted (n p : ℕ) := component n p+1

private lemma quotient_data {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (ha : 0<n.factorization 2) :
    let a := n.factorization 2
    let u := seedQuotient n
    n=2^a*(2^a+1)*u ∧ 0<u ∧ ¬2∣u ∧
      (∏p∈oddBases n,shifted n p)=2^(a+1)*u := by
  let a := n.factorization 2
  let u := seedQuotient n
  have two : 2∈n.primeFactors := Nat.mem_primeFactors.mpr ⟨Nat.prime_two,
    (Nat.prime_two.dvd_iff_one_le_factorization h.2.ne').mpr ha,h.2.ne'⟩
  have bal : (∏p∈n.primeFactors,shifted n p)=2*n := by
    simpa only [shifted,component,add_comm] using OMA.R_Erdos1052_erdos_1052_R4.balance_eq h
  rw [←Finset.mul_prod_erase _ _ two] at bal
  change (2^a+1)*(∏p∈oddBases n,shifted n p)=2*n at bal
  have even : 2∣2^a := dvd_pow_self _ (by omega)
  have co : (2^a+1).Coprime 2 := (Nat.prime_two.coprime_iff_not_dvd.mpr (by omega)).symm
  have sd : 2^a+1∣n := co.dvd_of_dvd_mul_left (bal ▸ dvd_mul_right _ _)
  have both : 2^a*(2^a+1)∣n := (co.pow_right a).symm.mul_dvd_of_dvd_of_dvd (Nat.ordProj_dvd ..) sd
  have form : n=2^a*(2^a+1)*u := (Nat.mul_div_cancel' both).symm
  have up : 0<u := by
    by_contra! z
    have zu : u=0 := by omega
    exact h.2.ne' (form.trans (by rw [zu,mul_zero]))
  have odd : ¬2∣u := by
    intro d
    have big : 2^(a+1)∣n := by
      rw [form,pow_succ]; exact Nat.mul_dvd_mul_left _ (d.trans (dvd_mul_left _ _)) |> fun z => by simpa [mul_assoc] using z
    have j := (Nat.prime_two.pow_dvd_iff_le_factorization h.2.ne').mp big
    change a+1 ≤ a at j; omega
  refine ⟨form,up,odd,?_⟩
  apply Nat.eq_of_mul_eq_mul_left (Nat.succ_pos (2^a))
  calc
    _ = 2*n := bal
    _ = 2*(2^a*(2^a+1)*u) := congrArg (2*·) form
    _ = (2^a+1)*(2^(a+1)*u) := by rw [pow_succ]; ring

private lemma seed_not_seven {p a : ℕ} (pp : p.Prime) (p2 : p≠2) (dv : p∣2^a+1) : p%8≠7 := by
  intro residue
  have : Fact p.Prime := ⟨pp⟩
  obtain ⟨x,eq⟩ := (ZMod.exists_sq_eq_two_iff p2).mpr (Or.inr residue)
  have z := (ZMod.natCast_eq_zero_iff _ _).mpr dv
  push_cast at z
  have sq : (x^a)^2=(-1:ZMod p) := by
    rw [eq,mul_pow] at z
    linear_combination z
  exact ZMod.mod_four_ne_three_of_sq_eq_neg_one sq (by omega)

private lemma shifted_weight_le {p e : ℕ} (po : Odd p) :
    (p^e+1).factorization 2 ≤ (p+1).factorization 2 := by
  have one : 1 ≤ (p+1).factorization 2 := (Nat.prime_two.dvd_iff_one_le_factorization (by omega : p+1≠0)).mp
    (by obtain ⟨i,hi⟩ := po; omega)
  rcases Nat.even_or_odd' e with ⟨k,eq|eq⟩
  · have od := po.pow (n:=k)
    obtain ⟨j,hj⟩ := od
    have not4 : ¬4∣p^e+1 := by
      rw [eq,pow_mul',pow_two,hj]
      intro d; rcases d with ⟨t,ht⟩
      have h2 : 4*(j*j+j)+2=4*t := by nlinarith only [ht]
      omega
    have bound : (p^e+1).factorization 2<2 := by
      by_contra! high
      exact not4 ((Nat.prime_two.pow_dvd_iff_le_factorization (by omega : p^e+1≠0)).mpr high)
    omega
  · have oddFactor (k : ℕ) : ∃t, p^(2*k+1)+1=(p+1)*(2*t+1) := by
      induction k with
      | zero => exact ⟨0,by simp⟩
      | succ k ih =>
        obtain ⟨t,ht⟩ := ih
        obtain ⟨j,hj⟩ := po
        refine ⟨t+p^(2*k+1)*j,?_⟩
        rw [show 2*(k+1)+1=(2*k+1)+2 by omega,pow_add]
        nlinarith only [ht,congrArg (fun x : ℕ => p^(2*k+1)*(p+1)*x) hj]
    obtain ⟨t,ht⟩ := oddFactor k
    rw [eq,ht,Nat.factorization_mul (by omega) (by omega),Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd (by omega : ¬2∣2*t+1),add_zero]

private lemma seed_weight_le_two {p a e : ℕ} (pp : p.Prime) (p2 : p≠2) (dv : p∣2^a+1) :
    (p^e+1).factorization 2 ≤ 2 := by
  apply (shifted_weight_le (pp.odd_of_ne_two p2)).trans
  by_contra! high
  have d := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega : p+1≠0)).mpr
    (show 3 ≤ (p+1).factorization 2 by omega)
  have x := seed_not_seven pp p2 dv
  norm_num at d; omega

private lemma shift_series (D : Finset ℕ) {s : ℕ} (hs : 3 ≤ s)
    (shape : ∀x∈D, ∃j : ℕ, x=2*s^(j+1) ∨ x=4*s^(j+1)) :
    (∑x∈D,(1:ℚ)/x) ≤ 3/(4*((s:ℚ)-1)) := by
  classical
  let M := D.sup id+1
  let row (b : ℕ) := (Finset.range M).image (fun j => b*s^(j+1))
  have inside : D⊆row 2 ∪ row 4 := by
    intro x xm
    obtain ⟨j,eq⟩ := shape x xm
    have jlt : j<s^(j+1) := (Nat.lt_two_pow_self.trans_le (Nat.pow_le_pow_left (by omega : 2 ≤ s) j)).trans_le
      (Nat.pow_le_pow_right (by omega) (Nat.le_succ j))
    have cut : x ≤ D.sup id := Finset.le_sup (f:=id) xm
    have jmem : j∈Finset.range M := Finset.mem_range.mpr (by dsimp [M]; rcases eq with t|t <;> omega)
    rcases eq with t|t
    · exact Finset.mem_union_left _ (Finset.mem_image.mpr ⟨j,jmem,t.symm⟩)
    · exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨j,jmem,t.symm⟩)
  have sr : 1<(s:ℚ) := by exact_mod_cast (show 1<s by omega)
  have geom (b : ℕ) (bp : 0<b) : (∑x∈row b,(1:ℚ)/x) ≤ 1/((b:ℚ)*(s-1)) := by
    have br : 0<(b:ℚ) := by exact_mod_cast bp
    have calcSum (N : ℕ) : (∑j∈Finset.range N,(1:ℚ)/((b:ℚ)*s^(j+1))) =
        (1-1/(s:ℚ)^N)/((b:ℚ)*(s-1)) := by
      induction N with
      | zero => simp
      | succ N ih =>
        rw [Finset.sum_range_succ,ih,pow_succ]
        field_simp [ne_of_gt br,ne_of_gt (lt_trans zero_lt_one sr),ne_of_gt (sub_pos.mpr sr)]
        ring
    dsimp only [row]
    rw [Finset.sum_image (fun i _ j _ eq => by
      have := (Nat.pow_right_injective (by omega : 2 ≤ s)) (Nat.eq_of_mul_eq_mul_left bp eq)
      omega)]
    push_cast
    rw [calcSum]
    exact div_le_div_of_nonneg_right (sub_le_self _ (by positivity)) (by positivity)
  have a := Finset.sum_le_sum_of_subset_of_nonneg (f:=fun x : ℕ => (1:ℚ)/x) inside (fun _ _ _ => by positivity)
  have b := Finset.sum_union_inter (s₁:=row 2) (s₂:=row 4) (f:=fun x : ℕ => (1:ℚ)/x)
  have pos := Finset.sum_nonneg (s:=row 2∩row 4) (f:=fun x : ℕ => (1:ℚ)/x) (fun _ _ => by positivity)
  have num : (1:ℚ)/((2:ℚ)*(s-1))+1/(4*(s-1))=3/(4*(s-1)) := by
    field_simp; ring
  have bound := add_le_add (geom 2 (by decide)) (geom 4 (by decide))
  norm_num only [Nat.cast_ofNat] at bound
  linarith

private lemma oddbase_data {n p : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (pm : p∈oddBases n) :
    p.Prime ∧ p≠2 ∧ p ≤ component n p ∧ Odd (component n p) := by
  obtain ⟨p2,pf⟩ := Finset.mem_erase.mp pm
  have pp := Nat.prime_of_mem_primeFactors pf
  have pos := pp.factorization_pos_of_dvd h.2.ne' (Nat.dvd_of_mem_primeFactors pf)
  exact ⟨pp,p2,Nat.le_self_pow pos.ne' _,(pp.odd_of_ne_two p2).pow⟩

private lemma oddbase_seed {n p : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (ha : 0<n.factorization 2)
    (pm : p∈oddBases n) (outside : p∉(seedQuotient n).primeFactors) : p∣2^n.factorization 2+1 := by
  have pp := (oddbase_data h pm).1
  have p2 := (Finset.mem_erase.mp pm).1
  obtain ⟨eq,up,_,_⟩ := quotient_data h ha
  have d := Nat.dvd_of_mem_primeFactors (Finset.mem_erase.mp pm).2
  rw [eq] at d
  rcases pp.dvd_mul.mp d with b|q
  · exact (pp.dvd_mul.mp b).resolve_left (fun u => p2 ((Nat.prime_dvd_prime_iff_eq pp Nat.prime_two).mp (pp.dvd_of_dvd_pow u)))
  · exact (outside (Nat.mem_primeFactors.mpr ⟨pp,q,up.ne'⟩)).elim

private lemma small_shift_shape {n s : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (ha : 0<n.factorization 2) (L : ℕ) (small : ∀q∈(seedQuotient n).primeFactors, q<L → q=s)
    {p : ℕ} (pm : p∈oddBases n) (ns : p≠s) (n3 : p≠3) (cut : shifted n p<L) :
    (∃j : ℕ, shifted n p=2*s^(j+1) ∨ shifted n p=4*s^(j+1)) ∧ p∣2^n.factorization 2+1 := by
  let w := component n p
  let t := w+1
  let d := ordCompl[2] t
  obtain ⟨pp,p2,le,odd⟩ := oddbase_data h pm
  have outside : p∉(seedQuotient n).primeFactors := fun m => ns (small p m (by change w+1<L at cut; change p ≤ w at le; omega))
  have seed := oddbase_seed h ha pm outside
  have order : t.factorization 2 ≤ 2 := seed_weight_le_two pp p2 seed
  have pos : 1 ≤ t.factorization 2 := (Nat.prime_two.dvd_iff_one_le_factorization (Nat.succ_ne_zero w)).mp
    (by obtain ⟨v,hv⟩ := odd; change w=2*v+1 at hv; change 2∣w+1; omega)
  have hform : t=2^t.factorization 2*d := (Nat.ordProj_mul_ordCompl_eq_self t 2).symm
  have tDiv : t∣2^(n.factorization 2+1)*seedQuotient n := by
    rw [←(quotient_data h ha).2.2.2]; exact Finset.dvd_prod_of_mem (shifted n) pm
  have dvs : d∣seedQuotient n := ((Nat.coprime_ordCompl Nat.prime_two (Nat.succ_ne_zero w)).symm.pow_right _).dvd_of_dvd_mul_left
    ((hform ▸ dvd_mul_left d _).trans tDiv)
  have dp : 0<d := Nat.ordCompl_pos _ (Nat.succ_ne_zero w)
  have pow : d=s^d.factorization s := by
    apply Nat.eq_pow_of_factorization_eq_single dp.ne'
    ext q
    by_cases same : s=q
    · subst q; simp
    · rw [Finsupp.single_eq_of_ne' same]
      by_contra nonzero
      have f : q∈d.primeFactors := Nat.support_factorization _ ▸ Finsupp.mem_support_iff.mpr nonzero
      have qr := Nat.prime_of_mem_primeFactors f
      have qd := Nat.dvd_of_mem_primeFactors f
      have mem := Nat.mem_primeFactors.mpr ⟨qr,qd.trans dvs,(quotient_data h ha).2.1.ne'⟩
      have lt := (Nat.le_of_dvd dp qd).trans (Nat.ordCompl_le t 2)
      exact same (small q mem (lt.trans_lt cut)).symm
  have ep : 0<d.factorization s := by
    by_contra! zero
    have eq : d.factorization s=0 := by omega
    rw [eq,pow_zero] at pow
    have tr : t=2 ∨ t=4 := by interval_cases t.factorization 2 <;> simp_all
    have pmin := pp.two_le
    change p ≤ w at le
    dsimp [t] at tr
    omega
  obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero ep.ne'
  have finish : t=2*s^(j+1) ∨ t=4*s^(j+1) := by
    have z : t=2^t.factorization 2*s^(j+1) := by calc
      _ = _ := hform
      _ = _ := congrArg (2^t.factorization 2*·) (pow.trans (by rw [hj]))
    interval_cases t.factorization 2
    · exact Or.inl (by simpa using z)
    · exact Or.inr (by simpa using z)
  exact ⟨⟨j,finish⟩,seed⟩

private lemma five_eleven_incompatible (a : ℕ) : ¬(5∣2^a+1 ∧ 11∣2^a+1) := by
  rintro ⟨f,g⟩
  by_cases even : Even a
  · obtain ⟨k,hk⟩ := even
    have z := (ZMod.natCast_eq_zero_iff _ 11).mpr g
    rw [hk,pow_add] at z
    push_cast at z
    have : Fact (Nat.Prime 11) := ⟨by decide⟩
    exact ZMod.mod_four_ne_three_of_sq_eq_neg_one (y:=(2:ZMod 11)^k) (by linear_combination z) (by decide)
  · have mod : (2:ZMod 5)^a+1=0 := by exact_mod_cast (ZMod.natCast_eq_zero_iff _ 5).mpr f
    have cut := Nat.mod_add_div a 4
    have red : (2:ZMod 5)^a=(2:ZMod 5)^(a%4) := by
      nth_rw 1 [←cut]; rw [pow_add,pow_mul,show (2:ZMod 5)^4=1 by decide,one_pow,mul_one]
    rw [red] at mod
    have odd := Nat.odd_iff.mp (Nat.not_even_iff_odd.mp even)
    have alt : a%4=1 ∨ a%4=3 := by omega
    rcases alt with h|h
    · rw [h] at mod; exact (by decide : (2:ZMod 5)^1+1≠0) mod
    · rw [h] at mod; exact (by decide : (2:ZMod 5)^3+1≠0) mod

private lemma small_cofactor_contradiction {n s : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (ha : 8 ≤ n.factorization 2) (sp : s.Prime) (s2 : s≠2)
    (small : ∀q∈(seedQuotient n).primeFactors, q<128*(n.factorization 2+1) → q=s) : False := by
  classical
  let a := n.factorization 2
  let O := oddBases n
  let f := fun p : ℕ => ((component n p:ℕ):ℚ)/((component n p:ℕ)+1)
  let C := O.filter (fun p => p=3 ∨ p=s)
  let R := O.filter (fun p => ¬(p=3 ∨ p=s))
  let B := R.filter (fun p => 128*(a+1) ≤ shifted n p)
  let G := R.filter (fun p => ¬128*(a+1) ≤ shifted n p)
  let D := G.image (shifted n)
  have ss : 3 ≤ s := by have := sp.two_le; omega
  have aa : 0<(a:ℚ)+1 := by positivity
  have csub : C⊆{3,s} := by intro p m; simpa using (Finset.mem_filter.mp m).2
  let g := fun p : ℕ => (p:ℚ)/((p:ℚ)+1)
  have factors : (∏p∈({3,s}:Finset ℕ),g p) ≤ ∏p∈C,f p := by
    apply (Finset.prod_le_prod_of_subset_of_le_one (f:=g) csub (fun p _ => by dsimp [g]; positivity)
      (fun p _ _ => by dsimp [g]; apply (div_le_one (by positivity)).mpr; linarith)).trans
    apply Finset.prod_le_prod (fun p _ => by dsimp [g]; positivity)
    intro p m
    have lb : (p:ℚ) ≤ component n p := by exact_mod_cast (oddbase_data h (Finset.mem_filter.mp m).1).2.2.1
    apply (div_le_div_iff₀ (by positivity : (0:ℚ)<p+1) (by positivity : (0:ℚ)<(component n p:ℚ)+1)).mpr
    linarith
  have rc : R.card ≤ a+1 := by
    have count := odd_card_bound h
    rw [←Nat.factorization_def n Nat.prime_two] at count
    have sub : R⊆n.primeFactors.filter (fun p => p≠2) := by
      intro p m; have e := Finset.mem_erase.mp (Finset.mem_filter.mp m).1
      exact Finset.mem_filter.mpr ⟨e.2,e.1⟩
    exact (Finset.card_le_card sub).trans count
  have big : (∑p∈B,(1:ℚ)/shifted n p) ≤ 1/128 := calc
    _ ≤ ∑_p∈B,(1:ℚ)/(128*(a+1)) := Finset.sum_le_sum fun p m => one_div_le_one_div_of_le
      (by positivity) (by exact_mod_cast (Finset.mem_filter.mp m).2)
    _ = (B.card:ℚ)/(128*(a+1)) := by simp [div_eq_mul_inv]
    _ ≤ ((a:ℚ)+1)/(128*(a+1)) := div_le_div_of_nonneg_right
      (by exact_mod_cast (Finset.card_filter_le ..).trans rc) (by positivity)
    _ = _ := by field_simp
  have onG {p : ℕ} (m : p∈G) := small_shift_shape h (by omega) _ small
    (Finset.mem_filter.mp (Finset.mem_filter.mp m).1).1
    (fun x => (Finset.mem_filter.mp (Finset.mem_filter.mp m).1).2 (Or.inr x))
    (fun x => (Finset.mem_filter.mp (Finset.mem_filter.mp m).1).2 (Or.inl x))
    (lt_of_not_ge (Finset.mem_filter.mp m).2)
  have shapes (x : ℕ) (m : x∈D) : ∃j : ℕ, x=2*s^(j+1) ∨ x=4*s^(j+1) := by
    obtain ⟨p,pm,rfl⟩ := Finset.mem_image.mp m; exact (onG pm).1
  have gm {p : ℕ} (m : p∈G) : p∈n.primeFactors :=
    (Finset.mem_erase.mp (Finset.mem_filter.mp (Finset.mem_filter.mp m).1).1).2
  have inj : Set.InjOn (shifted n) (G:Set ℕ) := fun p pm q qm eq =>
    OMA.R_Erdos1052_erdos_1052_R4.injOn_ppow n (gm pm) (gm qm) (Nat.add_right_cancel eq)
  have sumD : (∑x∈D,(1:ℚ)/x)=(∑p∈G,(1:ℚ)/shifted n p) := Finset.sum_image inj
  have sumR : (∑p∈B,(1:ℚ)/shifted n p)+(∑p∈G,(1:ℚ)/shifted n p)=∑p∈R,(1:ℚ)/shifted n p :=
    Finset.sum_filter_add_sum_filter_not ..
  have loss := inverse_product_loss R (component n)
  have lower : 1-(∑p∈R,(1:ℚ)/shifted n p) ≤ ∏p∈R,f p := by
    simpa only [shifted,Nat.cast_add,Nat.cast_one] using loss
  have upper := (odd_inverse_product_bounds h).1
  change (∏p∈O,f p) ≤ (1+1/(2:ℚ)^a)/2 at upper
  have cap := one_div_le_one_div_of_le (by norm_num : (0:ℚ)<256)
    (show (256:ℚ) ≤ 2^a from (by norm_num : (256:ℚ)=2^8) ▸ pow_le_pow_right₀ (by norm_num) ha)
  have eqprod : (∏p∈C,f p)*(∏p∈R,f p)=∏p∈O,f p := Finset.prod_filter_mul_prod_filter_not ..
  have rn : 0 ≤ ∏p∈R,f p := Finset.prod_nonneg (fun p _ => by dsimp [f]; positivity)
  by_cases s3 : s=3
  · subst s
    have cm : (3:ℚ)/4 ≤ ∏p∈C,f p := by norm_num [g] at factors ⊢; exact factors
    have missed : 6∉D ∨ 12∉D := by
      by_contra! both
      have seedFrom {t : ℕ} (pr : t.Prime) (m : t+1∈D) : t∣2^a+1 := by
        obtain ⟨p,pm,eq⟩ := Finset.mem_image.mp m
        have val : component n p=t := Nat.add_right_cancel eq
        have pp := Nat.prime_of_mem_primeFactors (gm pm)
        have pow := pp.factorization_pos_of_dvd h.2.ne' (Nat.dvd_of_mem_primeFactors (gm pm))
        have dd : p∣t := val ▸ dvd_pow_self p pow.ne'
        have same := (Nat.prime_dvd_prime_iff_eq pp pr).mp dd
        exact same ▸ (onG pm).2
      exact five_eleven_incompatible a ⟨seedFrom (by decide : Nat.Prime 5) both.1,
        seedFrom (by decide : Nat.Prime 11) both.2⟩
    have gap {x : ℕ} (notin : x∉D) (forme : x=6 ∨ x=12) : (∑x∈D,(1:ℚ)/x) ≤ 7/24 := by
      have sh := shift_series (insert x D) (s:=3) (by decide) (fun z m => by
        rcases Finset.mem_insert.mp m with rfl|mm
        · exact ⟨0,by simpa using forme⟩
        · exact shapes z mm)
      rw [Finset.sum_insert notin] at sh
      rcases forme with rfl|rfl <;> norm_num [one_div] at sh ⊢ <;> linarith
    have gd := missed.elim (fun m => gap m (Or.inl rfl)) (fun m => gap m (Or.inr rfl))
    have rest : (1:ℚ)-1/128-7/24 ≤ ∏p∈R,f p := by linarith
    have endp := mul_le_mul_of_nonneg_right cm rn
    rw [eqprod] at endp
    linarith
  · have sf : 5 ≤ s := by
      by_contra! up; interval_cases s <;> first | decide | contradiction
    have cf : (5:ℚ)/8 ≤ ∏p∈C,f p := by
      apply le_trans _ factors
      rw [Finset.prod_pair (Ne.symm s3)]
      dsimp [g]
      have z : (5:ℚ) ≤ s := by exact_mod_cast sf
      have val : (5:ℚ)/6 ≤ (s:ℚ)/(s+1) := (le_div_iff₀ (by positivity)).mpr (by linarith)
      norm_num; linarith
    have z : (5:ℚ) ≤ s := by exact_mod_cast sf
    have den : (16:ℚ) ≤ 4*((s:ℚ)-1) := by linarith
    have gd := (shift_series D ss shapes).trans (div_le_div_of_nonneg_left (by norm_num) (by norm_num : (0:ℚ)<16) den)
    have rest : (1:ℚ)-1/128-3/16 ≤ ∏p∈R,f p := by linarith
    have endp := mul_le_mul_of_nonneg_right cf rn
    rw [eqprod] at endp
    linarith

/-- Once the binary exponent is at least eight, the quotient of the odd part
by the binary seed has two distinct prime divisors below 128(a+1). -/
theorem two_small_primes_in_seed_quotient {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (ha : 8 ≤ n.factorization 2) :
    2 ≤ ((seedQuotient n).primeFactors.filter (fun p => p<128*(n.factorization 2+1))).card := by
  classical
  let S := (seedQuotient n).primeFactors.filter (fun p => p<128*(n.factorization 2+1))
  change 2 ≤ S.card
  by_contra! few
  have not2 := (quotient_data h (by omega)).2.2.1
  by_cases someS : S.Nonempty
  · obtain ⟨s,sm⟩ := someS
    have sf := (Finset.mem_filter.mp sm).1
    apply small_cofactor_contradiction h ha (Nat.prime_of_mem_primeFactors sf)
      (fun eq => not2 (eq ▸ Nat.dvd_of_mem_primeFactors sf))
    intro p pf range
    exact Finset.card_le_one.mp (by omega : S.card ≤ 1) _ (Finset.mem_filter.mpr ⟨pf,range⟩) _ sm
  · exact small_cofactor_contradiction h ha (s:=3) (by decide) (by decide)
      (fun p pf range => (someS ⟨p,Finset.mem_filter.mpr ⟨pf,range⟩⟩).elim)

private lemma odd_weight_identity {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (ha : 0<n.factorization 2) :
    (∑p∈oddBases n,(shifted n p).factorization 2)=n.factorization 2+1 := by
  obtain ⟨_,up,no2,eq⟩ := quotient_data h ha
  have weight := congrArg (fun m : ℕ => m.factorization 2) eq
  rw [Nat.factorization_prod (fun p _ => Nat.succ_ne_zero (component n p)),Finsupp.finsetSum_apply,
    Nat.factorization_mul (pow_ne_zero _ (by decide)) up.ne',Finsupp.add_apply,
    Nat.factorization_pow_self Nat.prime_two,Nat.factorization_eq_zero_of_not_dvd no2,add_zero] at weight
  exact weight

/-- Seed primes contribute at most two each to the binary exponent. Every
other contribution is bounded by the valuation of p+1 at a prime of the
odd cofactor. All multiplicities in n are allowed. -/
theorem binary_weight_from_seed_quotient {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (ha : 0<n.factorization 2) :
    n.factorization 2+1 ≤ 2*(2^n.factorization 2+1:ℕ).primeFactors.card+
      ∑p∈(seedQuotient n).primeFactors,(p+1).factorization 2 := by
  let a := n.factorization 2
  let O := oddBases n
  let U := (seedQuotient n).primeFactors
  let I := O.filter (fun p => p∉U)
  let J := O.filter (fun p => ¬p∉U)
  let b := fun p => (shifted n p).factorization 2
  have weight := odd_weight_identity h ha
  have split : (∑p∈I,b p)+(∑p∈J,b p)=∑p∈O,b p := Finset.sum_filter_add_sum_filter_not ..
  have sub : I⊆(2^a+1:ℕ).primeFactors := by
    intro p m; obtain ⟨pm,nm⟩ := Finset.mem_filter.mp m
    exact Nat.mem_primeFactors.mpr ⟨(oddbase_data h pm).1,oddbase_seed h ha pm nm,Nat.succ_ne_zero _⟩
  have left : (∑p∈I,b p) ≤ 2*(2^a+1:ℕ).primeFactors.card := calc
    _ ≤ ∑_p∈I,2 := Finset.sum_le_sum fun p m => by
      obtain ⟨pm,nm⟩ := Finset.mem_filter.mp m
      exact seed_weight_le_two (oddbase_data h pm).1 (oddbase_data h pm).2.1 (oddbase_seed h ha pm nm)
    _ ≤ _ := by simpa [mul_comm] using Nat.mul_le_mul_right 2 (Finset.card_le_card sub)
  have right : (∑p∈J,b p) ≤ ∑p∈U,(p+1).factorization 2 := calc
    _ ≤ ∑p∈J,(p+1).factorization 2 := Finset.sum_le_sum fun p m => by
      have pm := (Finset.mem_filter.mp m).1
      exact shifted_weight_le ((oddbase_data h pm).1.odd_of_ne_two (oddbase_data h pm).2.1)
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (fun p m => not_not.mp (Finset.mem_filter.mp m).2) (fun _ _ _ => Nat.zero_le _)
  change (∑p∈O,b p)=a+1 at weight
  exact (split.trans weight) ▸ Nat.add_le_add left right

private lemma seed_prime_count {a : ℕ} (ha : 0<a) :
    (2^a+1:ℕ).primeFactors.card ≤ 5+(a+1)/4 := by
  let S := (2^a+1:ℕ).primeFactors
  let L := S.filter (fun p => 16 ≤ p)
  let B := S.filter (fun p => ¬16 ≤ p)
  have even : 2∣2^a := dvd_pow_self 2 ha.ne'
  have sub : B⊆({3,5,7,11,13}:Finset ℕ) := by
    intro p m; obtain ⟨f,no⟩ := Finset.mem_filter.mp m
    have pr := Nat.prime_of_mem_primeFactors f
    have dv := Nat.dvd_of_mem_primeFactors f
    change p∣2^a+1 at dv
    have p2 : p≠2 := by rintro rfl; omega
    interval_cases p <;> first | decide | contradiction
  have bc := (Finset.card_le_card sub).trans (by decide : ({3,5,7,11,13}:Finset ℕ).card ≤ 5)
  have dd := Finset.prod_primes_dvd (2^a+1) (s:=L) (fun p hp => (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1).prime)
    (fun p hp => Nat.dvd_of_mem_primeFactors (Finset.mem_filter.mp hp).1)
  have low : 2^(4*L.card) ≤ 2^a+1 := calc
    _ = ∏_p∈L,16 := by rw [pow_mul,Finset.prod_const]; norm_num
    _ ≤ ∏p∈L,p := Finset.prod_le_prod' fun p m => (Finset.mem_filter.mp m).2
    _ ≤ _ := Nat.le_of_dvd (Nat.succ_pos _) dd
  have top : 2^a+1 ≤ 2^(a+1) := by rw [pow_succ]; have := Nat.one_le_pow a 2 (by decide); omega
  have ex := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp (low.trans top)
  have count : L.card+B.card=S.card := Finset.card_filter_add_card_filter_not ..
  change S.card ≤ _
  omega

private lemma exp_dominates_cut {a : ℕ} (ha : 160 ≤ a) : 128*(a+1) ≤ 2^(a/8) := by
  have aux (k : ℕ) (hk : 20 ≤ k) : 128*(8*k+8) ≤ 2^k := by
    induction k, hk using Nat.le_induction with
    | base => decide
    | succ k hk ih => rw [pow_succ]; omega
  exact (show 128*(a+1) ≤ 128*(8*(a/8)+8) by omega).trans (aux _ (by omega))

private lemma binary_cap_with_two {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (few : (seedQuotient n).primeFactors.card ≤ 2) : n.factorization 2 ≤ 75 := by
  let a := n.factorization 2
  let U := (seedQuotient n).primeFactors
  by_cases ha : 8 ≤ a
  · have count := two_small_primes_in_seed_quotient h ha
    have all : U.filter (fun p => p<128*(a+1))=U := Finset.eq_of_subset_of_card_le (Finset.filter_subset ..) (few.trans count)
    have small (p : ℕ) (m : p∈U) : p+1 ≤ 128*(a+1) := (Finset.mem_filter.mp (show p∈U.filter (fun q => q<128*(a+1)) by rw [all]; exact m)).2
    have seed := seed_prime_count (a:=a) (by omega)
    have budget := binary_weight_from_seed_quotient h (show 0<a by omega)
    change a+1 ≤ 2*(2^a+1:ℕ).primeFactors.card+∑p∈U,(p+1).factorization 2 at budget
    have sum (k : ℕ) (bk : ∀p∈U, (p+1).factorization 2 ≤ k) : (∑p∈U,(p+1).factorization 2) ≤ 2*k := by
      apply (Finset.sum_le_sum bk).trans
      simpa using Nat.mul_le_mul_right k few
    have pow (p : ℕ) : 2^((p+1).factorization 2) ≤ p+1 := Nat.le_of_dvd (Nat.succ_pos p) (Nat.ordProj_dvd ..)
    have below : a<160 := by
      by_contra! big
      have cap := sum (a/8) (fun p pm => (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp
        ((pow p).trans ((small p pm).trans (exp_dominates_cut big))))
      omega
    have cap := sum 14 (fun p pm => by
      have lt : 2^((p+1).factorization 2)<2^15 := (pow p).trans_lt ((small p pm).trans_lt (by norm_num; omega))
      have v := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp lt
      omega)
    change a ≤ 75
    omega
  · change a ≤ 75; omega


private lemma seed_factor_list {L : List (ℕ × ℕ)} {q : ℕ} (hq : q.Prime)
    (hp : ∀ t ∈ L, Nat.Prime t.1)
    (hd : q ∣ (L.map (fun t => t.1^t.2)).prod) : q ∈ L.map Prod.fst := by
  induction L with
  | nil => exact (hq.not_dvd_one hd).elim
  | cons t L ih =>
    simp only [List.map_cons, List.prod_cons] at hd
    rcases hq.dvd_mul.mp hd with h | h
    · exact List.mem_cons.mpr (Or.inl ((Nat.prime_dvd_prime_iff_eq hq
        (hp t (by simp))).mp (hq.dvd_of_dvd_pow h)))
    · exact List.mem_cons.mpr (Or.inr (ih (fun x hx => hp x (by simp [hx])) h))

private lemma certify_seed_prime {n g : ℕ} (L : List (ℕ × ℕ))
    (eqn : n-1 = (L.map (fun t => t.1^t.2)).prod)
    (primes : ∀ t ∈ L, Nat.Prime t.1)
    (binary : ∀ k, (g : ZMod n)^k = npowBinRecAuto k (g : ZMod n))
    (one : npowBinRecAuto (n-1) (g : ZMod n) = 1)
    (rest : L.all (fun t => decide (npowBinRecAuto ((n-1)/t.1) (g : ZMod n) ≠ 1)) = true) :
    Nat.Prime n := by
  apply lucas_primality n (g : ZMod n) ((binary _).trans one)
  intro q hq hd
  rw [eqn] at hd
  obtain ⟨t,ht,eq⟩ := List.mem_map.mp (seed_factor_list hq primes hd)
  rw [← eq, binary]
  exact of_decide_eq_true (List.all_eq_true.mp rest t ht)

set_option maxRecDepth 30000 in
private lemma seed_prime_14449 : Nat.Prime 14449 := by
  apply certify_seed_prime (g:=22) [(2,4),(3,1),(7,1),(43,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 43)
  · intro k; change npowRecAuto k ((22 : ℕ) : ZMod 14449) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_17449 : Nat.Prime 17449 := by
  apply certify_seed_prime (g:=14) [(2,3),(3,1),(727,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 727)
  · intro k; change npowRecAuto k ((14 : ℕ) : ZMod 17449) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_20857 : Nat.Prime 20857 := by
  apply certify_seed_prime (g:=10) [(2,3),(3,1),(11,1),(79,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 11)
    · exact (by norm_num1 : Nat.Prime 79)
  · intro k; change npowRecAuto k ((10 : ℕ) : ZMod 20857) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_26317 : Nat.Prime 26317 := by
  apply certify_seed_prime (g:=6) [(2,2),(3,2),(17,1),(43,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 17)
    · exact (by norm_num1 : Nat.Prime 43)
  · intro k; change npowRecAuto k ((6 : ℕ) : ZMod 26317) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_38737 : Nat.Prime 38737 := by
  apply certify_seed_prime (g:=5) [(2,4),(3,2),(269,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 269)
  · intro k; change npowRecAuto k ((5 : ℕ) : ZMod 38737) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_43691 : Nat.Prime 43691 := by
  apply certify_seed_prime (g:=6) [(2,1),(5,1),(17,1),(257,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 17)
    · exact (by norm_num1 : Nat.Prime 257)
  · intro k; change npowRecAuto k ((6 : ℕ) : ZMod 43691) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_61681 : Nat.Prime 61681 := by
  apply certify_seed_prime (g:=29) [(2,4),(3,1),(5,1),(257,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 257)
  · intro k; change npowRecAuto k ((29 : ℕ) : ZMod 61681) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_65537 : Nat.Prime 65537 := by
  apply certify_seed_prime (g:=3) [(2,16)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl
    · exact (by norm_num1 : Nat.Prime 2)
  · intro k; change npowRecAuto k ((3 : ℕ) : ZMod 65537) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_86171 : Nat.Prime 86171 := by
  apply certify_seed_prime (g:=7) [(2,1),(5,1),(7,1),(1231,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 1231)
  · intro k; change npowRecAuto k ((7 : ℕ) : ZMod 86171) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_87211 : Nat.Prime 87211 := by
  apply certify_seed_prime (g:=13) [(2,1),(3,3),(5,1),(17,1),(19,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 17)
    · exact (by norm_num1 : Nat.Prime 19)
  · intro k; change npowRecAuto k ((13 : ℕ) : ZMod 87211) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_116131 : Nat.Prime 116131 := by
  apply certify_seed_prime (g:=2) [(2,1),(3,1),(5,1),(7,2),(79,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 79)
  · intro k; change npowRecAuto k ((2 : ℕ) : ZMod 116131) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_174763 : Nat.Prime 174763 := by
  apply certify_seed_prime (g:=17) [(2,1),(3,2),(7,1),(19,1),(73,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 19)
    · exact (by norm_num1 : Nat.Prime 73)
  · intro k; change npowRecAuto k ((17 : ℕ) : ZMod 174763) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_525313 : Nat.Prime 525313 := by
  apply certify_seed_prime (g:=5) [(2,10),(3,3),(19,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 19)
  · intro k; change npowRecAuto k ((5 : ℕ) : ZMod 525313) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_2796203 : Nat.Prime 2796203 := by
  apply certify_seed_prime (g:=5) [(2,1),(23,1),(89,1),(683,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 23)
    · exact (by norm_num1 : Nat.Prime 89)
    · exact (by norm_num1 : Nat.Prime 683)
  · intro k; change npowRecAuto k ((5 : ℕ) : ZMod 2796203) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_2991673 : Nat.Prime 2991673 := by
  apply certify_seed_prime (g:=7) [(2,3),(3,2),(37,1),(1123,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 37)
    · exact (by norm_num1 : Nat.Prime 1123)
  · intro k; change npowRecAuto k ((7 : ℕ) : ZMod 2991673) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_3033169 : Nat.Prime 3033169 := by
  apply certify_seed_prime (g:=7) [(2,4),(3,1),(29,1),(2179,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 29)
    · exact (by norm_num1 : Nat.Prime 2179)
  · intro k; change npowRecAuto k ((7 : ℕ) : ZMod 3033169) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_6700417 : Nat.Prime 6700417 := by
  apply certify_seed_prime (g:=5) [(2,7),(3,1),(17449,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact seed_prime_17449
  · intro k; change npowRecAuto k ((5 : ℕ) : ZMod 6700417) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_15790321 : Nat.Prime 15790321 := by
  apply certify_seed_prime (g:=19) [(2,4),(3,2),(5,1),(7,1),(13,1),(241,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 13)
    · exact (by norm_num1 : Nat.Prime 241)
  · intro k; change npowRecAuto k ((19 : ℕ) : ZMod 15790321) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_18837001 : Nat.Prime 18837001 := by
  apply certify_seed_prime (g:=19) [(2,3),(3,2),(5,3),(7,1),(13,1),(23,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 13)
    · exact (by norm_num1 : Nat.Prime 23)
  · intro k; change npowRecAuto k ((19 : ℕ) : ZMod 18837001) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_22366891 : Nat.Prime 22366891 := by
  apply certify_seed_prime (g:=3) [(2,1),(3,2),(5,1),(7,1),(13,1),(2731,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 13)
    · exact (by norm_num1 : Nat.Prime 2731)
  · intro k; change npowRecAuto k ((3 : ℕ) : ZMod 22366891) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_25781083 : Nat.Prime 25781083 := by
  apply certify_seed_prime (g:=5) [(2,1),(3,1),(37,1),(116131,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 37)
    · exact seed_prime_116131
  · intro k; change npowRecAuto k ((5 : ℕ) : ZMod 25781083) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_715827883 : Nat.Prime 715827883 := by
  apply certify_seed_prime (g:=5) [(2,1),(3,1),(7,1),(11,1),(31,1),(151,1),(331,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 11)
    · exact (by norm_num1 : Nat.Prime 31)
    · exact (by norm_num1 : Nat.Prime 151)
    · exact (by norm_num1 : Nat.Prime 331)
  · intro k; change npowRecAuto k ((5 : ℕ) : ZMod 715827883) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_2931542417 : Nat.Prime 2931542417 := by
  apply certify_seed_prime (g:=3) [(2,4),(11,1),(1913,1),(8707,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 11)
    · exact (by norm_num1 : Nat.Prime 1913)
    · exact (by norm_num1 : Nat.Prime 8707)
  · intro k; change npowRecAuto k ((3 : ℕ) : ZMod 2931542417) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_4278255361 : Nat.Prime 4278255361 := by
  apply certify_seed_prime (g:=23) [(2,8),(3,1),(5,1),(17,1),(65537,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 5)
    · exact (by norm_num1 : Nat.Prime 17)
    · exact seed_prime_65537
  · intro k; change npowRecAuto k ((23 : ℕ) : ZMod 4278255361) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_8831418697 : Nat.Prime 8831418697 := by
  apply certify_seed_prime (g:=15) [(2,3),(3,2),(41,1),(2991673,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 41)
    · exact seed_prime_2991673
  · intro k; change npowRecAuto k ((15 : ℕ) : ZMod 8831418697) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

set_option maxRecDepth 30000 in
private lemma seed_prime_2932031007403 : Nat.Prime 2932031007403 := by
  apply certify_seed_prime (g:=3) [(2,1),(3,1),(7,2),(43,1),(127,1),(337,1),(5419,1)] (by decide +kernel)
  · intro t ht
    simp only [List.mem_cons,List.not_mem_nil,or_false] at ht
    rcases ht with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact (by norm_num1 : Nat.Prime 2)
    · exact (by norm_num1 : Nat.Prime 3)
    · exact (by norm_num1 : Nat.Prime 7)
    · exact (by norm_num1 : Nat.Prime 43)
    · exact (by norm_num1 : Nat.Prime 127)
    · exact (by norm_num1 : Nat.Prime 337)
    · exact (by norm_num1 : Nat.Prime 5419)
  · intro k; change npowRecAuto k ((3 : ℕ) : ZMod 2932031007403) = _; rw [npowRec_eq_npowBinRec]
  · decide +kernel
  · decide +kernel

private def seedRow : ℕ → Finset (ℕ × ℕ)
  | 5 => {(3,1),(11,1)}
  | 6 => {(5,1),(13,1)}
  | 7 => {(3,1),(43,1)}
  | 8 => {(257,1)}
  | 9 => {(3,3),(19,1)}
  | 10 => {(5,2),(41,1)}
  | 11 => {(3,1),(683,1)}
  | 12 => {(17,1),(241,1)}
  | 13 => {(3,1),(2731,1)}
  | 14 => {(5,1),(29,1),(113,1)}
  | 15 => {(3,2),(11,1),(331,1)}
  | 16 => {(65537,1)}
  | 17 => {(3,1),(43691,1)}
  | 18 => {(5,1),(13,1),(37,1),(109,1)}
  | 19 => {(3,1),(174763,1)}
  | 20 => {(17,1),(61681,1)}
  | 21 => {(3,2),(43,1),(5419,1)}
  | 22 => {(5,1),(397,1),(2113,1)}
  | 23 => {(3,1),(2796203,1)}
  | 24 => {(97,1),(257,1),(673,1)}
  | 25 => {(3,1),(11,1),(251,1),(4051,1)}
  | 26 => {(5,1),(53,1),(157,1),(1613,1)}
  | 27 => {(3,4),(19,1),(87211,1)}
  | 28 => {(17,1),(15790321,1)}
  | 29 => {(3,1),(59,1),(3033169,1)}
  | 30 => {(5,2),(13,1),(41,1),(61,1),(1321,1)}
  | 31 => {(3,1),(715827883,1)}
  | 32 => {(641,1),(6700417,1)}
  | 33 => {(3,2),(67,1),(683,1),(20857,1)}
  | 34 => {(5,1),(137,1),(953,1),(26317,1)}
  | 35 => {(3,1),(11,1),(43,1),(281,1),(86171,1)}
  | 36 => {(17,1),(241,1),(433,1),(38737,1)}
  | 37 => {(3,1),(1777,1),(25781083,1)}
  | 38 => {(5,1),(229,1),(457,1),(525313,1)}
  | 39 => {(3,2),(2731,1),(22366891,1)}
  | 40 => {(257,1),(4278255361,1)}
  | 41 => {(3,1),(83,1),(8831418697,1)}
  | 42 => {(5,1),(13,1),(29,1),(113,1),(1429,1),(14449,1)}
  | 43 => {(3,1),(2932031007403,1)}
  | 44 => {(17,1),(353,1),(2931542417,1)}
  | 45 => {(3,3),(11,1),(19,1),(331,1),(18837001,1)}
  | _ => ∅

private abbrev seedPool : Finset ℕ := {3,5,11,13,17,19,29,37,41,43,53,59,61,67,83,97,109,113,137,157,229,241,251,257,281,331,353,397,433,457,641,673,683,953,1321,1429,1613,1777,2113,2731,4051,5419,14449,20857,26317,38737,43691,61681,65537,86171,87211,174763,525313,2796203,3033169,6700417,15790321,18837001,22366891,25781083,715827883,2931542417,4278255361,8831418697,2932031007403}

private abbrev seedGroup0 : Finset ℕ := {3,5,11,13,17,19,29,37,41,43}
private lemma seed_group_prime_0 {p : ℕ} (m : p∈seedGroup0) : p.Prime := by
  simp only [seedGroup0,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1

private abbrev seedGroup1 : Finset ℕ := {53,59,61,67,83,97,109,113,137,157}
private lemma seed_group_prime_1 {p : ℕ} (m : p∈seedGroup1) : p.Prime := by
  simp only [seedGroup1,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1

private abbrev seedGroup2 : Finset ℕ := {229,241,251,257,281,331,353,397,433,457}
private lemma seed_group_prime_2 {p : ℕ} (m : p∈seedGroup2) : p.Prime := by
  simp only [seedGroup2,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1

private abbrev seedGroup3 : Finset ℕ := {641,673,683,953,1321,1429,1613,1777,2113,2731}
private lemma seed_group_prime_3 {p : ℕ} (m : p∈seedGroup3) : p.Prime := by
  simp only [seedGroup3,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1
  · norm_num1

private abbrev seedGroup4 : Finset ℕ := {4051,5419,14449,20857,26317,38737,43691,61681,65537,86171}
private lemma seed_group_prime_4 {p : ℕ} (m : p∈seedGroup4) : p.Prime := by
  simp only [seedGroup4,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · norm_num1
  · norm_num1
  · exact seed_prime_14449
  · exact seed_prime_20857
  · exact seed_prime_26317
  · exact seed_prime_38737
  · exact seed_prime_43691
  · exact seed_prime_61681
  · exact seed_prime_65537
  · exact seed_prime_86171

private abbrev seedGroup5 : Finset ℕ := {87211,174763,525313,2796203,3033169,6700417,15790321,18837001,22366891,25781083}
private lemma seed_group_prime_5 {p : ℕ} (m : p∈seedGroup5) : p.Prime := by
  simp only [seedGroup5,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact seed_prime_87211
  · exact seed_prime_174763
  · exact seed_prime_525313
  · exact seed_prime_2796203
  · exact seed_prime_3033169
  · exact seed_prime_6700417
  · exact seed_prime_15790321
  · exact seed_prime_18837001
  · exact seed_prime_22366891
  · exact seed_prime_25781083

private abbrev seedGroup6 : Finset ℕ := {715827883,2931542417,4278255361,8831418697,2932031007403}
private lemma seed_group_prime_6 {p : ℕ} (m : p∈seedGroup6) : p.Prime := by
  simp only [seedGroup6,Finset.mem_insert,Finset.mem_singleton] at m
  rcases m with rfl | rfl | rfl | rfl | rfl
  · exact seed_prime_715827883
  · exact seed_prime_2931542417
  · exact seed_prime_4278255361
  · exact seed_prime_8831418697
  · exact seed_prime_2932031007403

private lemma listed_seed_prime {p : ℕ} (m : p∈seedPool) : p.Prime := by
  have parts := (by decide +kernel : ∀q∈seedPool,q∈seedGroup0 ∨ q∈seedGroup1 ∨ q∈seedGroup2 ∨ q∈seedGroup3 ∨ q∈seedGroup4 ∨ q∈seedGroup5 ∨ q∈seedGroup6) p m
  rcases parts with m | m | m | m | m | m | m
  · exact seed_group_prime_0 m
  · exact seed_group_prime_1 m
  · exact seed_group_prime_2 m
  · exact seed_group_prime_3 m
  · exact seed_group_prime_4 m
  · exact seed_group_prime_5 m
  · exact seed_group_prime_6 m

set_option maxHeartbeats 1600000 in
private lemma seed_rows_checked : ∀a∈Finset.Icc 5 45,
    2^a+1=(∏t∈seedRow a,t.1^t.2) ∧ (∀t∈seedRow a,t.1∈seedPool) ∧
    ∀t∈seedRow a,∀s∈seedRow a,t.1=s.1 → t=s := by decide +kernel

private abbrev listedBlocks (a : ℕ) := (seedRow a).image (fun t => t.1^t.2)

private abbrev smallSeedPrimes (a : ℕ) :=
  (Finset.range 32).filter (fun p => p.Prime ∧ p∣2^a+1)

private lemma seed_sieve (a : ℕ) :
    (2^a+1:ℕ).primeFactors.card ≤ (smallSeedPrimes a).card+(a+1)/5 := by
  let S := (2^a+1:ℕ).primeFactors
  let L := S.filter (fun p => 32≤p)
  let B := S.filter (fun p => ¬32≤p)
  have sub : B⊆smallSeedPrimes a := by
    intro p m; obtain ⟨f,cut⟩ := Finset.mem_filter.mp m
    exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega),Nat.prime_of_mem_primeFactors f,Nat.dvd_of_mem_primeFactors f⟩
  have bc := Finset.card_le_card sub
  have dd := Finset.prod_primes_dvd (2^a+1) (s:=L) (fun p hp => (Nat.prime_of_mem_primeFactors (Finset.mem_filter.mp hp).1).prime)
    (fun p hp => Nat.dvd_of_mem_primeFactors (Finset.mem_filter.mp hp).1)
  have low : 2^(5*L.card)≤2^a+1 := calc
    _ = ∏_p∈L,32 := by rw [pow_mul,Finset.prod_const]; norm_num
    _ ≤ ∏p∈L,p := Finset.prod_le_prod' fun p m => (Finset.mem_filter.mp m).2
    _ ≤ _ := Nat.le_of_dvd (Nat.succ_pos _) dd
  have top : 2^a+1≤2^(a+1) := by rw [pow_succ]; have := Nat.one_le_pow a 2 (by decide); omega
  have ex := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp (low.trans top)
  have count : L.card+B.card=S.card := Finset.card_filter_add_card_filter_not ..
  change S.card≤_
  omega

set_option maxRecDepth 30000 in
set_option maxHeartbeats 5000000 in
private lemma sieve_excludes_high : ∀ a∈Finset.Icc 46 75,
    2*((smallSeedPrimes a).card+(a+1)/5)+26<a+1 := by decide +kernel

private lemma binary_cap_forty_five {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (few : (seedQuotient n).primeFactors.card≤2) : n.factorization 2≤45 := by
  let a := n.factorization 2
  let U := (seedQuotient n).primeFactors
  have cap : a≤75 := binary_cap_with_two h few
  by_contra! big
  change 45<a at big
  have count := two_small_primes_in_seed_quotient h (show 8≤a by omega)
  have all : U.filter (fun p => p<128*(a+1))=U := Finset.eq_of_subset_of_card_le (Finset.filter_subset ..) (few.trans count)
  have bound (p : ℕ) (m : p∈U) : (p+1).factorization 2≤13 := by
    have cut : p<128*(a+1) := (Finset.mem_filter.mp (show p∈U.filter (fun q => q<128*(a+1)) by rw [all]; exact m)).2
    have pw := Nat.le_of_dvd (Nat.succ_pos p) (Nat.ordProj_dvd (p+1) 2)
    change 2^((p+1).factorization 2)≤p+1 at pw
    have lt : 2^((p+1).factorization 2)<2^14 := pw.trans_lt (by norm_num; omega)
    have ord := (Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp lt
    omega
  have sum : (∑p∈U,(p+1).factorization 2)≤26 := (Finset.sum_le_sum bound).trans
    (by simpa using Nat.mul_le_mul_right 13 few)
  have bud := binary_weight_from_seed_quotient h (show 0<a by omega)
  change a+1≤2*(2^a+1:ℕ).primeFactors.card+∑p∈U,(p+1).factorization 2 at bud
  have sieve := seed_sieve a
  have ex := sieve_excludes_high a (Finset.mem_Icc.mpr ⟨big,cap⟩)
  omega

private def seedBlocks (a : ℕ) : Finset ℕ :=
  let z : ℕ := 2^a+1
  z.primeFactors.image (fun p => p^z.factorization p)

private lemma seed_blocks_listed (a : ℕ) (valid : a∈Finset.Icc 5 45) : seedBlocks a⊆listedBlocks a := by
  classical
  obtain ⟨prod,pr,distinct⟩ := seed_rows_checked a valid
  intro x xm
  obtain ⟨p,pf,rfl⟩ := Finset.mem_image.mp xm
  have pp := Nat.prime_of_mem_primeFactors pf
  have dv := Nat.dvd_of_mem_primeFactors pf
  rw [prod] at dv
  obtain ⟨t,tm,pd⟩ := (pp.prime.dvd_finsetProd_iff _).mp dv
  have base := (Nat.prime_dvd_prime_iff_eq pp (listed_seed_prime (pr t tm))).mp (pp.dvd_of_dvd_pow pd)
  have fact : (2^a+1:ℕ).factorization p=t.2 := by
    rw [prod,Nat.factorization_prod (fun q qm => pow_ne_zero _ (listed_seed_prime (pr q qm)).ne_zero),Finsupp.finsetSum_apply]
    rw [Finset.sum_eq_single_of_mem t tm (fun q qm ne => Nat.factorization_eq_zero_of_not_dvd (by
      intro d
      have eq := (Nat.prime_dvd_prime_iff_eq pp (listed_seed_prime (pr q qm))).mp (pp.dvd_of_dvd_pow d)
      exact ne (distinct q qm t tm (eq.symm.trans base))))]
    rw [base,Nat.factorization_pow_self (listed_seed_prime (pr t tm))]
  exact Finset.mem_image.mpr ⟨t,tm,by rw [fact,base]⟩

private def cofactorCandidates (a : ℕ) : Finset ℕ :=
  (listedBlocks a).powerset.biUnion fun T =>
    let r := (2*(2:ℚ)^a/(2^a+1))*(∏p∈T,(p:ℚ)/(p+1))
    (componentProducts 2 3 r).image (fun u => 2^a*(∏p∈T,p)*u)

private lemma remove_known_components (b x y z : ℚ) (bp : 0<b)
    (balance : (1+1/b)*(x*y)=2) (recip : x*z=1) : y=(2*b/(b+1))*z := by
  have bn := ne_of_gt bp
  have bs : b+1≠0 := by linarith
  field_simp [bn,bs] at balance ⊢
  linear_combination z*balance-y*(b+1)*recip

set_option maxHeartbeats 350000 in
private lemma cofactor_candidates_complete {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (valid : n.factorization 2∈Finset.Icc 5 45) (few : (seedQuotient n).primeFactors.card≤2) :
    n∈cofactorCandidates (n.factorization 2) := by
  classical
  let a := n.factorization 2
  let z : ℕ := 2^a+1
  let U := (seedQuotient n).primeFactors
  let O := oddBases n
  let I := O.filter (fun p => p∉U)
  let J := O.filter (fun p => ¬p∉U)
  let w := component n
  let T := I.image w
  let V := J.image w
  let f := fun x : ℕ => 1+1/(x:ℚ)
  let g := fun x : ℕ => (x:ℚ)/(x+1)
  have ha : 0<n.factorization 2 := by have lo := (Finset.mem_Icc.mp valid).1; omega
  obtain ⟨form,up,_,_⟩ := quotient_data h ha
  have two : 2∈n.primeFactors := Nat.mem_primeFactors.mpr ⟨Nat.prime_two,(Nat.prime_two.dvd_iff_one_le_factorization h.2.ne').mpr ha,h.2.ne'⟩
  have sub : T⊆seedBlocks a := by
    intro x xm; obtain ⟨p,pm,rfl⟩ := Finset.mem_image.mp xm
    obtain ⟨om,out⟩ := Finset.mem_filter.mp pm
    obtain ⟨pp,p2,_,_⟩ := oddbase_data h om
    have seed := oddbase_seed h ha om out
    have no : ¬p∣2^a := fun dv => p2 ((Nat.prime_dvd_prime_iff_eq pp Nat.prime_two).mp (pp.dvd_of_dvd_pow dv))
    have noU : ¬p∣seedQuotient n := fun dv => out (Nat.mem_primeFactors.mpr ⟨pp,dv,up.ne'⟩)
    have fact := congrArg (fun m : ℕ => m.factorization p) form
    change n.factorization p=(2^a*z*seedQuotient n).factorization p at fact
    rw [Nat.factorization_mul (by dsimp [z]; positivity) up.ne',Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd noU,add_zero,Nat.factorization_mul (pow_ne_zero _ (by decide)) (Nat.succ_ne_zero _),
      Finsupp.add_apply,Nat.factorization_eq_zero_of_not_dvd no,zero_add] at fact
    exact Finset.mem_image.mpr ⟨p,Nat.mem_primeFactors.mpr ⟨pp,seed,Nat.succ_ne_zero _⟩,congrArg (p^·) fact.symm⟩
  have decomp (v : ℕ→ℚ) : (∏x∈T,v x)*(∏x∈V,v x)=∏p∈O,v (w p) := by
    have inj := OMA.R_Erdos1052_erdos_1052_R4.injOn_ppow n
    have imI : ∏x∈T,v x=∏p∈I,v (w p) := Finset.prod_image (fun p pm q qm eq =>
      inj (Finset.mem_erase.mp (Finset.mem_filter.mp pm).1).2 (Finset.mem_erase.mp (Finset.mem_filter.mp qm).1).2 eq)
    have imJ : ∏x∈V,v x=∏p∈J,v (w p) := Finset.prod_image (fun p pm q qm eq =>
      inj (Finset.mem_erase.mp (Finset.mem_filter.mp pm).1).2 (Finset.mem_erase.mp (Finset.mem_filter.mp qm).1).2 eq)
    rw [imI,imJ]; exact Finset.prod_filter_mul_prod_filter_not ..
  have all := (OMA.R_Erdos1052_erdos_1052_R4.mem_good h (le_refl _)).1.2.2
  rw [Finset.prod_image (OMA.R_Erdos1052_erdos_1052_R4.injOn_ppow n),←Finset.mul_prod_erase _ _ two] at all
  change (1+1/((2^a:ℕ):ℚ))*(∏p∈O,f (w p))=2 at all
  push_cast at all
  rw [←decomp f] at all
  have fg : (∏x∈T,f x)*(∏x∈T,g x)=1 := by
    rw [←Finset.prod_mul_distrib]
    apply Finset.prod_eq_one
    intro x xm; obtain ⟨p,pm,rfl⟩ := Finset.mem_image.mp xm
    have xp : 0<(w p:ℚ) := by exact_mod_cast pow_pos (oddbase_data h (Finset.mem_filter.mp pm).1).1.pos _
    dsimp only [f,g]; field_simp
  have target : (∏x∈V,f x)=(2*(2:ℚ)^a/(2^a+1))*(∏x∈T,g x) :=
    remove_known_components _ _ _ _ (by positivity) all fg
  have count : V.card≤2 := Finset.card_image_le.trans ((Finset.card_le_card
    (show J⊆U from fun _ m => not_not.mp (Finset.mem_filter.mp m).2)).trans few)
  have dat (x : ℕ) (xm : x∈V) : 3≤x ∧ x%2=1 := by
    obtain ⟨p,pm,rfl⟩ := Finset.mem_image.mp xm
    obtain ⟨pp,p2,le,odd⟩ := oddbase_data h (Finset.mem_filter.mp pm).1
    exact ⟨(show 3≤p by have := pp.two_le; omega).trans le,Nat.odd_iff.mp odd⟩
  let r := (2*(2:ℚ)^a/(2^a+1))*(∏x∈T,g x)
  have opt := componentProducts_sound 2 3 r V count (fun x m => by have := (dat x m).1; omega)
    (fun x m => (dat x m).1) (fun x m => (dat x m).2) target
  unfold cofactorCandidates
  refine Finset.mem_biUnion.mpr ⟨T,Finset.mem_powerset.mpr (sub.trans (seed_blocks_listed a valid)),?_⟩
  change n∈(componentProducts 2 3 r).image (fun v => 2^a*(∏x∈T,x)*v)
  refine Finset.mem_image.mpr ⟨∏x∈V,x,opt,?_⟩
  have prod := OMA.R_Erdos1052_erdos_1052_R4.prod_ppow_eq h.2.ne'
  rw [←Finset.mul_prod_erase _ _ two] at prod
  change 2^a*(∏p∈O,w p)=n at prod
  have zprod : (∏x∈T,x)*(∏x∈V,x)=∏p∈O,w p := by
    apply Nat.cast_injective (R:=ℚ)
    push_cast
    exact decomp (fun x => (x:ℚ))
  rw [mul_assoc,zprod,prod]

set_option maxHeartbeats 5000000 in
set_option maxRecDepth 30000 in
private lemma cofactor_enumeration : ∀a∈Finset.Icc 5 45,
    cofactorCandidates a⊆({3168,47520,87360,544896}:Finset ℕ) := by decide +kernel

/-- Complete classification when the odd part after dividing out the
binary seed has at most two distinct prime factors. Their values and their
multiplicities are unrestricted. -/
theorem classify_two_prime_seed_quotient {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (few : (seedQuotient n).primeFactors.card≤2) : n=6 ∨ n=60 ∨ n=90 ∨ n=87360 := by
  by_cases low : n.factorization 2≤4
  · rcases classify_binary_exponent_at_most_four h low with t|t|t <;> tauto
  have hi := binary_cap_forty_five h few
  have inRange : n.factorization 2∈Finset.Icc 5 45 := Finset.mem_Icc.mpr ⟨by omega,hi⟩
  have cand := cofactor_enumeration _ inRange (cofactor_candidates_complete h inRange few)
  have b := OMA.R_Erdos1052_erdos_1052_R4.balance_eq h
  simp only [Finset.mem_insert,Finset.mem_singleton] at cand
  rcases cand with rfl|rfl|rfl|rfl
  · exact ((by decide +kernel : ¬(∏p∈(3168:ℕ).primeFactors,(1+p^(3168:ℕ).factorization p))=2*3168) b).elim
  · exact ((by decide +kernel : ¬(∏p∈(47520:ℕ).primeFactors,(1+p^(47520:ℕ).factorization p))=2*47520) b).elim
  · exact Or.inr (Or.inr (Or.inr rfl))
  · exact ((by decide +kernel : ¬(∏p∈(544896:ℕ).primeFactors,(1+p^(544896:ℕ).factorization p))=2*544896) b).elim

/-- The optimal bound for the binary exponent on the two-prime cofactor
family is six, attained by 87360. -/
theorem binary_exponent_le_six_of_two_prime_seed_quotient {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (few : (seedQuotient n).primeFactors.card≤2) : n.factorization 2≤6 := by
  rcases classify_two_prime_seed_quotient h few with rfl|rfl|rfl|rfl <;> decide +kernel

end
end OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3

theorem OMA.solution :
    OMA.R_Erdos1052_erdos_1052_R1_H2_R3_H2_R1_H3_R1_H2_R1_H2_R1_H2_R1.H1 := by
  refine ⟨0, fun n hn _ha _hd _hrep hcard hlow => ?_⟩
  have hfac : n.factorization 2 ≤ 4 := by
    rw [Nat.factorization_def n Nat.prime_two]
    exact hlow
  rcases OMA.R_Erdos1052_erdos_1052_R4_H1_R2_H2_R3.classify_binary_exponent_at_most_four hn hfac with rfl | rfl | rfl
  · have hno : ¬ (2 < (6 / (2 ^ padicValNat 2 6 * (2 ^ padicValNat 2 6 + 1))).primeFactors.card) := by decide +kernel
    exact (hno hcard).elim
  · have hno : ¬ (2 < (60 / (2 ^ padicValNat 2 60 * (2 ^ padicValNat 2 60 + 1))).primeFactors.card) := by decide +kernel
    exact (hno hcard).elim
  · have hno : ¬ (2 < (90 / (2 ^ padicValNat 2 90 * (2 ^ padicValNat 2 90 + 1))).primeFactors.card) := by decide +kernel
    exact (hno hcard).elim
