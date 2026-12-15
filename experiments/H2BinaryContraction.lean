import FormalConjectures.ErdosProblems.«1052»
import Mathlib

/-! Removing a single seed prime while preserving unitary perfection. -/

namespace BinaryContraction
-- Source: https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos1052.erdos_1052.R2.lean
-- The following unitary-divisor product formula and prime-power factorization
-- lemmas are from @adammcarter's accepted reduction R1 for this problem.
-- Membership in the set of all unitary divisors of n (n itself included).
theorem mem_udiv {n d : ℕ} :
    d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors ↔ d ∣ n ∧ n ≠ 0 ∧ d.Coprime (n / d) := by
  simp [and_assoc]

theorem self_mem_udiv {n : ℕ} (hn : n ≠ 0) :
    n ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors := by
  rw [mem_udiv, Nat.div_self (Nat.pos_of_ne_zero hn)]
  exact ⟨dvd_rfl, hn, Nat.coprime_one_right n⟩

theorem proper_eq_erase (n : ℕ) :
    Erdos1052.properUnitaryDivisors n = (Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors).erase n := by
  ext d
  simp only [Erdos1052.properUnitaryDivisors, Finset.mem_filter, Finset.mem_Ico, Finset.mem_erase,
    Nat.mem_divisors]
  constructor
  · rintro ⟨⟨h1, h2⟩, hd, hc⟩
    exact ⟨h2.ne, ⟨hd, by omega⟩, hc⟩
  · rintro ⟨hne, ⟨hd, hn⟩, hc⟩
    have hd0 : d ≠ 0 := by rintro rfl; exact hn (zero_dvd_iff.mp hd)
    exact ⟨⟨Nat.pos_of_ne_zero hd0,
      lt_of_le_of_ne (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) hd) hne⟩, hd, hc⟩

theorem sum_udiv_eq_sum_proper_add {n : ℕ} (hn : n ≠ 0) :
    ∑ d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors, d =
      (∑ i ∈ Erdos1052.properUnitaryDivisors n, i) + n := by
  rw [proper_eq_erase, Finset.sum_erase_add _ _ (self_mem_udiv hn)]

