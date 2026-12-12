import OAI.NumberTheory.ABC.Main
import OAI.NumberTheory.ABC.Basic
import Mathlib.Data.Nat.Squarefree
import Mathlib.NumberTheory.Divisors
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Standalone port of PR 275092, commit 4c201239942e0bb8f55a999629ca83860805447e.
Definitions from Formal Conjectures (Apache 2.0), copyright the Formal
Conjectures Authors, pin 9097e2f90e66d2f6244209cb1c07f7120d17ec53.
Target from Left to Solve, Erdos1052.erdos_1052.R49.H2.R1.H4.R1.H2.
The abc input uses the exact prime product from openai/math, ABC/Basic.lean.
-/
namespace Erdos1052

/-- A proper unitary divisor of $n$ is a divisor $d$ of $n$
such that $d$ is coprime to $n/d$, and $d < n$. -/
def properUnitaryDivisors (n : ℕ) : Finset ℕ :=
  {d ∈ Finset.Ico 1 n | d ∣ n ∧ d.Coprime (n / d)}

/-- A number $n > 0$ is a unitary perfect number if it is the sum of its proper unitary divisors. -/
def IsUnitaryPerfect (n : ℕ) : Prop :=
  ∑ i ∈ properUnitaryDivisors n, i = n ∧ 0 < n

end Erdos1052

def SmallBaseFiniteness : Prop :=
  {n : ℕ | Erdos1052.IsUnitaryPerfect n ∧
    ∃ z : ℕ, z < 1269 ∧ (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      3 ≤ n.factorization z}.Finite

/-
A path bound as a consequence of weak abc for the one-repeated-prime branch.
Credit: @steven-khimba. The abc input is an explicit hypothesis, motivated by
OpenAI, The abc conjecture (11 December 2026), Theorem A with epsilon one.
For X + b = 2^i z^j w and X a power of 2 or z, divide by g = gcd(X,b).
The primitive radical divides 2 z (b/g) w. Multiplying the resulting
bound by g costs at most the factor already saved from (b/g)^2.

Starting with X+1 = u*q, follow any path of odd successor factors.
At each step X+b = u*q with 0 < b <= u, where u is the product of
preceding quotients. For D = 2^i z^j dividing u*(q+1), use the shift
X+(b+u) to give (2*q*D)^2 <= 576 K X^3. Here K includes (2*1269)^2.
Above a fixed threshold this gives (2*q*D)^5 <= X^8 at EVERY depth.
In particular D | q+1 implies D^2 <= 2*q*D, so D^5 <= X^4.
The remaining two questions concern the larger component only.
-/

namespace Erdos1052Paths

open OAI.NumberTheory.ABC

/-- Only the exponent-two case of abc, for primitive positive triples. -/
def H1 : Prop :=
  ∃ K : ℕ, ∀ a b c : ℕ, 0 < a → 0 < b → a + b = c → Nat.Coprime a b →
    c ≤ K * radical (a * b * c) ^ 2

lemma smooth_shift (habc : H1) :
  ∃ K : ℕ, ∀ z X b i j w : ℕ, 0 < z → z < 1269 → 0 < X → 0 < b →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    X + b = 2 ^ i * z ^ j * w → X ≤ K * (b * w) ^ 2 := by
  obtain ⟨K,hK⟩ := habc
  refine ⟨K * (2 * 1269) ^ 2, ?_⟩
  rintro z X b i j w hz hz' hx hb ⟨h,hpow⟩ he
  let g := X.gcd b
  obtain ⟨a,t,hco,(ha : X = a * g),(ht : b = t * g)⟩ := Nat.exists_coprime X b
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b hx
  have ha0 : 0 < a := Nat.pos_of_ne_zero (by intro h0; simp [h0] at ha; omega)
  have ht0 : 0 < t := Nat.pos_of_ne_zero (by intro h0; simp [h0] at ht; omega)
  have hw : 0 < w := Nat.pos_of_ne_zero (by intro h0; simp [h0] at he; omega)
  have hrad : radical (a * t * (a + t)) ∣ 2 * z * (t * w) := by
    unfold radical
    apply (Nat.prod_primeFactors_dvd_iff (by positivity)).mpr
    intro p hp
    obtain ⟨pr,hp',_⟩ := Nat.mem_primeFactors.mp hp
    refine Nat.mem_primeFactors.mpr ⟨pr, ?_, by positivity⟩
    have d2 : p ∣ 2 → p ∣ 2 * z * (t * w) := fun h2 =>
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_left h2 _) _
    have dz : p ∣ z → p ∣ 2 * z * (t * w) := fun h1 =>
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_right h1 _) _
    rcases pr.dvd_mul.mp hp' with h1 | h1
    · rcases pr.dvd_mul.mp h1 with h2 | h2
      · have d : p ∣ X := by rw [ha]; exact dvd_mul_of_dvd_left h2 g
        rcases hpow with r | r
        · rw [r] at d; exact d2 (pr.dvd_of_dvd_pow d)
        · rw [r] at d; exact dz (pr.dvd_of_dvd_pow d)
      · exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left h2 _) _
    · have h3 : p ∣ 2 ^ i * z ^ j * w := by
        rw [← he, ha, ht, ← add_mul]
        exact dvd_mul_of_dvd_left h1 _
      rcases pr.dvd_mul.mp h3 with d | d
      · rcases pr.dvd_mul.mp d with r | r
        · exact d2 (pr.dvd_of_dvd_pow r)
        · exact dz (pr.dvd_of_dvd_pow r)
      · exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_right d _) _
  have hr : radical (a * t * (a + t)) ≤ 2 * 1269 * (t * w) :=
    (Nat.le_of_dvd (by positivity) hrad).trans
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 2 hz'.le))
  calc
    X = a * g := ha
    _ ≤ (a + t) * g := Nat.mul_le_mul_right _ (by omega)
    _ ≤ K * radical (a * t * (a + t)) ^ 2 * g :=
      Nat.mul_le_mul_right _ (hK a t (a+t) ha0 ht0 rfl hco)
    _ ≤ K * (2 * 1269 * (t * w)) ^ 2 * g ^ 2 :=
      Nat.mul_le_mul (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr _))
        (by nlinarith)
    _ = _ := by rw [ht]; ring