-- A unitary perfect number is positive and its unitary divisor sum equals 2 * n.
theorem sum_udiv_of_isUnitaryPerfect {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    0 < n ∧ ∑ d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors, d = 2 * n := by
  obtain ⟨hs, hpos⟩ := h
  refine ⟨hpos, ?_⟩
  rw [sum_udiv_eq_sum_proper_add hpos.ne', hs]
  ring

theorem factorization_of_mem_udiv {n d : ℕ}
    (h : d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors) (p : ℕ) :
    d.factorization p = if p ∈ d.primeFactors then n.factorization p else 0 := by
  obtain ⟨hd, hn, hc⟩ := mem_udiv.mp h
  have hd0 : d ≠ 0 := by rintro rfl; exact hn (zero_dvd_iff.mp hd)
  have hq : n / d ≠ 0 :=
    (Nat.div_pos (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) hd) (Nat.pos_of_ne_zero hd0)).ne'
  have hmul : n = d * (n / d) := (Nat.mul_div_cancel' hd).symm
  split_ifs with hp
  · have hpp := Nat.prime_of_mem_primeFactors hp
    have hpd := Nat.dvd_of_mem_primeFactors hp
    have hnd : ¬ p ∣ n / d := by
      intro h'
      have := Nat.dvd_gcd hpd h'
      rw [hc.gcd_eq_one] at this
      exact hpp.not_dvd_one this
    conv_rhs => rw [hmul]
    rw [Nat.factorization_mul hd0 hq, Finsupp.add_apply,
      Nat.factorization_eq_zero_of_not_dvd hnd, add_zero]
  · by_contra h'
    exact hp (Nat.support_factorization d ▸ Finsupp.mem_support_iff.mpr h')

theorem ppart_ne_zero {n : ℕ} {S : Finset ℕ} (hS : S ⊆ n.primeFactors) :
    ∏ p ∈ S, p ^ n.factorization p ≠ 0 :=
  Finset.prod_ne_zero_iff.mpr fun _p hp =>
    pow_ne_zero _ (Nat.prime_of_mem_primeFactors (hS hp)).ne_zero

theorem factorization_ppart {n : ℕ} {S : Finset ℕ} (hS : S ⊆ n.primeFactors) (q : ℕ) :
    (∏ p ∈ S, p ^ n.factorization p).factorization q = if q ∈ S then n.factorization q else 0 := by
  rw [Nat.factorization_prod (fun p hp =>
    pow_ne_zero _ (Nat.prime_of_mem_primeFactors (hS hp)).ne_zero), Finsupp.finsetSum_apply]
  rw [Finset.sum_congr rfl (fun p hp => by
    rw [(Nat.prime_of_mem_primeFactors (hS hp)).factorization_pow, Finsupp.single_apply])]
  exact Finset.sum_ite_eq' S q _

theorem primeFactors_ppart {n : ℕ} {S : Finset ℕ} (hS : S ⊆ n.primeFactors) :
    (∏ p ∈ S, p ^ n.factorization p).primeFactors = S := by
  ext q
  rw [← Nat.support_factorization, Finsupp.mem_support_iff, factorization_ppart hS]
  split_ifs with h
  · simp only [h, iff_true]
    exact Finsupp.mem_support_iff.mp (by rw [Nat.support_factorization]; exact hS h)
  · simp [h]

theorem ppart_mem_udiv {n : ℕ} (hn : n ≠ 0) {S : Finset ℕ} (hS : S ⊆ n.primeFactors) :
    (∏ p ∈ S, p ^ n.factorization p) ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors := by
  have h0 := ppart_ne_zero hS
  have hdvd : (∏ p ∈ S, p ^ n.factorization p) ∣ n := by
    rw [← Nat.factorization_le_iff_dvd h0 hn]
    intro q
    rw [factorization_ppart hS]
    split_ifs <;> simp
  refine mem_udiv.mpr ⟨hdvd, hn, Nat.coprime_of_dvd fun p hp h1 h2 => ?_⟩
  have hq : n / (∏ p ∈ S, p ^ n.factorization p) ≠ 0 :=
    (Nat.div_pos (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) hdvd) (Nat.pos_of_ne_zero h0)).ne'
  have e1 := (hp.dvd_iff_one_le_factorization h0).mp h1
  have e2 := (hp.dvd_iff_one_le_factorization hq).mp h2
  rw [factorization_ppart hS] at e1
  rw [Nat.factorization_div hdvd, Finsupp.tsub_apply, factorization_ppart hS] at e2
  split_ifs at e1 e2 <;> omega

theorem eq_ppart_of_mem_udiv {n d : ℕ}
    (h : d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors) :
    d = ∏ p ∈ d.primeFactors, p ^ n.factorization p := by
  obtain ⟨hd, hn, -⟩ := mem_udiv.mp h
  have hd0 : d ≠ 0 := by rintro rfl; exact hn (zero_dvd_iff.mp hd)
  have hsub := Nat.primeFactors_mono hd hn
  exact Nat.eq_of_factorization_eq hd0 (ppart_ne_zero hsub) fun q => by
    rw [factorization_of_mem_udiv h, factorization_ppart hsub]

-- Product formula: the unitary divisor sum of n is the product of (1 + p^a) over p^a || n.
theorem sum_udiv_eq_prod {n : ℕ} (hn : n ≠ 0) :
    ∑ d ∈ Finset.filter (fun d => Nat.Coprime d (n / d)) n.divisors, d =
      ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
  rw [Finset.prod_one_add]
  exact Finset.sum_nbij' (fun d => d.primeFactors) (fun S => ∏ p ∈ S, p ^ n.factorization p)
    (fun d hd => Finset.mem_powerset.mpr (Nat.primeFactors_mono (mem_udiv.mp hd).1 hn))
    (fun S hS => ppart_mem_udiv hn (Finset.mem_powerset.mp hS))
    (fun d hd => (eq_ppart_of_mem_udiv hd).symm)
    (fun S hS => primeFactors_ppart (Finset.mem_powerset.mp hS))
    (fun d hd => eq_ppart_of_mem_udiv hd)

def sigma (n : ℕ) := ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p)

lemma perfect_iff {n : ℕ} (hn : n ≠ 0) :
    Erdos1052.IsUnitaryPerfect n ↔ sigma n = 2*n := by
  unfold sigma Erdos1052.IsUnitaryPerfect
  rw [← sum_udiv_eq_prod hn, sum_udiv_eq_sum_proper_add hn]
  omega

lemma attach {m p k : ℕ} (hm : m ≠ 0) (hp : p.Prime) (hk : k ≠ 0)
    (h : ¬p ∣ m) : sigma (p^k*m) = (1+p^k)*sigma m := by
  have hn := pow_ne_zero k hp.ne_zero
  have ho : p ∉ m.primeFactors := fun h' => h (Nat.mem_primeFactors.mp h').2.1
  unfold sigma
  rw [Nat.primeFactors_mul hn hm, Nat.primeFactors_prime_pow hk hp,
      Finset.singleton_union, Finset.prod_insert ho, Nat.factorization_mul hn hm]
  simp only [Finsupp.add_apply, Nat.factorization_pow_self hp,
    Nat.factorization_eq_zero_of_not_dvd h, add_zero]
  congr 1
  refine Finset.prod_congr rfl fun q hq => ?_
  have hqp : q ≠ p := by rintro rfl; contradiction
  rw [hp.factorization_pow, Finsupp.single_apply, if_neg (Ne.symm hqp), zero_add]