/-- Binary component dominant, with restricted successor paths. -/
def H2 : Prop :=
  ∃ B : ℕ, ∀ n z : ℕ, Erdos1052.IsUnitaryPerfect n → z < 1269 →
    (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) →
    3 ≤ n.factorization z →
    let X := 2 ^ n.factorization 2
    z ^ n.factorization z ≤ X →
    (∀ q u b i j : ℕ, 2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
      2 ^ i * z ^ j ∣ u * (q + 1) → (2 * q * (2 ^ i * z ^ j)) ^ 5 ≤ X ^ 8) → X ≤ B

/-- Repeated odd component dominant, with restricted successor paths. -/
def H3 : Prop :=
  ∃ B : ℕ, ∀ n z : ℕ, Erdos1052.IsUnitaryPerfect n → z < 1269 →
    (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) →
    3 ≤ n.factorization z →
    let X := z ^ n.factorization z
    2 ^ n.factorization 2 < X →
    (∀ q u b i j : ℕ, 2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
      2 ^ i * z ^ j ∣ u * (q + 1) → (2 * q * (2 ^ i * z ^ j)) ^ 5 ≤ X ^ 8) → X ≤ B

/-- If X+b=u*q with 0<b<=u and q+1=k*r, k>=2, the same invariant
holds at r. This is the induction step for arbitrary successor paths. -/
lemma follow_edge {X b u q k r : ℕ} (hb : 0 < b) (hu : b ≤ u)
    (he : X + b = u * q) (hk : 2 ≤ k) (hr : q + 1 = k * r) :
    0 < b + u ∧ b + u ≤ u * k ∧ X + (b + u) = (u * k) * r := by
  refine ⟨by omega, ?_, ?_⟩
  · have := Nat.mul_le_mul_left u hk
    omega
  · rw [mul_assoc, ← hr, mul_add, mul_one, ← he, add_assoc]

/-- D may include powers from all the preceding quotients u as well. -/
lemma path_shift {X D q u b K : ℕ} (hx : 0 < X) (hq : 2 ≤ q)
    (hb : 0 < b) (hu : b ≤ u) (he : X + b = u * q) (hd : D ∣ u * (q + 1))
    (bound : ∀ t w : ℕ, 0 < t → X + t = D * w → X ≤ K * (t * w) ^ 2) :
    (2 * q * D) ^ 2 ≤ 576 * K * X ^ 3 := by
  obtain ⟨w, hw⟩ := hd
  have h1 : X + (b + u) = D * w := by
    rw [← hw, mul_add, mul_one, ← he, add_assoc]
  have h2 := Nat.mul_le_mul_left u hq
  have h3 : D * w ≤ 3 * X := by omega
  have h4 : 2 * q * (b + u) ≤ 8 * X := by
    calc
      _ ≤ 2 * q * (2 * u) := Nat.mul_le_mul_left _ (by omega)
      _ = 4 * (u * q) := by ring
      _ ≤ _ := by omega
  have h5 : 2 * q * D * ((b + u) * w) ≤ 24 * X ^ 2 := by
    calc
      _ = (2 * q * (b + u)) * (D * w) := by ring
      _ ≤ (8 * X) * (3 * X) := Nat.mul_le_mul h4 h3
      _ = _ := by ring
  apply Nat.le_of_mul_le_mul_right _ hx
  calc
    _ ≤ (2 * q * D) ^ 2 * (K * ((b + u) * w) ^ 2) :=
      Nat.mul_le_mul_left _ (bound _ _ (by omega) h1)
    _ = K * (2 * q * D * ((b + u) * w)) ^ 2 := by ring
    _ ≤ K * (24 * X ^ 2) ^ 2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h5 _)
    _ = _ := by ring

lemma path_cutoff {X Y C : ℕ} (h : Y ^ 2 ≤ C * X ^ 3) (hx : C ^ 5 < X) :
    Y ^ 5 ≤ X ^ 8 := by
  by_contra! hbad
  have hp : 0 < X := by omega
  have ht := Nat.pow_le_pow_left h 5
  have hl := Nat.pow_lt_pow_left hbad (by decide : 2 ≠ 0)
  have hg : C ^ 5 * X ^ 15 < X * X ^ 15 :=
    Nat.mul_lt_mul_of_pos_right hx (by positivity)
  have eq : (C * X ^ 3) ^ 5 = C ^ 5 * X ^ 15 := by ring
  rw [eq] at ht
  have e1 : (Y ^ 2) ^ 5 = (Y ^ 5) ^ 2 := by ring
  have e2 : X * X ^ 15 = (X ^ 8) ^ 2 := by ring
  rw [e1] at ht
  rw [e2] at hg
  exact (not_lt_of_ge ht) (hg.trans hl)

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

theorem prod_primeFactors_pow_self {n : ℕ} (hn : n ≠ 0) :
    ∏ p ∈ n.primeFactors, p ^ n.factorization p = n :=
  (eq_ppart_of_mem_udiv (self_mem_udiv hn)).symm


lemma size_bound {n z B : ℕ} (hn : Erdos1052.IsUnitaryPerfect n)
    (hz : ∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z)
    (ha : 2 ^ n.factorization 2 ≤ B) (he : z ^ n.factorization z ≤ B) :
    n ≤ (B + 2) ^ (B + 3) := by
  have hn0 := hn.2.ne'
  have other : ∀ p ∈ n.primeFactors, p ≠ 2 → p ≠ z → n.factorization p = 1 := by
    intro p hp h2 hz'
    obtain ⟨hpr, hd, _⟩ := Nat.mem_primeFactors.mp hp
    have hlo := (hpr.dvd_iff_one_le_factorization hn0).mp hd
    have hhi : ¬ 2 ≤ n.factorization p := fun h =>
      hz' ((hz p).mp ⟨hpr, h2, (hpr.pow_dvd_iff_le_factorization hn0).mpr h⟩)
    omega
  have sub : n.primeFactors ⊆ Finset.range (B + 3) := by
    intro p hp
    rw [Finset.mem_range]
    let M := n.primeFactors.max' ⟨p,hp⟩
    have hm : M ∈ n.primeFactors := Finset.max'_mem _ _
    have hpm : p ≤ M := Finset.le_max' _ _ hp
    obtain ⟨hpr, hd, _⟩ := Nat.mem_primeFactors.mp hm
    have hh : M ∣ ∏ q ∈ n.primeFactors, (1 + q ^ n.factorization q) := by
      rw [← sum_udiv_eq_prod hn0, (sum_udiv_of_isUnitaryPerfect hn).2]
      exact dvd_mul_of_dvd_right hd _
    obtain ⟨q,hq,hdiv⟩ := (Prime.dvd_finsetProd_iff hpr.prime
      (fun q => 1 + q ^ n.factorization q)).mp hh
    have hl := Nat.le_of_dvd (by positivity : 0 < 1 + q ^ n.factorization q) hdiv
    by_cases h2 : q = 2
    · subst q; omega
    by_cases hqz : q = z
    · subst q; omega
    rw [other q hq h2 hqz, pow_one] at hdiv hl
    have hqm : q ≤ M := Finset.le_max' _ _ hq
    have hne : q ≠ M := by
      intro h
      rw [h] at hdiv
      have h1 : M ∣ 1 := (Nat.dvd_add_left (dvd_refl M)).mp hdiv
      exact hpr.ne_one (Nat.eq_one_of_dvd_one h1)
    by_contra h
    obtain ⟨a,ha'⟩ := hpr.odd_of_ne_two (by omega)
    obtain ⟨b,hb'⟩ := (Nat.prime_of_mem_primeFactors hq).odd_of_ne_two h2
    omega
  calc
    n = ∏ p ∈ n.primeFactors, p ^ n.factorization p := (prod_primeFactors_pow_self hn0).symm
    _ ≤ ∏ _p ∈ n.primeFactors, (B + 2) := by
      apply Finset.prod_le_prod
      intro p hp
      by_cases h2 : p = 2
      · subst p; omega
      by_cases hzp : p = z
      · subst p; omega
      rw [other p hp h2 hzp, pow_one]
      have := Finset.mem_range.mp (sub hp)
      omega
    _ ≤ (B + 2) ^ (B + 3) := by
      rw [Finset.prod_const]
      apply Nat.pow_le_pow_right (by omega)
      simpa using Finset.card_le_card sub