/-- Remove a simple prime p when the rest of the binary seed is 2^k-1.
The odd cofactor m can have any prime multiplicities. -/
theorem contract {a k p m : ℕ} (ha : 0 < a) (hm : m ≠ 0)
    (ho : ¬2 ∣ m) (hp : p.Prime) (hp2 : p ≠ 2) (hpm : ¬p ∣ m)
    (hs : (2^k-1)*p = 2^(a+k)+1) :
    Erdos1052.IsUnitaryPerfect (p*(2^(a+k)*m)) ↔
    Erdos1052.IsUnitaryPerfect (2^a*m) := by
  have hnd : ¬p ∣ 2^(a+k)*m := by
    intro hv
    rcases hp.dvd_mul.mp hv with h | h
    · exact hp2 ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow h))
    · exact hpm h
  have hsig := attach (k:=1) (by positivity : 2^(a+k)*m ≠ 0) hp (by decide) hnd
  rw [pow_one] at hsig
  rw [perfect_iff (by have := hp.pos; positivity), perfect_iff (by positivity), hsig,
      attach hm Nat.prime_two (by omega) ho, attach hm Nat.prime_two ha.ne' ho]
  have hid : (1+p)*(1+2^(a+k)) = (p*2^k)*(1+2^a) := by
    rw [Nat.sub_mul, one_mul] at hs
    have hl := Nat.le_mul_of_pos_left p (by positivity : 0 < (2:ℕ)^k)
    have hh : 2^k*p = p+(2^(a+k)+1) := by omega
    rw [pow_add] at hh ⊢
    nlinarith
  rw [← mul_assoc, hid, mul_assoc (p*2^k),
      show 2*(p*(2^(a+k)*m)) = (p*2^k)*(2*(2^a*m)) by rw [pow_add]; ring]
  exact mul_right_inj' (by have := hp.pos; positivity)

#print axioms contract
end BinaryContraction

namespace BinaryContraction

lemma pow_residue (a : ℕ) :
    2^a % 9 = (if a%6 = 0 then 1 else if a%6 = 1 then 2 else
      if a%6 = 2 then 4 else if a%6 = 3 then 8 else if a%6 = 4 then 7 else 5) := by
  induction a with
  | zero => decide
  | succ a ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    split_ifs <;> omega

/-- Drop one for a prime seed or two for three times a prime other than 3. -/
def Drop (A B : ℕ) : Prop :=
  0 < B ∧ ∃ p : ℕ, p.Prime ∧ p ≠ 3 ∧
    ((A = B+1 ∧ p = 2^A+1) ∨ (A = B+2 ∧ 3*p = 2^A+1))

lemma drop_shape {A B : ℕ} (h : Drop A B) :
    (A = B+1 ∧ A%2 = 0) ∨ (A = B+2 ∧ (A%6 = 1 ∨ A%6 = 5)) := by
  obtain ⟨hb,p,hp,h3,h⟩ := h
  have hn : ¬3 ∣ p := fun hd => h3 ((Nat.prime_dvd_prime_iff_eq
    (by decide : Nat.Prime 3) hp).mp hd).symm
  have hres := pow_residue A
  rw [Nat.dvd_iff_mod_eq_zero] at hn
  rcases h with ⟨h1,h2⟩ | ⟨h1,h2⟩
  · left; refine ⟨h1, ?_⟩; split_ifs at hres <;> omega
  · right; refine ⟨h1, ?_⟩; split_ifs at hres <;> omega

theorem no_four {A B C D E : ℕ} (h₁ : Drop A B) (h₂ : Drop B C)
    (h₃ : Drop C D) (h₄ : Drop D E) : False := by
  have := drop_shape h₁
  have hb := drop_shape h₂
  have hc := drop_shape h₃
  have hd := drop_shape h₄
  omega

#print axioms no_four
end BinaryContraction

namespace BinaryContraction

/-- At fixed odd repeated component, an upper bound on the exponents
where neither drop applies costs at most five in the full family. -/
theorem lift_bound {P : ℕ → Prop} {L : ℕ}
    (step : ∀ A, P A → A ≤ L ∨ ∃ B, Drop A B ∧ P B) {A : ℕ} (h : P A) :
    A ≤ L+5 := by
  rcases step A h with ha | ⟨B,h₁,hb⟩
  · omega
  have ab := drop_shape h₁
  rcases step B hb with h' | ⟨C,h₂,hc⟩
  · omega
  have bc := drop_shape h₂
  rcases step C hc with h' | ⟨D,h₃,hd⟩
  · omega
  have cd := drop_shape h₃
  rcases step D hd with h' | ⟨E,h₄,_⟩
  · omega
  exact (no_four h₁ h₂ h₃ h₄).elim

#print axioms lift_bound
end BinaryContraction