theorem main : H1 → H2 → H3 → SmallBaseFiniteness := by
  rintro habc ⟨B,hB⟩ ⟨C,hC⟩
  obtain ⟨K,hK⟩ := smooth_shift habc
  let L := (576*K)^5 + B + C
  refine (Set.finite_Iic ((L+2)^(L+3))).subset ?_
  rintro n ⟨hn,z,hz,ho,he⟩
  have hz0 := ((ho z).mpr rfl).1.pos
  have good : ∀ X : ℕ, 0 < X → (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
      L < X → ∀ q u b i j : ℕ, 2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
      2 ^ i * z ^ j ∣ u * (q + 1) → (2 * q * (2 ^ i * z ^ j)) ^ 5 ≤ X ^ 8 := by
    intro X hx hpow hlarge q u b i j hq hb hu heq hd
    exact path_cutoff (path_shift hx hq hb hu heq hd
      (fun b w hb hw => hK z X b i j w hz0 hz hx hb hpow hw)) (by unfold L at hlarge; omega)
  change n ≤ _
  apply size_bound hn ho (B := L)
  · by_contra! h
    rcases le_or_gt (z ^ n.factorization z) (2 ^ n.factorization 2) with hle | hgt
    · have h' := hB n z hn hz ho he hle (good _ (by positivity) ⟨_, Or.inl rfl⟩ h)
      unfold L at h; omega
    · have h' := hC n z hn hz ho he hgt (good _ (by positivity) ⟨_, Or.inr rfl⟩ (h.trans hgt))
      unfold L at h; omega
  · by_contra! h
    rcases le_or_gt (z ^ n.factorization z) (2 ^ n.factorization 2) with hle | hgt
    · have h' := hB n z hn hz ho he hle (good _ (by positivity) ⟨_, Or.inl rfl⟩ (h.trans_le hle))
      unfold L at h; omega
    · have h' := hC n z hn hz ho he hgt (good _ (by positivity) ⟨_, Or.inr rfl⟩ h)
      unfold L at h; omega

theorem of_classical
    (bound : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ,
      ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (radical (a * b * c) : ℝ) ^ (1 + ε)) : H1 := by
  obtain ⟨K, hK⟩ := bound 1 one_pos
  obtain ⟨N, hN⟩ := exists_nat_gt K
  refine ⟨N, ?_⟩
  intro a b c ha hb he hco
  have hac : Nat.Coprime a c := by rw [← he, Nat.coprime_self_add_right]; exact hco
  have hbc : Nat.Coprime b c := by rw [← he, add_comm, Nat.coprime_self_add_right]; exact hco.symm
  have hp : ({a,b,c} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hne
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hne rfl).elim | assumption | exact hco.symm | exact hac.symm | exact hbc.symm
  have hh := hK a b c ha hb (by omega) hp he
  rw [show (1 : ℝ) + 1 = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast] at hh
  have hle := hh.le.trans (mul_le_mul_of_nonneg_right hN.le (sq_nonneg _))
  exact_mod_cast hle

end Erdos1052Paths
#print axioms Erdos1052Paths.of_classical
#print axioms Erdos1052Paths.main

/-
Arbitrary exponent version of the successor bound in PR 275092.
Input signature from openai/math OAI.NumberTheory.ABC.abc.variants.lt_constant_mul.
For each positive m the quotient outside the two bases, w, satisfies
q^(m+1) <= C X w^(m+1). The constant is independent of the depth.
-/
namespace SuccessorPower
open OAI.NumberTheory.ABC

def IntegerABC (m : ℕ) : Prop :=
  ∃ K : ℕ, ∀ a b c : ℕ, 0 < a → 0 < b → a + b = c → Nat.Coprime a b →
    c ^ m ≤ K * radical (a * b * c) ^ (m+1)

theorem of_classical (m : ℕ) (hm : 0 < m)
    (bound : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ,
      ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (radical (a * b * c) : ℝ) ^ (1 + ε)) : IntegerABC m := by
  obtain ⟨K, hK⟩ := bound (1 / (m : ℝ)) (by positivity)
  obtain ⟨N, hN⟩ := exists_nat_gt K
  refine ⟨N ^ m, ?_⟩
  intro a b c ha hb he hco
  have hac : Nat.Coprime a c := by rw [← he, Nat.coprime_self_add_right]; exact hco
  have hbc : Nat.Coprime b c := by rw [← he, add_comm, Nat.coprime_self_add_right]; exact hco.symm
  have hp : ({a,b,c} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hne
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hne rfl).elim | assumption | exact hco.symm | exact hac.symm | exact hbc.symm
  have hh := hK a b c ha hb (by omega) hp he
  have hm0 : (m : ℝ) ≠ 0 := by positivity
  have hex : (1 + 1 / (m : ℝ)) * m = ((m + 1 : ℕ) : ℝ) := by
    push_cast
    field_simp
  have hle := hh.le.trans (mul_le_mul_of_nonneg_right hN.le (by positivity))
  have hs := pow_le_pow_left₀ (by positivity : 0 ≤ (c : ℝ)) hle m
  rw [mul_pow, ← Real.rpow_mul_natCast (by positivity), hex, Real.rpow_natCast] at hs
  exact_mod_cast hs

lemma smooth_shift {m : ℕ} (habc : IntegerABC m) :
  ∃ K : ℕ, ∀ z X b i j w : ℕ, 0 < z → z < 1269 → 0 < X → 0 < b →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    X + b = 2 ^ i * z ^ j * w → X ^ m ≤ K * (b * w) ^ (m+1) := by
  obtain ⟨K,hK⟩ := habc
  refine ⟨K * (2 * 1269) ^ (m+1), ?_⟩
  rintro z X b i j w hz hz' hx hb ⟨h,hpow⟩ he
  let g := X.gcd b
  obtain ⟨a,t,hco,(ha : X = a * g),(ht : b = t * g)⟩ := Nat.exists_coprime X b
  have hg : 0 < g := Nat.gcd_pos_of_pos_left b hx
  have ha0 : 0 < a := Nat.pos_of_ne_zero (by intro h0; simp [h0] at ha; omega)
  have ht0 : 0 < t := Nat.pos_of_ne_zero (by intro h0; simp [h0] at ht; omega)
  have hw : 0 < w := Nat.pos_of_ne_zero (by intro h0; simp [h0] at he; omega)
  have hrad : radical (a * t * (a + t)) ∣ 2 * z * (t * w) := by
    unfold radical
    apply (Nat.prod_primeFactors_dvd_iff (by positivity)).mpr
    intro p hp
    obtain ⟨pr,hp',_⟩ := Nat.mem_primeFactors.mp hp
    refine Nat.mem_primeFactors.mpr ⟨pr, ?_, by positivity⟩
    have d2 : p ∣ 2 → p ∣ 2 * z * (t * w) := fun h2 =>
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_left h2 _) _
    have dz : p ∣ z → p ∣ 2 * z * (t * w) := fun h1 =>
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_right h1 _) _
    rcases pr.dvd_mul.mp hp' with h1 | h1
    · rcases pr.dvd_mul.mp h1 with h2 | h2
      · have d : p ∣ X := by rw [ha]; exact dvd_mul_of_dvd_left h2 g
        rcases hpow with r | r
        · rw [r] at d; exact d2 (pr.dvd_of_dvd_pow d)
        · rw [r] at d; exact dz (pr.dvd_of_dvd_pow d)
      · exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left h2 _) _
    · have h3 : p ∣ 2 ^ i * z ^ j * w := by
        rw [← he, ha, ht, ← add_mul]
        exact dvd_mul_of_dvd_left h1 _
      rcases pr.dvd_mul.mp h3 with d | d
      · rcases pr.dvd_mul.mp d with r | r
        · exact d2 (pr.dvd_of_dvd_pow r)
        · exact dz (pr.dvd_of_dvd_pow r)
      · exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_right d _) _
  have hr : radical (a * t * (a + t)) ≤ 2 * 1269 * (t * w) :=
    (Nat.le_of_dvd (by positivity) hrad).trans
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 2 hz'.le))
  calc
    X ^ m = a ^ m * g ^ m := by rw [ha, mul_pow]
    _ ≤ (a + t) ^ m * g ^ m :=
      Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by omega) _)
    _ ≤ K * radical (a * t * (a + t)) ^ (m+1) * g ^ m :=
      Nat.mul_le_mul_right _ (hK a t (a+t) ha0 ht0 rfl hco)
    _ ≤ K * (2 * 1269 * (t * w)) ^ (m+1) * g ^ (m+1) :=
      Nat.mul_le_mul (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr _))
        (Nat.pow_le_pow_right hg (by omega))
    _ = _ := by rw [ht]; simp only [mul_pow]; ring

theorem side_product {m : ℕ} (habc : IntegerABC m) :
    ∃ C : ℕ, ∀ z X b u q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
    u * (q+1) = 2^i * z^j * w → q ^ (m+1) ≤ C * X * w ^ (m+1) := by
  obtain ⟨K,hK⟩ := smooth_shift habc
  refine ⟨K * 4 ^ (m+1), ?_⟩
  intro z X b u q i j w hz hz' hx hp hq hb hu he hw
  have h1 : X + (b + u) = 2^i * z^j * w := by
    rw [← hw, mul_add, mul_one, ← he, add_assoc]
  have h2 := Nat.mul_le_mul_left u hq
  have h3 : q * (b+u) ≤ 4 * X := by
    calc
      _ ≤ q * (2 * u) := Nat.mul_le_mul_left _ (by omega)
      _ = 2 * (u * q) := by ring
      _ ≤ _ := by omega
  apply Nat.le_of_mul_le_mul_right _ (pow_pos hx m)
  calc
    _ ≤ q ^ (m+1) * (K * ((b+u)*w) ^ (m+1)) :=
      Nat.mul_le_mul_left _ (hK z X (b+u) i j w hz hz' hx (by omega) hp h1)
    _ = K * (q * (b+u)) ^ (m+1) * w ^ (m+1) := by simp only [mul_pow]; ring
    _ ≤ K * (4 * X) ^ (m+1) * w ^ (m+1) :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h3 _))
    _ = _ := by rw [mul_pow, pow_succ X]; ring

/-- A fixed power advantage over the remaining cofactor forces a uniform bound. -/
theorem bounded_of_advantage
    (bound : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ,
      ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (radical (a * b * c) : ℝ) ^ (1 + ε))
    (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X b u q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
    u * (q+1) = 2^i * z^j * w → X * w ^ d ≤ q ^ d → X ≤ B := by
  obtain ⟨C,hC⟩ := side_product (of_classical (d+d-1) (by omega) bound)
  refine ⟨C, ?_⟩
  intro z X b u q i j w hz hz' hx hp hq hb hu he hw hgap
  have hw0 : 0 < w := by
    have hu0 : 0 < u := by omega
    by_contra! h
    have := Nat.eq_zero_of_le_zero h
    rw [this, mul_zero] at hw
    exact (by positivity : 0 < u * (q+1)).ne' hw
  have ht := hC z X b u q i j w hz hz' hx hp hq hb hu he hw
  rw [show d+d-1+1 = d+d by omega, pow_add, pow_add] at ht
  apply Nat.le_of_mul_le_mul_right _ (by positivity : 0 < X * (w^d * w^d))
  calc
    _ = (X * w^d) * (X * w^d) := by ring
    _ ≤ q^d * q^d := Nat.mul_le_mul hgap hgap
    _ ≤ _ := by rw [← mul_assoc C X]; exact ht

end SuccessorPower
#print axioms SuccessorPower.of_classical
#print axioms SuccessorPower.side_product
#print axioms SuccessorPower.bounded_of_advantage

namespace Erdos1052Paths
theorem using_classical : H2 → H3 → SmallBaseFiniteness :=
  main (of_classical OAI.NumberTheory.ABC.abc.variants.lt_constant_mul)
#print axioms using_classical
end Erdos1052Paths
namespace SuccessorPower
open OAI.NumberTheory.ABC
theorem linked_bound (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X b u q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    2 ≤ q → 0 < b → b ≤ u → X + b = u * q →
    u * (q+1) = 2^i * z^j * w → X * w ^ d ≤ q ^ d → X ≤ B :=
  bounded_of_advantage OAI.NumberTheory.ABC.abc.variants.lt_constant_mul d hd
#print axioms linked_bound
end SuccessorPower

namespace SuccessorPower

/-- Replace a factor q of the current product by q+1. The factor may come
from any branch, including one created by an earlier replacement. -/
inductive Sweep (X T : ℕ) : ℕ → ℕ → Prop
  | start : Sweep X T 0 (X+1)
  | step {k u q : ℕ} : Sweep X T k (u*q) → T ≤ q → Sweep X T (k+1) (u*(q+1))

lemma sweep_shift {X T k P : ℕ} (hs : Sweep X T k P)
    (ht : T ≤ 2*X) (hk : 2*(k+1) ≤ T) :
    ∃ b : ℕ, 0 < b ∧ P = X+b ∧ T*b ≤ 2*(k+1)*X := by
  induction hs with
  | start => exact ⟨1, by decide, rfl, by simpa using ht⟩
  | @step k u q prev hq ih =>
    obtain ⟨b,hb,he,h⟩ := ih (by omega)
    have hbx : b ≤ X := by
      apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < T)
      exact h.trans (Nat.mul_le_mul_right _ (by omega))
    have hu : T*u ≤ 2*X := by
      calc
        _ ≤ q*u := Nat.mul_le_mul_right u hq
        _ = X+b := by rw [mul_comm, he]
        _ ≤ _ := by omega
    refine ⟨b+u, by omega, by rw [mul_add, mul_one, he, add_assoc], ?_⟩
    rw [mul_add]
    exact (Nat.add_le_add h hu).trans_eq (by ring)

/-- Use the actual shift of a product, avoiding any loss for short branches. -/
theorem exact_shift_bound (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X b Q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    0 < b → b*Q ≤ X → 2^i * z^j * w = X+b →
    X * w ^ d ≤ Q ^ d → X ≤ B := by
  obtain ⟨K,hK⟩ := smooth_shift (of_classical (d+d-1) (by omega)
    OAI.NumberTheory.ABC.abc.variants.lt_constant_mul)
  refine ⟨K, ?_⟩
  intro z X b Q i j w hz hz' hx hp hb hsmall he hgap
  have ha := hK z X b i j w hz hz' hx hb hp he.symm
  have hpow : X * (b*w)^d ≤ X^d := by
    calc
      _ = b^d * (X*w^d) := by rw [mul_pow]; ring
      _ ≤ b^d * Q^d := Nat.mul_le_mul_left _ hgap
      _ ≤ _ := by rw [← mul_pow]; exact Nat.pow_le_pow_left hsmall _
  have hf : X^2 * X^(d+d-1) ≤ K * X^(d+d) := by
    calc
      _ ≤ X^2 * (K * (b*w)^(d+d-1+1)) := Nat.mul_le_mul_left _ ha
      _ = K * (X * (b*w)^d)^2 := by rw [show d+d-1+1 = d+d by omega, pow_add]; ring
      _ ≤ K * (X^d)^2 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hpow _)
      _ = _ := by rw [pow_add, sq]
  rw [← pow_add, show 2+(d+d-1) = d+d+1 by omega, pow_succ, mul_comm (X^(d+d))] at hf
  exact Nat.le_of_mul_le_mul_right hf (pow_pos hx _)

/-- Simultaneous successor bound. The residual factor w is measured after
all k replacements, irrespective of how many branches were traversed. -/
theorem frontier_bound (d : ℕ) (hd : 0 < d) :
    ∃ B : ℕ, ∀ z X k Q i j w : ℕ, 0 < z → z < 1269 → 0 < X →
    (∃ h : ℕ, X = 2 ^ h ∨ X = z ^ h) →
    0 < Q → (k+1)*Q ≤ X →
    Sweep X (2*(k+1)*Q) k (2^i * z^j * w) →
    X * w ^ d ≤ Q ^ d → X ≤ B := by
  obtain ⟨K,hK⟩ := exact_shift_bound d hd
  refine ⟨K, ?_⟩
  intro z X k Q i j w hz hz' hx hp hQ hk hs hgap
  obtain ⟨b,hb,he,ht⟩ := sweep_shift hs
    (by rw [mul_assoc]; omega) (Nat.le_mul_of_pos_right _ hQ)
  have hsmall : b*Q ≤ X := by
    apply Nat.le_of_mul_le_mul_left _ (by positivity : 0 < 2*(k+1))
    rw [mul_comm b, ← mul_assoc]; exact ht
  exact hK z X b Q i j w hz hz' hx hp hb hsmall he hgap

/-- Two distinct branches of 2^21+1, stopping at powers of 2 and 3. -/
example : Sweep (2^21) 5 6 (2^12 * 3^6 * 1) := by
  have h1 : Sweep (2^21) 5 1 (387*(5419+1)) :=
    .step (u := 387) (q := 5419) (.start) (by decide)
  have h2 : Sweep (2^21) 5 2 (7740*(271+1)) :=
    .step (u := 7740) (q := 271) h1 (by decide)
  have h3 : Sweep (2^21) 5 3 (48960*(43+1)) :=
    .step (u := 48960) (q := 43) h2 (by decide)
  have h4 : Sweep (2^21) 5 4 (126720*(17+1)) :=
    .step (u := 126720) (q := 17) h3 (by decide)
  have h5 : Sweep (2^21) 5 5 (207360*(11+1)) :=
    .step (u := 207360) (q := 11) h4 (by decide)
  have h6 : Sweep (2^21) 5 6 (497664*(5+1)) :=
    .step (u := 497664) (q := 5) h5 (by decide)
  exact h6

example : 2^12 * 3^6 * 1 = (2^21 : ℕ) + 888832 ∧
    888832*2 ≤ (2^21 : ℕ) ∧ (2^21 : ℕ) * 1^21 ≤ 2^21 := by decide

#print axioms exact_shift_bound
#print axioms frontier_bound
end SuccessorPower

namespace SuccessorPower

/-- Cancel the power shared with the source. If the remaining product is
M*w, no exact-shift test has Q ≥ M*w. -/
lemma transfer_ceiling {X g M w b Q : ℕ} (hg : g ∣ X)
    (hb : 0 < b) (he : g * M * w = X+b) (hq : b*Q ≤ X) :
    Q < M*w := by
  have hgb : g ∣ b := (Nat.dvd_add_right hg).mp
    (by rw [← he, mul_assoc]; exact dvd_mul_right _ _)
  have hle := Nat.le_of_dvd hb hgb
  by_contra! h
  have h' := Nat.mul_le_mul hle h
  rw [← mul_assoc, he] at h'
  omega

/-- For either source, the exact shift criterion already implies a
bound in terms of just the cross-transfer M. No abc input is used. -/
theorem transfer_bound {X g M w b Q d : ℕ} (hg : g ∣ X)
    (hb : 0 < b) (he : g * M * w = X+b) (hq : b*Q ≤ X)
    (hd : 0 < d) (hgap : X*w^d ≤ Q^d) :
    X < M^d := by
  have h := Nat.pow_lt_pow_left (transfer_ceiling hg hb he hq) hd.ne'
  rw [mul_pow] at h
  exact lt_of_not_ge fun hge =>
    (not_lt_of_ge ((Nat.mul_le_mul_right _ hge).trans hgap)) h

/-- A source power exceeding one cannot pass with g larger than the
source, because both source and output would then be divisible by X. -/
theorem power_transfer_bound {a n i M w b Q d : ℕ}
    (hx : 1 < a^n) (hb : 0 < b) (he : a^i * M * w = a^n+b)
    (hq : b*Q ≤ a^n) (hd : 0 < d) (hgap : a^n*w^d ≤ Q^d) :
    a^n < M^d := by
  rcases le_total i n with hi | hi
  · exact transfer_bound (pow_dvd_pow a hi) hb he hq hd hgap
  obtain ⟨k,hk⟩ := pow_dvd_pow a hi
  have he' : a^n * 1 * (k*M*w) = a^n+b := by rw [← he, hk]; ring
  have hdiv : a^n ∣ b := (Nat.dvd_add_right (dvd_refl (a^n))).mp
    (by rw [← he', mul_one]; exact dvd_mul_right _ _)
  have hQ : Q ≤ 1 := by
    apply Nat.le_of_mul_le_mul_left _ hb
    rw [mul_one]
    exact hq.trans (Nat.le_of_dvd hb hdiv)
  have hw : 0 < w := Nat.pos_of_ne_zero (by intro h; rw [h, mul_zero] at he; omega)
  have h1 := (Nat.mul_le_mul_left (a^n) (show 1 ≤ w^d from pow_pos hw d)).trans hgap
  have h2 := Nat.pow_le_pow_left hQ d
  rw [mul_one] at h1
  rw [one_pow] at h2
  omega

/-- In the 3^19 binary forest the fixed odd closure has spent five
copies, so the seed and any processed simple rows together use ≤ 14. -/
theorem nineteen_ceiling {A i j w b Q d : ℕ}
    (ha : 0 < A) (hj : j ≤ 14) (hb : 0 < b)
    (he : 2^i * 3^j * w = 2^A+b) (hq : b*Q ≤ 2^A)
    (hd : 0 < d) (hgap : 2^A*w^d ≤ Q^d) : A < 23*d := by
  have ht := power_transfer_bound (by exact one_lt_pow₀ (by decide : (1:ℕ) < 2) ha.ne')
    hb he hq hd hgap
  have hle : (3:ℕ)^j ≤ 2^23 :=
    (Nat.pow_le_pow_right (by decide : 0 < 3) hj).trans (by decide)
  by_contra! h
  have h' := Nat.pow_le_pow_left hle d
  rw [← pow_mul 2 23 d] at h'
  exact (not_lt_of_ge (h'.trans (Nat.pow_le_pow_right (by decide) h))) ht

#print axioms power_transfer_bound
#print axioms nineteen_ceiling
end SuccessorPower

namespace SuccessorPower
open OAI.NumberTheory.ABC

/-- After cancellation a squarefree boundary already occurs in the
radical. The cofactor M alone bounds the ratio of output to radical. -/
theorem boundary_radical {a b c M w : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hc : a+b = c) (he : c = M*w) (hw : Squarefree w) :
    c ≤ M * radical (a*b*c) := by
  have hc0 : 0 < c := by omega
  have ht : w ∣ a*b*c := dvd_mul_of_dvd_right (by rw [he]; exact dvd_mul_left _ _) _
  have hs := Nat.primeFactors_mono ht (by positivity : a*b*c ≠ 0)
  have hl : w ∣ radical (a*b*c) := by
    conv => lhs; rw [← Nat.prod_primeFactors_of_squarefree hw]
    exact Finset.prod_dvd_prod_of_subset _ _ _ hs
  have hr : 0 < radical (a*b*c) := by
    unfold radical
    exact Finset.prod_pos fun p h => (Nat.mem_primeFactors.mp h).1.pos
  exact he.le.trans (Nat.mul_le_mul_left _ (Nat.le_of_dvd hr hl))

/-- Even using the true radical for a binary cut after cancelling 2^i,
any fixed power saving bounds the reduced output in terms of M alone. -/
theorem radical_ceiling {a b c M w d : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hc : a+b = c) (he : c = M*w) (hw : Squarefree w)
    (hgap : c * radical (a*b*c)^d ≤ c^d) : c ≤ M^d := by
  have h := Nat.pow_le_pow_left (boundary_radical ha hb hc he hw) d
  rw [mul_pow] at h
  have hr : 0 < radical (a*b*c) := by
    unfold radical
    exact Finset.prod_pos fun p hp => (Nat.mem_primeFactors.mp hp).1.pos
  exact Nat.le_of_mul_le_mul_right (hgap.trans h) (pow_pos hr d)

#print axioms radical_ceiling
end SuccessorPower
