import Mathlib.NumberTheory.Primorial
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Order.Filter.AtTopBot.Finite
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Push
import Mathlib.Tactic.Conv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr

/-!
Definitions and target types adapted from Formal Conjectures (Apache 2.0),
copyright 2025-2026 The Formal Conjectures Authors, pin 9097e2f90e66d2f6244209cb1c07f7120d17ec53.
The merged Left to Solve arguments below are adapted for standalone use.
-/
open Filter
namespace Hall
def HallIneq (C : ℝ) (e : ℝ) : Prop :=
  ∀ x y : ℤ, y ^ 2 ≠ x ^ 3 → |y ^ 2 - x ^ 3| > C * (|x| : ℝ) ^ e
def HallConjectureExp (e : ℝ) : Prop := ∃ C : ℝ, C > 0 ∧ HallIneq C e
end Hall
def Nat.Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n
abbrev Nat.Powerful : ℕ → Prop := (2).Full
def Erdos936.EventuallyNotPowerful (a : ℕ → ℕ) : Prop :=
  atTop.Eventually (fun n => ¬ (a n).Powerful)
noncomputable def Erdos367.B (r n : ℕ) : ℕ :=
  ∏ i ∈ n.factorization.support with r ≤ n.factorization i, i ^ n.factorization i

def ConstantABC : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Hall.weak_hall_conjecture.R2.lean
section
-- Reduction Hall.weak_hall_conjecture.R2 of Hall's conjecture — weak hall conjecture
-- Credit: @tox5tox5

/-
# The weak Hall conjecture from the abc conjecture

For `x, y ∈ ℤ` with `y² ≠ x³` put `k = y² - x³`. We show `|k| > C |x|^(1/2 - ε)`.

* If `|x|³ ≤ |k|` (this covers `x ≤ 0` and `y = 0`), the bound is trivial for `C < 1`.
* Otherwise `x > 0`, `y ≠ 0` and `y² < 2 x³`. Divide `x³`, `y²` and `|k|` by `g = gcd (x³, y²)`:
  this gives a coprime triple `a + b = c` with `x³ ≤ g c`, and since `a ∣ x³` and `b ∣ y²` (or the other
  way round), `g · rad (a b c) ≤ x · |y| · |k|`. abc with exponent `q = 1 + ε'` gives
  `x³ ≤ g c < g K rad^q ≤ K (g rad)^q ≤ K (x |y| |k|)^q`. Squaring and `y² ≤ 2 x³`:
  `x⁶ < K² (2 x⁵ k²)^q`. If `|k| ≤ C x^(1/2 - ε)`, the right side is at most
  `K² (2C²)^q x^((6 - 2ε) q) ≤ K² · 2C² · x⁶` once `(6 - 2ε)(1 + ε') ≤ 6`, which holds for
  `ε' = min ε 1 / 3`. With `C = 1 / (2 (|K| + 1))` this is less than `x⁶`: contradiction.

* `H1` (the hard part): the abc conjecture in its constant form. This is the statement of
  `ABC.abc.variants.lt_constant_mul`, with the radical written out as the product of the prime
  factors.
* `H2` (elementary): the gcd step above, the coprime triple attached to `(x, y)`.

Remark. `R1` of this problem reduces it to the original Hall conjecture with exponent `1/2`, which is
believed to be false (Danilov's and Elkies' examples push the constant down; the conjectured truth
is only the weak form). This reduction instead hangs the weak form on abc.
-/

namespace OMA.R_Hall_weak_hall_conjecture_R2

/-- The abc conjecture, constant form (the statement of `ABC.abc.variants.lt_constant_mul`, with
the radical written out). -/
def H1 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

/-- Dividing `x³`, `y²` and `|y² - x³|` by `g = gcd (x³, y²)` gives a coprime triple `a + b = c`
with `x³ ≤ g c` and `g · rad (a b c) ≤ x y |y² - x³|`. -/
def H2 : Prop :=
  ∀ x y : ℕ, 0 < x → 0 < y → y ^ 2 ≠ x ^ 3 →
    ∃ a b c g : ℕ, 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < g ∧
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧ a + b = c ∧ x ^ 3 ≤ g * c ∧
      g * ∏ p ∈ (a * b * c).primeFactors, p ≤ x * y * ((y : ℤ) ^ 2 - (x : ℤ) ^ 3).natAbs

/-- The trivial range: `|x|³ ≤ |k|`. -/
lemma trivial_case {C e x k : ℝ} (hC0 : 0 < C) (hC1 : C < 1) (he : e ≤ 3)
    (hx : x = 0 ∨ 1 ≤ |x|) (hk1 : 1 ≤ |k|) (hk : |x| ^ 3 ≤ |k|) : C * |x| ^ e < |k| := by
  rcases hx with rfl | hx
  · rw [abs_zero]
    have h1 : (0 : ℝ) ^ e ≤ 1 := Real.zero_rpow_le_one e
    have h0 : 0 ≤ (0 : ℝ) ^ e := Real.rpow_nonneg le_rfl e
    nlinarith
  · have h1 : |x| ^ e ≤ |x| ^ ((3 : ℕ) : ℝ) :=
      Real.rpow_le_rpow_of_exponent_le hx (by norm_num; linarith)
    rw [Real.rpow_natCast] at h1
    have hpos : 0 < |x| ^ e := Real.rpow_pos_of_pos (by linarith) e
    nlinarith

/-- The analytic core: abc for the triple, `y² ≤ 2 x³` and `(5 + 2e) q ≤ 6` force
`|k| > C x^e`. -/
lemma core {K q e C X Y k g c R : ℝ} (hX : 1 ≤ X) (hY : 0 ≤ Y) (hk : 0 ≤ k) (hg : 1 ≤ g)
    (hR : 0 ≤ R) (hq : 1 ≤ q) (habc : c < K * R ^ q) (hXc : X ^ 3 ≤ g * c)
    (hgR : g * R ≤ X * Y * k) (hY2 : Y ^ 2 ≤ 2 * X ^ 3) (hexp : (5 + 2 * e) * q ≤ 6)
    (hC : C = 1 / (2 * (|K| + 1))) : C * X ^ e < k := by
  by_contra hle
  push Not at hle
  have hX0 : 0 < X := by linarith
  have hg0 : 0 < g := by linarith
  have hq0 : 0 ≤ q := by linarith
  have hX3 : 0 < X ^ 3 := by positivity
  have hc0 : 0 < c := by
    by_contra h
    push Not at h
    nlinarith
  have hRq : 0 ≤ R ^ q := Real.rpow_nonneg hR q
  have hK : 0 < K := by
    by_contra h
    push Not at h
    nlinarith [mul_nonpos_of_nonpos_of_nonneg h hRq]
  have hgq : g ≤ g ^ q := by
    have := Real.rpow_le_rpow_of_exponent_le hg hq
    rwa [Real.rpow_one] at this
  have hP : 0 ≤ X * Y * k := by positivity
  have s1 : X ^ 3 < K * (X * Y * k) ^ q := by
    calc X ^ 3 ≤ g * c := hXc
      _ < g * (K * R ^ q) := mul_lt_mul_of_pos_left habc hg0
      _ = K * (g * R ^ q) := by ring
      _ ≤ K * (g ^ q * R ^ q) := by gcongr
      _ = K * (g * R) ^ q := by rw [Real.mul_rpow hg0.le hR]
      _ ≤ K * (X * Y * k) ^ q := by gcongr
  have s2 : X ^ 6 < K ^ 2 * ((X * Y * k) ^ 2) ^ q := by
    have h := pow_lt_pow_left₀ s1 hX3.le two_ne_zero
    have e1 : ((X * Y * k) ^ q) ^ 2 = ((X * Y * k) ^ 2) ^ q := by
      rw [← Real.rpow_mul_natCast hP, ← Real.rpow_natCast_mul hP]
      congr 1
      ring
    calc X ^ 6 = (X ^ 3) ^ 2 := by ring
      _ < (K * (X * Y * k) ^ q) ^ 2 := h
      _ = K ^ 2 * ((X * Y * k) ^ 2) ^ q := by rw [mul_pow, e1]
  have hXe0 : 0 ≤ X ^ e := Real.rpow_nonneg hX0.le e
  have hk2 : k ^ 2 ≤ (C * X ^ e) ^ 2 := pow_le_pow_left₀ hk hle 2
  have hpow : X ^ (5 + 2 * e) = X ^ 5 * (X ^ e) ^ 2 := by
    have h52 : (5 + 2 * e : ℝ) = ((5 : ℕ) : ℝ) + e * ((2 : ℕ) : ℝ) := by push_cast; ring
    rw [h52, Real.rpow_add hX0, Real.rpow_natCast, Real.rpow_mul_natCast hX0.le]
  have s3 : (X * Y * k) ^ 2 ≤ 2 * C ^ 2 * X ^ (5 + 2 * e) := by
    calc (X * Y * k) ^ 2 = X ^ 2 * Y ^ 2 * k ^ 2 := by ring
      _ ≤ X ^ 2 * (2 * X ^ 3) * (C * X ^ e) ^ 2 := by gcongr
      _ = 2 * C ^ 2 * (X ^ 5 * (X ^ e) ^ 2) := by ring
      _ = 2 * C ^ 2 * X ^ (5 + 2 * e) := by rw [hpow]
  have hA : 0 < |K| + 1 := by positivity
  have hC0 : 0 < C := by rw [hC]; positivity
  have hC' : C * (|K| + 1) = 1 / 2 := by
    rw [hC, div_mul_eq_mul_div, one_mul, div_eq_iff (by positivity)]
    ring
  have hb0 : 0 < 2 * C ^ 2 := by positivity
  have hb1 : 2 * C ^ 2 ≤ 1 := by
    have hCle : C ≤ 1 / 2 := by nlinarith [abs_nonneg K]
    nlinarith
  have f1 : (2 * C ^ 2) ^ q ≤ 2 * C ^ 2 := by
    have := Real.rpow_le_rpow_of_exponent_ge hb0 hb1 hq
    rwa [Real.rpow_one] at this
  have f2 : X ^ ((5 + 2 * e) * q) ≤ X ^ 6 := by
    have := Real.rpow_le_rpow_of_exponent_le hX hexp
    have e6 : X ^ (6 : ℝ) = X ^ 6 := by exact_mod_cast Real.rpow_natCast X 6
    rwa [e6] at this
  have s4 : ((X * Y * k) ^ 2) ^ q ≤ 2 * C ^ 2 * X ^ 6 := by
    calc ((X * Y * k) ^ 2) ^ q ≤ (2 * C ^ 2 * X ^ (5 + 2 * e)) ^ q :=
          Real.rpow_le_rpow (by positivity) s3 hq0
      _ = (2 * C ^ 2) ^ q * X ^ ((5 + 2 * e) * q) := by
          rw [Real.mul_rpow hb0.le (Real.rpow_nonneg hX0.le _), ← Real.rpow_mul hX0.le]
      _ ≤ 2 * C ^ 2 * X ^ 6 :=
          mul_le_mul f1 f2 (Real.rpow_nonneg hX0.le _) hb0.le
  have hX6 : 0 < X ^ 6 := by positivity
  have hK2 : K ^ 2 ≤ (|K| + 1) ^ 2 := by
    rw [← sq_abs K]
    nlinarith [abs_nonneg K]
  have hKC : K ^ 2 * (2 * C ^ 2) < 1 := by
    calc K ^ 2 * (2 * C ^ 2) ≤ (|K| + 1) ^ 2 * (2 * C ^ 2) := by gcongr
      _ = 2 * (C * (|K| + 1)) ^ 2 := by ring
      _ = 1 / 2 := by rw [hC']; norm_num
      _ < 1 := by norm_num
  have s5 : X ^ 6 < K ^ 2 * (2 * C ^ 2) * X ^ 6 := by
    calc X ^ 6 < K ^ 2 * ((X * Y * k) ^ 2) ^ q := s2
      _ ≤ K ^ 2 * (2 * C ^ 2 * X ^ 6) := by gcongr
      _ = K ^ 2 * (2 * C ^ 2) * X ^ 6 := by ring
  have := mul_lt_mul_of_pos_right hKC hX6
  linarith

theorem main : H1 → H2 → (∀ ε : ℝ, ε > 0 → Hall.HallConjectureExp (2⁻¹ - ε)) := by
  intro habc htri ε hε
  set m : ℝ := min ε 1 with hm
  have hm0 : 0 < m := lt_min hε one_pos
  have hmε : m ≤ ε := min_le_left _ _
  obtain ⟨K, hK⟩ := habc (m / 3) (by positivity)
  set C : ℝ := 1 / (2 * (|K| + 1)) with hC
  have hC0 : 0 < C := by positivity
  have hC1 : C < 1 := by
    rw [hC, div_lt_one (by positivity)]
    linarith [abs_nonneg K]
  unfold Hall.HallConjectureExp Hall.HallIneq
  refine ⟨C, hC0, fun x y hxy => ?_⟩
  have hk1 : 1 ≤ |(y : ℝ) ^ 2 - (x : ℝ) ^ 3| := by
    have h : y ^ 2 - x ^ 3 ≠ 0 := sub_ne_zero.mpr hxy
    have := Int.one_le_abs h
    exact_mod_cast this
  have hxr : (x : ℝ) = 0 ∨ 1 ≤ |(x : ℝ)| := by
    rcases eq_or_ne x 0 with h | h
    · left
      simp [h]
    · right
      have := Int.one_le_abs h
      exact_mod_cast this
  have key : C * |(x : ℝ)| ^ (2⁻¹ - ε) < |(y : ℝ) ^ 2 - (x : ℝ) ^ 3| := by
    by_cases htriv : |(x : ℝ)| ^ 3 ≤ |(y : ℝ) ^ 2 - (x : ℝ) ^ 3|
    · exact trivial_case hC0 hC1 (by linarith) hxr hk1 htriv
    push Not at htriv
    have hxpos : 0 < x := by
      by_contra h
      push Not at h
      have hx' : (x : ℝ) ≤ 0 := by exact_mod_cast h
      have h3 : (x : ℝ) ^ 3 ≤ 0 := Odd.pow_nonpos (by decide) hx'
      have hy2 : 0 ≤ (y : ℝ) ^ 2 := sq_nonneg _
      have : |(x : ℝ)| ^ 3 ≤ |(y : ℝ) ^ 2 - (x : ℝ) ^ 3| := by
        rw [abs_of_nonpos hx']
        calc (-(x : ℝ)) ^ 3 = -(x : ℝ) ^ 3 := by ring
          _ ≤ (y : ℝ) ^ 2 - (x : ℝ) ^ 3 := by linarith
          _ ≤ |(y : ℝ) ^ 2 - (x : ℝ) ^ 3| := le_abs_self _
      linarith
    have hy0 : y ≠ 0 := by
      rintro rfl
      have : |((0 : ℤ) : ℝ) ^ 2 - (x : ℝ) ^ 3| = |(x : ℝ)| ^ 3 := by simp [abs_pow]
      linarith
    obtain ⟨X, rfl⟩ := Int.eq_ofNat_of_zero_le hxpos.le
    rw [Int.cast_natCast, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) X)] at htriv ⊢
    have hX0 : 0 < X := by exact_mod_cast hxpos
    have hY0 : 0 < y.natAbs := Int.natAbs_pos.mpr hy0
    have hyy : ((y.natAbs : ℕ) : ℝ) ^ 2 = (y : ℝ) ^ 2 := by
      rw [Nat.cast_natAbs, Int.cast_abs, sq_abs]
    have hXY : y.natAbs ^ 2 ≠ X ^ 3 := by
      intro h
      apply hxy
      have h' : ((y.natAbs ^ 2 : ℕ) : ℤ) = ((X ^ 3 : ℕ) : ℤ) := by rw [h]
      push_cast at h'
      rwa [sq_abs] at h'
    obtain ⟨a, b, c, g, ha, hb, hc, hg, hcop, hsum, hXc, hgR⟩ := htri X y.natAbs hX0 hY0 hXY
    have hab := hK a b c ha hb hc hcop hsum
    have hkabs : ((((y.natAbs : ℤ) ^ 2 - (X : ℤ) ^ 3).natAbs : ℕ) : ℝ) =
        |(y : ℝ) ^ 2 - (X : ℝ) ^ 3| := by
      rw [Int.natAbs_sq, Nat.cast_natAbs]
      push_cast
      rfl
    have hgR' : (g : ℝ) * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ≤
        X * (y.natAbs : ℝ) * |(y : ℝ) ^ 2 - (X : ℝ) ^ 3| := by
      rw [← hkabs]
      exact_mod_cast hgR
    have hY2 : ((y.natAbs : ℕ) : ℝ) ^ 2 ≤ 2 * (X : ℝ) ^ 3 := by
      rw [hyy]
      linarith [le_abs_self ((y : ℝ) ^ 2 - (X : ℝ) ^ 3)]
    have hexp : (5 + 2 * (2⁻¹ - ε)) * (1 + m / 3) ≤ 6 := by
      nlinarith [mul_nonneg hε.le hm0.le]
    exact core (by exact_mod_cast hX0) (Nat.cast_nonneg _) (abs_nonneg _)
      (by exact_mod_cast hg) (Nat.cast_nonneg _) (by linarith) hab (by exact_mod_cast hXc)
      hgR' hY2 hexp hC
  rw [gt_iff_lt]
  exact_mod_cast key

end OMA.R_Hall_weak_hall_conjecture_R2
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Hall.weak_hall_conjecture.R2.H2.lean
section
-- Step Hall.weak_hall_conjecture.R2.H2: hypothesis H2 of reduction Hall.weak_hall_conjecture.R2
-- Credit: @tox5tox5

/-
Let `g = gcd (x³, y²)`. If `y² < x³` take `a = y²/g`, `b = (x³ - y²)/g`, `c = x³/g`; otherwise swap the
roles of `x³` and `y²`. Then `a, c` are coprime, `a + b = c`, and `g c ≥ x³`. Since `a ∣ y²` and
`c ∣ x³` (or the other way round), `rad a ≤ y` and `rad c ≤ x`, while `rad b ≤ b`; so
`g · rad (a b c) ≤ g · x · y · b = x · y · |y² - x³|`.
-/

namespace OMA.Hall_weak_hall_conjecture_R2_H2

lemma rad_mul_le (x y : ℕ) (hx : x ≠ 0) (hy : y ≠ 0) :
    ∏ p ∈ (x * y).primeFactors, p ≤ (∏ p ∈ x.primeFactors, p) * ∏ p ∈ y.primeFactors, p := by
  rw [Nat.primeFactors_mul hx hy, ← Finset.prod_union_inter]
  exact Nat.le_mul_of_pos_right _ (Finset.prod_pos fun p hp =>
    (Nat.prime_of_mem_primeFactors (Finset.mem_inter.mp hp).1).pos)

lemma rad_le_self (n : ℕ) (hn : n ≠ 0) : ∏ p ∈ n.primeFactors, p ≤ n :=
  Nat.le_of_dvd (Nat.pos_of_ne_zero hn) (Nat.prod_primeFactors_dvd n)

lemma rad_le_of_dvd_pow {a x k : ℕ} (hx : x ≠ 0) (_ha0 : a ≠ 0) (ha : a ∣ x ^ k) :
    ∏ p ∈ a.primeFactors, p ≤ x := by
  have hsub : a.primeFactors ⊆ x.primeFactors := by
    intro p hp
    have hpr := Nat.prime_of_mem_primeFactors hp
    exact Nat.mem_primeFactors.mpr
      ⟨hpr, hpr.dvd_of_dvd_pow ((Nat.dvd_of_mem_primeFactors hp).trans ha), hx⟩
  calc ∏ p ∈ a.primeFactors, p ≤ ∏ p ∈ x.primeFactors, p :=
        Finset.prod_le_prod_of_subset_of_one_le hsub
          (fun p hp _ => (Nat.prime_of_mem_primeFactors hp).one_le)
    _ ≤ x := rad_le_self x hx

lemma pairwise_of_sum (A B : ℕ) (hAB : A.Coprime B) :
    ({A, B, A + B} : Set ℕ).Pairwise Nat.Coprime := by
  have h1 : A.Coprime (A + B) := Nat.coprime_self_add_right.mpr hAB
  have h2 : B.Coprime (A + B) := Nat.coprime_add_self_right.mpr hAB.symm
  intro x hx y hy hxy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hxy
    | assumption
    | exact Nat.Coprime.symm (by assumption)

/-- The common step: `U < V`, both divisible by `g`, `U ∣ u^i`, `V ∣ v^j` style bounds. -/
lemma triple {U V g u v : ℕ} (hU : 0 < U) (hlt : U < V) (hg0 : 0 < g) (hgU : g ∣ U)
    (hgV : g ∣ V) (hcop : Nat.Coprime (U / g) (V / g)) (hu : u ≠ 0) (hv : v ≠ 0)
    (hUu : U / g ∣ u ^ 3 ∨ U / g ∣ u ^ 2) (hVv : V / g ∣ v ^ 3 ∨ V / g ∣ v ^ 2) :
    0 < U / g ∧ 0 < (V - U) / g ∧ 0 < V / g ∧
      ({U / g, (V - U) / g, V / g} : Set ℕ).Pairwise Nat.Coprime ∧
      U / g + (V - U) / g = V / g ∧ V ≤ g * (V / g) ∧
      g * ∏ p ∈ (U / g * ((V - U) / g) * (V / g)).primeFactors, p ≤ u * v * (V - U) := by
  have hd : g ∣ V - U := Nat.dvd_sub hgV hgU
  have ha : 0 < U / g := Nat.div_pos (Nat.le_of_dvd hU hgU) hg0
  have hb : 0 < (V - U) / g := Nat.div_pos (Nat.le_of_dvd (by omega) hd) hg0
  have hc : 0 < V / g := Nat.div_pos (Nat.le_of_dvd (by omega) hgV) hg0
  have hsum : U / g + (V - U) / g = V / g := by
    rw [← Nat.add_div_of_dvd_right hgU, Nat.add_sub_cancel' hlt.le]
  have hab : Nat.Coprime (U / g) ((V - U) / g) := by
    have := hcop
    rw [← hsum] at this
    exact Nat.coprime_self_add_right.mp this
  refine ⟨ha, hb, hc, ?_, hsum, (Nat.mul_div_cancel' hgV).symm.le, ?_⟩
  · have := pairwise_of_sum _ _ hab
    rwa [hsum] at this
  · have hra : ∏ p ∈ (U / g).primeFactors, p ≤ u := by
      rcases hUu with h | h
      · exact rad_le_of_dvd_pow hu ha.ne' h
      · exact rad_le_of_dvd_pow hu ha.ne' h
    have hrc : ∏ p ∈ (V / g).primeFactors, p ≤ v := by
      rcases hVv with h | h
      · exact rad_le_of_dvd_pow hv hc.ne' h
      · exact rad_le_of_dvd_pow hv hc.ne' h
    have hrb : ∏ p ∈ ((V - U) / g).primeFactors, p ≤ (V - U) / g := rad_le_self _ hb.ne'
    calc g * ∏ p ∈ (U / g * ((V - U) / g) * (V / g)).primeFactors, p
        ≤ g * ((∏ p ∈ (U / g).primeFactors, p) * (∏ p ∈ ((V - U) / g).primeFactors, p) *
            ∏ p ∈ (V / g).primeFactors, p) := by
          apply Nat.mul_le_mul_left
          calc _ ≤ (∏ p ∈ (U / g * ((V - U) / g)).primeFactors, p) *
                ∏ p ∈ (V / g).primeFactors, p :=
                rad_mul_le _ _ (Nat.mul_ne_zero ha.ne' hb.ne') hc.ne'
            _ ≤ _ := Nat.mul_le_mul_right _ (rad_mul_le _ _ ha.ne' hb.ne')
      _ ≤ g * (u * ((V - U) / g) * v) := by
          apply Nat.mul_le_mul_left
          exact Nat.mul_le_mul (Nat.mul_le_mul hra hrb) hrc
      _ = u * v * (g * ((V - U) / g)) := by ring
      _ = u * v * (V - U) := by rw [Nat.mul_div_cancel' hd]

end OMA.Hall_weak_hall_conjecture_R2_H2

open OMA.Hall_weak_hall_conjecture_R2_H2 in
theorem OMA.proved_Hall_weak_hall_conjecture_R2_H2 : OMA.R_Hall_weak_hall_conjecture_R2.H2 := by
  intro x y hx hy hne
  have hX : 0 < x ^ 3 := by positivity
  have hY : 0 < y ^ 2 := by positivity
  have hg0 : 0 < Nat.gcd (x ^ 3) (y ^ 2) := Nat.gcd_pos_of_pos_left _ hX
  have hgX : Nat.gcd (x ^ 3) (y ^ 2) ∣ x ^ 3 := Nat.gcd_dvd_left _ _
  have hgY : Nat.gcd (x ^ 3) (y ^ 2) ∣ y ^ 2 := Nat.gcd_dvd_right _ _
  have hcop := Nat.coprime_div_gcd_div_gcd hg0
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · -- `y² < x³`
    obtain ⟨ha, hb, hc, hpw, hsum, hle, hrad⟩ :=
      triple (u := y) (v := x) hY hlt hg0 hgY hgX hcop.symm hy.ne' hx.ne'
        (Or.inr (Nat.div_dvd_of_dvd hgY)) (Or.inl (Nat.div_dvd_of_dvd hgX))
    refine ⟨_, _, _, _, ha, hb, hc, hg0, hpw, hsum, hle, ?_⟩
    have habs : ((y : ℤ) ^ 2 - (x : ℤ) ^ 3).natAbs = x ^ 3 - y ^ 2 := by
      have e : (y : ℤ) ^ 2 - (x : ℤ) ^ 3 = -((x ^ 3 - y ^ 2 : ℕ) : ℤ) := by
        push_cast [Nat.cast_sub hlt.le]
        ring
      rw [e, Int.natAbs_neg, Int.natAbs_natCast]
    rw [habs, mul_comm x y]
    exact hrad
  · -- `x³ < y²`
    obtain ⟨ha, hb, hc, hpw, hsum, hle, hrad⟩ :=
      triple (u := x) (v := y) hX hgt hg0 hgX hgY hcop hx.ne' hy.ne'
        (Or.inl (Nat.div_dvd_of_dvd hgX)) (Or.inr (Nat.div_dvd_of_dvd hgY))
    refine ⟨_, _, _, _, ha, hb, hc, hg0, hpw, hsum, hgt.le.trans hle, ?_⟩
    have habs : ((y : ℤ) ^ 2 - (x : ℤ) ^ 3).natAbs = y ^ 2 - x ^ 3 := by
      have e : (y : ℤ) ^ 2 - (x : ℤ) ^ 3 = ((y ^ 2 - x ^ 3 : ℕ) : ℤ) := by
        push_cast [Nat.cast_sub hgt.le]
        ring
      rw [e, Int.natAbs_natCast]
    rw [habs]
    exact hrad
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos936.erdos_936.variants.two_pow_add_one.R3.lean
section
-- Reduction Erdos936.erdos_936.variants.two_pow_add_one.R3 of Erdős Problem 936 — two pow add one
-- Credit: @tox5tox5

/-
# `2^n + 1` is powerful only finitely often, from the abc conjecture

Apply abc to the coprime triple `(1, 2^n, c)` with `c = 2^n + 1`, `n ≥ 1`. As `c` is odd,
`rad (2^n · c) = 2 · rad c`. If `c` is powerful then `rad c ^ 2 ∣ c`, so `rad c ≤ √c` and the radical
of the triple is at most `2 √c`. abc at `ε = 1/2` gives `c < K (2 √c)^(3/2) = 2^(3/2) K c^(3/4)`, so
`c < 64 K^4`: only finitely many `n` remain.

* `H1` (the hard part): the abc conjecture in its constant form. This is the statement of
  `ABC.abc.variants.lt_constant_mul`, with the radical written out as the product of the prime
  factors.
* `H2` (elementary): the radical of a powerful number squared divides it (word for word the step
  `Erdos936.erdos_936.variants.factorial_add_one.R1.H1`).

Remarks.
* `R1` of this problem shows the target is equivalent to "for large `n`, `2^n + 1` has a
  non-Wieferich prime factor not dividing `n`". Silverman (1988) proved infinitely many
  non-Wieferich primes under abc; this reduction gives the stronger statement for `2^n + 1`
  under abc directly.
* So every step of this tree except the abc step is elementary.
-/

open Filter

namespace OMA.R_Erdos936_erdos_936_variants_two_pow_add_one_R3

/-- The abc conjecture, constant form (the statement of `ABC.abc.variants.lt_constant_mul`, with
the radical written out). -/
def H1 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

/-- The square of the radical of a powerful number divides it. -/
def H2 : Prop :=
  ∀ c : ℕ, 0 < c → c.Powerful → (∏ p ∈ c.primeFactors, p) ^ 2 ∣ c

lemma pairwise_of_sum (A B : ℕ) (hAB : A.Coprime B) :
    ({A, B, A + B} : Set ℕ).Pairwise Nat.Coprime := by
  have h1 : A.Coprime (A + B) := Nat.coprime_self_add_right.mpr hAB
  have h2 : B.Coprime (A + B) := Nat.coprime_add_self_right.mpr hAB.symm
  intro x hx y hy hxy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hxy
    | assumption
    | exact Nat.Coprime.symm (by assumption)

lemma rad_one_two_pow_mul {n c : ℕ} (hn : n ≠ 0) (hc0 : c ≠ 0) (hc : Odd c) :
    ∏ p ∈ (1 * 2 ^ n * c).primeFactors, p = 2 * ∏ p ∈ c.primeFactors, p := by
  have h2 : 2 ∉ c.primeFactors := fun h =>
    (Nat.not_even_iff_odd.mpr hc) (even_iff_two_dvd.mpr (Nat.dvd_of_mem_primeFactors h))
  rw [one_mul, Nat.primeFactors_mul (pow_ne_zero _ two_ne_zero) hc0,
    Nat.primeFactors_pow _ hn, Nat.Prime.primeFactors Nat.prime_two, ← Finset.insert_eq,
    Finset.prod_insert h2]

theorem main : H1 → H2 → Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1) := by
  intro habc hrad
  obtain ⟨K, hK⟩ := habc (1 / 2) (by norm_num)
  change ∀ᶠ n : ℕ in atTop, ¬ (2 ^ n + 1).Powerful
  filter_upwards [eventually_ge_atTop (⌈64 * K ^ 4⌉₊ + 1)] with n hn hpow
  have hn0 : n ≠ 0 := by omega
  have hnlt : n < 2 ^ n := Nat.lt_two_pow_self
  set c : ℕ := 2 ^ n + 1 with hc
  have hc0 : 0 < c := by omega
  have hodd : Odd c := by
    rw [hc]; exact Even.add_one ((Nat.even_pow' hn0).mpr even_two)
  set R : ℕ := ∏ p ∈ c.primeFactors, p with hR
  have hR2 : R ^ 2 ≤ c := Nat.le_of_dvd hc0 (hrad c hc0 hpow)
  have hcop : ({1, 2 ^ n, c} : Set ℕ).Pairwise Nat.Coprime := by
    have := pairwise_of_sum 1 (2 ^ n) (Nat.coprime_one_left _)
    rwa [Nat.add_comm 1 (2 ^ n)] at this
  have hCK := hK 1 (2 ^ n) c one_pos (by positivity) hc0 hcop (by omega)
  rw [rad_one_two_pow_mul hn0 hc0.ne' hodd] at hCK
  set r : ℝ := ((2 * R : ℕ) : ℝ) with hr
  have hr0 : 0 ≤ r := by positivity
  have hcR : (0 : ℝ) < c := by exact_mod_cast hc0
  have hr4 : (r ^ (1 + 1 / 2 : ℝ)) ^ 4 = r ^ 6 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hr0, ← Real.rpow_natCast]
    norm_num
  have hr2 : r ^ 2 ≤ 4 * (c : ℝ) := by
    have hR2' : (R : ℝ) ^ 2 ≤ c := by exact_mod_cast hR2
    rw [hr]; push_cast; nlinarith
  have hc4 : (c : ℝ) ^ 4 < K ^ 4 * r ^ 6 := by
    have := pow_lt_pow_left₀ hCK hcR.le (by norm_num : (4 : ℕ) ≠ 0)
    rwa [mul_pow, hr4] at this
  have hr6 : r ^ 6 ≤ 64 * (c : ℝ) ^ 3 := by
    calc r ^ 6 = (r ^ 2) ^ 3 := by ring
      _ ≤ (4 * (c : ℝ)) ^ 3 := by gcongr
      _ = 64 * c ^ 3 := by ring
  have hK4 : 0 ≤ K ^ 4 := by positivity
  have hc3 : (0 : ℝ) < c ^ 3 := by positivity
  have hlt : (c : ℝ) < 64 * K ^ 4 := by
    by_contra hge
    push Not at hge
    have h1 : 64 * K ^ 4 * (c : ℝ) ^ 3 ≤ c * c ^ 3 := mul_le_mul_of_nonneg_right hge hc3.le
    have h2 : K ^ 4 * r ^ 6 ≤ K ^ 4 * (64 * (c : ℝ) ^ 3) := mul_le_mul_of_nonneg_left hr6 hK4
    have e : (c : ℝ) ^ 4 = c * c ^ 3 := by ring
    linarith
  have hnc : (n : ℝ) < c := by exact_mod_cast (by omega : n < c)
  have hceil : 64 * K ^ 4 ≤ (⌈64 * K ^ 4⌉₊ : ℝ) := Nat.le_ceil _
  have hn' : (⌈64 * K ^ 4⌉₊ : ℝ) + 1 ≤ n := by exact_mod_cast hn
  linarith

end OMA.R_Erdos936_erdos_936_variants_two_pow_add_one_R3
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.two_pow_add_one.R3.H2.lean
section
-- Step Erdos936.erdos_936.variants.two_pow_add_one.R3.H2: hypothesis H2 of reduction Erdos936.erdos_936.variants.two_pow_add_one.R3
-- Credit: @tox5tox5
-- Same argument as the proof of Erdos936.erdos_936.variants.factorial_add_one.R1.H1 (by NoahPuckett-IO).
-- Write c as the product of p ^ v_p(c) over its prime factors; powerful means every v_p(c) is at least 2.

theorem OMA.proved_Erdos936_erdos_936_variants_two_pow_add_one_R3_H2 : OMA.R_Erdos936_erdos_936_variants_two_pow_add_one_R3.H2 := by
  intro c hc hpow
  rw [← Finset.prod_pow]
  conv_rhs => rw [Nat.prod_primeFactors_pow_factorization hc.ne']
  refine Finset.prod_dvd_prod_of_dvd _ _ fun p hp => ?_
  have hprime := Nat.prime_of_mem_primeFactors hp
  exact Nat.pow_dvd_pow p ((hprime.pow_dvd_iff_le_factorization hc.ne').mp (hpow p hp))
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos936.erdos_936.variants.factorial_add_one.R1.lean
section
/-
The factorial-plus-one case of the conditional argument of Cushing and
Pascoe, Theorem 4.1 of [Powerful numbers and the ABC-conjecture](https://arxiv.org/abs/1611.01192).
A fixed exponent of 3/2 in an abc bound suffices for the triples
(1, n!, n!+1). The radical of n! is the primorial of n.
-/

open Finset Filter Nat

namespace OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1

/-- The square of the radical divides each positive powerful number. -/
def H1 : Prop :=
  ∀ c : ℕ, 0 < c → c.Powerful → (∏ p ∈ c.primeFactors, p) ^ 2 ∣ c

/-- Factorials eventually dominate every fixed power of the primorial. -/
def H2 : Prop :=
  ∀ C e : ℕ, ∀ᶠ n : ℕ in atTop, C * (primorial n) ^ e < n.factorial

/-- The remaining abc estimate for factorials, written with integer powers. -/
def H3 : Prop :=
  ∃ C : ℕ, ∀ n : ℕ,
    let c := n.factorial + 1
    c ^ 2 ≤ C * (primorial n * (∏ p ∈ c.primeFactors, p)) ^ 3

section Proof

theorem main : H1 → H2 → H3 → Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1) := by
  intro radicalSquare growth ⟨C, hABC⟩
  change ∀ᶠ n : ℕ in atTop, ¬ (n.factorial + 1).Powerful
  filter_upwards [growth (C ^ 2) 6] with n hn
  intro hpower
  let c := n.factorial + 1
  let r := ∏ p ∈ c.primeFactors, p
  have hc : 0 < c := by dsimp [c]; positivity
  have hr : r ^ 2 ≤ c := Nat.le_of_dvd hc (radicalSquare c hc hpower)
  have hABCn : c ^ 2 ≤ C * (primorial n * r) ^ 3 := hABC n
  have hbound : c * c ^ 3 ≤ (C ^ 2 * (primorial n) ^ 6) * c ^ 3 := by
    calc
      c * c ^ 3 = (c ^ 2) ^ 2 := by ring
      _ ≤ (C * (primorial n * r) ^ 3) ^ 2 := Nat.pow_le_pow_left hABCn 2
      _ = (C ^ 2 * (primorial n) ^ 6) * (r ^ 2) ^ 3 := by ring
      _ ≤ (C ^ 2 * (primorial n) ^ 6) * c ^ 3 :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr 3)
  have hcancel := Nat.le_of_mul_le_mul_right hbound (Nat.pow_pos hc)
  have hfac : n.factorial ≤ c := by simp [c]
  exact (not_le_of_gt hn) (hfac.trans hcancel)

end Proof

end OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_add_one.R1.H1.lean
section
/-
The squares of distinct prime divisors are pairwise coprime. Since each
square divides a powerful number, their product divides it as well.
Credits to NoahPuckett-IO and thatoneguy006 for the earlier proofs.
-/

open Nat in
theorem OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H1 : OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1.H1 := by
  intro c _ h
  rw [← Finset.prod_pow]
  refine Finset.prod_dvd_of_isRelPrime ?_ h
  intro p hp q hq hn
  exact coprime_iff_isRelPrime.mp
    (coprime_pow_primes _ _ (prime_of_mem_primeFactors hp) (prime_of_mem_primeFactors hq) hn)
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_add_one.R1.H2.lean
section
-- Shortens the merged factorial/primorial comparison credited to @NoahPuckett-IO.
-- Uses the natural-number bound from @sebastianbachmaier's add-one proof, PR #9084.

theorem OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H2 : OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1.H2 := by
  intro C e
  filter_upwards [Nat.eventually_mul_pow_lt_factorial_sub C (4 ^ e) 0] with n hn
  refine lt_of_le_of_lt ?_ hn
  rw [← pow_mul, mul_comm e n, pow_mul]
  gcongr
  exact primorial_le_four_pow n
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1.lean
section
-- Reduction Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1 of step Erdos936.erdos_936.variants.factorial_add_one.R1.H3
-- Credit: @tox5tox5

/-
# The factorial abc estimate from the abc conjecture

The step asks for one constant `C` with `(n! + 1)² ≤ C (primorial n · rad (n! + 1))³` for all `n`.
This is the abc conjecture at `ε = 1/2` for the coprime triples `(1, n!, n! + 1)`.

* `H1` (the hard part): the abc conjecture in its constant form. This is the statement of
  `ABC.abc.variants.lt_constant_mul`, with the radical written out as the product of the prime
  factors.
* `H2` (elementary): the radical is submultiplicative.
* `H3` (elementary): the radical of `n!` is at most the primorial of `n`.

Proof of `main`: abc at `ε = 1/2` gives `c < K · rad (n! · c) ^ (3/2)` with `c = n! + 1`. By `H2` and
`H3`, `rad (n! · c) ≤ primorial n · rad c`. Squaring gives `c² < K² (primorial n · rad c)³`, and
`C = ⌈K²⌉ + 1` works for every `n`.
-/

namespace OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1

/-- The abc conjecture, constant form (the statement of `ABC.abc.variants.lt_constant_mul`, with
the radical written out). -/
def H1 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

/-- The radical is submultiplicative. -/
def H2 : Prop :=
  ∀ x y : ℕ, x ≠ 0 → y ≠ 0 →
    ∏ p ∈ (x * y).primeFactors, p ≤ (∏ p ∈ x.primeFactors, p) * ∏ p ∈ y.primeFactors, p

/-- The radical of `n!` is at most the primorial of `n`. -/
def H3 : Prop :=
  ∀ n : ℕ, ∏ p ∈ n.factorial.primeFactors, p ≤ primorial n

lemma pairwise_of_sum (A B : ℕ) (hAB : A.Coprime B) :
    ({A, B, A + B} : Set ℕ).Pairwise Nat.Coprime := by
  have h1 : A.Coprime (A + B) := Nat.coprime_self_add_right.mpr hAB
  have h2 : B.Coprime (A + B) := Nat.coprime_add_self_right.mpr hAB.symm
  intro x hx y hy hxy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hxy
    | assumption
    | exact Nat.Coprime.symm (by assumption)

theorem main : H1 → H2 → H3 → OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1.H3 := by
  intro habc hmul hfac
  obtain ⟨K, hK⟩ := habc (1 / 2) (by norm_num)
  refine ⟨⌈K ^ 2⌉₊ + 1, fun n => ?_⟩
  show (n.factorial + 1) ^ 2 ≤
    (⌈K ^ 2⌉₊ + 1) * (primorial n * ∏ p ∈ (n.factorial + 1).primeFactors, p) ^ 3
  have hF0 : 0 < n.factorial := Nat.factorial_pos n
  have hcop : ({1, n.factorial, n.factorial + 1} : Set ℕ).Pairwise Nat.Coprime := by
    have := pairwise_of_sum 1 n.factorial (Nat.coprime_one_left _)
    rwa [Nat.add_comm 1 n.factorial] at this
  have hCK := hK 1 n.factorial (n.factorial + 1) one_pos hF0 (by omega) hcop (by omega)
  have hrad : ∏ p ∈ (1 * n.factorial * (n.factorial + 1)).primeFactors, p ≤
      primorial n * ∏ p ∈ (n.factorial + 1).primeFactors, p := by
    rw [one_mul]
    calc _ ≤ (∏ p ∈ n.factorial.primeFactors, p) * ∏ p ∈ (n.factorial + 1).primeFactors, p :=
          hmul _ _ hF0.ne' (by omega)
      _ ≤ _ := Nat.mul_le_mul_right _ (hfac n)
  set r : ℝ := ((∏ p ∈ (1 * n.factorial * (n.factorial + 1)).primeFactors, p : ℕ) : ℝ) with hr
  set P : ℕ := primorial n with hP
  set R : ℕ := ∏ p ∈ (n.factorial + 1).primeFactors, p with hR
  set c : ℕ := n.factorial + 1 with hc
  have hr0 : 0 ≤ r := by positivity
  have hc0 : (0 : ℝ) < c := by rw [hc]; positivity
  have hrPR : r ≤ (P : ℝ) * R := by rw [hr]; exact_mod_cast hrad
  have hrp : (r ^ (1 + 1 / 2 : ℝ)) ^ 2 = r ^ 3 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hr0, ← Real.rpow_natCast]
    norm_num
  have hc2 : (c : ℝ) ^ 2 < K ^ 2 * r ^ 3 := by
    have := pow_lt_pow_left₀ hCK hc0.le (by norm_num : (2 : ℕ) ≠ 0)
    rwa [mul_pow, hrp] at this
  have hK2 : K ^ 2 ≤ ((⌈K ^ 2⌉₊ : ℕ) : ℝ) + 1 := by linarith [Nat.le_ceil (K ^ 2)]
  have hlt : ((c ^ 2 : ℕ) : ℝ) < (((⌈K ^ 2⌉₊ + 1) * (P * R) ^ 3 : ℕ) : ℝ) := by
    push_cast
    calc (c : ℝ) ^ 2 < K ^ 2 * r ^ 3 := hc2
      _ ≤ K ^ 2 * ((P : ℝ) * R) ^ 3 := by gcongr
      _ ≤ (((⌈K ^ 2⌉₊ : ℕ) : ℝ) + 1) * ((P : ℝ) * R) ^ 3 :=
          mul_le_mul_of_nonneg_right hK2 (by positivity)
  exact_mod_cast hlt.le

end OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1.H2.lean
section
-- Step Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1.H2: hypothesis H2 of reduction Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1
-- Credit: @tox5tox5

/-
The primes of `x * y` are the union of the primes of `x` and of `y`, so the product over them is the
product over `x`'s primes times the product over `y`'s primes, divided by the product over the
common primes (which is at least 1).
-/

theorem OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1_H2 : OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1.H2 := by
  intro x y hx hy
  rw [Nat.primeFactors_mul hx hy, ← Finset.prod_union_inter]
  exact Nat.le_mul_of_pos_right _ (Finset.prod_pos fun p hp =>
    (Nat.prime_of_mem_primeFactors (Finset.mem_inter.mp hp).1).pos)
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1.H3.lean
section
theorem OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1_H3 : OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1.H3 := by
  intro n
  unfold primorial
  apply Finset.prod_le_prod_of_subset_of_one_le
  · intro p hp
    have hpp := Nat.prime_of_mem_primeFactors hp
    have hd := Nat.dvd_of_mem_primeFactors hp
    rw [hpp.dvd_factorial] at hd
    simp [Finset.mem_filter, Finset.mem_range, hpp]
    omega
  · intro p hp _
    exact (Finset.mem_filter.mp hp).2.one_le
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.lean
section
-- Reduction Erdos936.erdos_936.variants.factorial_sub_one.R1 of Erdős Problem 936 (n! - 1 case)
-- Source: Cushing and Pascoe, Powerful numbers and the ABC-conjecture, arXiv:1611.01192
-- Credit: @LordMike
-- Each H becomes its own step once this file is accepted. Proving all of them closes the problem.

/-
# n! - 1 is powerful only finitely often, from an abc estimate

The factorial-minus-one case of the conditional argument of Cushing and Pascoe, Theorem 4.1 of
*Powerful numbers and the ABC-conjecture* (arXiv:1611.01192). It mirrors the merged reduction
`Erdos936.erdos_936.variants.factorial_add_one.R1` (by @dk8827).

* `H1` (elementary): the square of the radical divides each positive powerful number. This is
  word for word `H1` of `Erdos936.erdos_936.variants.factorial_add_one.R1`.
* `H2` (elementary): factorials eventually dominate every fixed power of the primorial. This is
  word for word `H2` of `Erdos936.erdos_936.variants.factorial_add_one.R1`.
* `H3` (open core): the abc inequality with exponent 3/2 for the triples `(1, n! - 1, n!)`,
  whose radical is `primorial n * rad (n! - 1)`. It is a special case of the abc conjecture with
  `ε = 1/2`, written with integer powers.

`main`: if `c = n! - 1` is powerful then `rad c ^ 2 ≤ c < n!` by `H1`. Squaring `H3` gives
`(n!)^4 ≤ C^2 (primorial n)^6 (rad c)^6 ≤ C^2 (primorial n)^6 (n!)^3`, so
`n! ≤ C^2 (primorial n)^6`, which fails for large `n` by `H2`.
-/

open Finset Filter Nat

namespace OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1

/-- The square of the radical divides each positive powerful number. -/
def H1 : Prop :=
  ∀ c : ℕ, 0 < c → c.Powerful → (∏ p ∈ c.primeFactors, p) ^ 2 ∣ c

/-- Factorials eventually dominate every fixed power of the primorial. -/
def H2 : Prop :=
  ∀ C e : ℕ, ∀ᶠ n : ℕ in atTop, C * (primorial n) ^ e < n.factorial

/-- The abc estimate with exponent 3/2 for the triples `(1, n! - 1, n!)`, written with
integer powers. -/
def H3 : Prop :=
  ∃ C : ℕ, ∀ n : ℕ,
    let c := n.factorial - 1
    n.factorial ^ 2 ≤ C * (primorial n * (∏ p ∈ c.primeFactors, p)) ^ 3

theorem main : H1 → H2 → H3 → Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1) := by
  intro radicalSquare growth ⟨C, hABC⟩
  change ∀ᶠ n : ℕ in atTop, ¬ (n.factorial - 1).Powerful
  filter_upwards [growth (C ^ 2) 6, eventually_ge_atTop 2] with n hn hn2
  intro hpower
  let m := n.factorial
  let c := n.factorial - 1
  let r := ∏ p ∈ c.primeFactors, p
  have hm : 0 < m := n.factorial_pos
  have hm2 : 2 ≤ m := hn2.trans n.self_le_factorial
  have hc : 0 < c := by dsimp [c]; omega
  have hcm : c ≤ m := Nat.sub_le _ _
  have hr : r ^ 2 ≤ m := (Nat.le_of_dvd hc (radicalSquare c hc hpower)).trans hcm
  have hABCn : m ^ 2 ≤ C * (primorial n * r) ^ 3 := hABC n
  have hbound : m * m ^ 3 ≤ (C ^ 2 * (primorial n) ^ 6) * m ^ 3 := by
    calc
      m * m ^ 3 = (m ^ 2) ^ 2 := by ring
      _ ≤ (C * (primorial n * r) ^ 3) ^ 2 := Nat.pow_le_pow_left hABCn 2
      _ = (C ^ 2 * (primorial n) ^ 6) * (r ^ 2) ^ 3 := by ring
      _ ≤ (C ^ 2 * (primorial n) ^ 6) * m ^ 3 :=
        Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr 3)
  have hcancel := Nat.le_of_mul_le_mul_right hbound (Nat.pow_pos hm)
  exact (not_le_of_gt hn) hcancel

end OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_sub_one.R1.H1.lean
section
/-
The squares of distinct prime divisors are pairwise coprime. Since each
square divides a powerful number, their product divides it as well.
Credits to NoahPuckett-IO and thatoneguy006 for the earlier proofs.
-/

open Nat in
theorem OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H1 : OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1.H1 := by
  intro c _ h
  rw [← Finset.prod_pow]
  refine Finset.prod_dvd_of_isRelPrime ?_ h
  intro p hp q hq hn
  exact coprime_iff_isRelPrime.mp
    (coprime_pow_primes _ _ (prime_of_mem_primeFactors hp) (prime_of_mem_primeFactors hq) hn)
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_sub_one.R1.H2.lean
section
-- Shortens the factorial/primorial comparison by @Raimo33, adapted from the add-one case.
-- Uses the natural-number bound from @sebastianbachmaier's add-one proof, PR #9084.

theorem OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H2 : OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1.H2 := by
  intro C e
  filter_upwards [Nat.eventually_mul_pow_lt_factorial_sub C (4 ^ e) 0] with n hn
  refine lt_of_le_of_lt ?_ hn
  rw [← pow_mul, mul_comm e n, pow_mul]
  gcongr
  exact primorial_le_four_pow n
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.lean
section
-- Reduction Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1 of step Erdos936.erdos_936.variants.factorial_sub_one.R1.H3
-- Credit: @tox5tox5

/-
# The factorial-minus-one abc estimate from the abc conjecture

The step asks for one constant `C` with `(n!)² ≤ C (primorial n · rad (n! - 1))³` for all `n`.
For `n ≥ 2` this is the abc conjecture at `ε = 1/2` for the coprime triples `(1, n! - 1, n!)`.
For `n ≤ 1` both sides are explicit (`n! = 1`, and the radical of `0` is the empty product).

* `H1` (the hard part): the abc conjecture in its constant form. This is the statement of
  `ABC.abc.variants.lt_constant_mul`, with the radical written out as the product of the prime
  factors. It is word for word `H1` of `Erdos936.erdos_936.variants.factorial_add_one.R1.H3.R1`.
* `H2` (elementary): the radical is submultiplicative (word for word `H2` of that reduction).
* `H3` (elementary): the radical of `n!` is at most the primorial of `n` (word for word `H3` of
  that reduction).

Proof of `main`: abc at `ε = 1/2` gives `n! < K · rad ((n! - 1) · n!) ^ (3/2)`. By `H2` and `H3`,
`rad ((n! - 1) · n!) ≤ primorial n · rad (n! - 1)`. Squaring gives the bound with `C = ⌈K²⌉ + 1`,
and this `C` also covers `n ≤ 1`.
-/

namespace OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1

/-- The abc conjecture, constant form (the statement of `ABC.abc.variants.lt_constant_mul`, with
the radical written out). -/
def H1 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

/-- The radical is submultiplicative. -/
def H2 : Prop :=
  ∀ x y : ℕ, x ≠ 0 → y ≠ 0 →
    ∏ p ∈ (x * y).primeFactors, p ≤ (∏ p ∈ x.primeFactors, p) * ∏ p ∈ y.primeFactors, p

/-- The radical of `n!` is at most the primorial of `n`. -/
def H3 : Prop :=
  ∀ n : ℕ, ∏ p ∈ n.factorial.primeFactors, p ≤ primorial n

lemma pairwise_of_sum (A B : ℕ) (hAB : A.Coprime B) :
    ({A, B, A + B} : Set ℕ).Pairwise Nat.Coprime := by
  have h1 : A.Coprime (A + B) := Nat.coprime_self_add_right.mpr hAB
  have h2 : B.Coprime (A + B) := Nat.coprime_add_self_right.mpr hAB.symm
  intro x hx y hy hxy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hxy
    | assumption
    | exact Nat.Coprime.symm (by assumption)

theorem main : H1 → H2 → H3 → OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1.H3 := by
  intro habc hmul hfac
  obtain ⟨K, hK⟩ := habc (1 / 2) (by norm_num)
  refine ⟨⌈K ^ 2⌉₊ + 1, fun n => ?_⟩
  show n.factorial ^ 2 ≤
    (⌈K ^ 2⌉₊ + 1) * (primorial n * ∏ p ∈ (n.factorial - 1).primeFactors, p) ^ 3
  have hX : 0 < primorial n * ∏ p ∈ (n.factorial - 1).primeFactors, p := by
    refine Nat.mul_pos ?_ (Finset.prod_pos fun p hp => (Nat.prime_of_mem_primeFactors hp).pos)
    unfold primorial
    exact Finset.prod_pos fun p hp => (Finset.mem_filter.mp hp).2.pos
  rcases Nat.lt_or_ge n 2 with hn | hn
  · have h1 : n.factorial = 1 := by interval_cases n <;> rfl
    have hX1 := Nat.one_le_pow 3 _ hX
    rw [h1] at hX1 ⊢
    calc 1 ^ 2 = 1 * 1 := by norm_num
      _ ≤ _ := Nat.mul_le_mul (by omega) hX1
  have hF2 : 2 ≤ n.factorial := le_trans hn (Nat.self_le_factorial n)
  have hcop : ({1, n.factorial - 1, n.factorial} : Set ℕ).Pairwise Nat.Coprime := by
    have := pairwise_of_sum 1 (n.factorial - 1) (Nat.coprime_one_left _)
    rwa [show 1 + (n.factorial - 1) = n.factorial by omega] at this
  have hCK := hK 1 (n.factorial - 1) n.factorial one_pos (by omega) (by omega) hcop (by omega)
  have hrad : ∏ p ∈ (1 * (n.factorial - 1) * n.factorial).primeFactors, p ≤
      primorial n * ∏ p ∈ (n.factorial - 1).primeFactors, p := by
    rw [one_mul]
    calc _ ≤ (∏ p ∈ (n.factorial - 1).primeFactors, p) * ∏ p ∈ n.factorial.primeFactors, p :=
          hmul _ _ (by omega) (by omega)
      _ ≤ (∏ p ∈ (n.factorial - 1).primeFactors, p) * primorial n :=
          Nat.mul_le_mul_left _ (hfac n)
      _ = _ := Nat.mul_comm _ _
  set r : ℝ := ((∏ p ∈ (1 * (n.factorial - 1) * n.factorial).primeFactors, p : ℕ) : ℝ) with hr
  set P : ℕ := primorial n with hP
  set R : ℕ := ∏ p ∈ (n.factorial - 1).primeFactors, p with hR
  set F : ℕ := n.factorial with hF
  have hr0 : 0 ≤ r := by positivity
  have hF0 : (0 : ℝ) < F := by exact_mod_cast (by omega : 0 < F)
  have hrPR : r ≤ (P : ℝ) * R := by rw [hr]; exact_mod_cast hrad
  have hrp : (r ^ (1 + 1 / 2 : ℝ)) ^ 2 = r ^ 3 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hr0, ← Real.rpow_natCast]
    norm_num
  have hF2' : (F : ℝ) ^ 2 < K ^ 2 * r ^ 3 := by
    have := pow_lt_pow_left₀ hCK hF0.le (by norm_num : (2 : ℕ) ≠ 0)
    rwa [mul_pow, hrp] at this
  have hK2 : K ^ 2 ≤ ((⌈K ^ 2⌉₊ : ℕ) : ℝ) + 1 := by linarith [Nat.le_ceil (K ^ 2)]
  have hlt : ((F ^ 2 : ℕ) : ℝ) < (((⌈K ^ 2⌉₊ + 1) * (P * R) ^ 3 : ℕ) : ℝ) := by
    push_cast
    calc (F : ℝ) ^ 2 < K ^ 2 * r ^ 3 := hF2'
      _ ≤ K ^ 2 * ((P : ℝ) * R) ^ 3 := by gcongr
      _ ≤ (((⌈K ^ 2⌉₊ : ℕ) : ℝ) + 1) * ((P : ℝ) * R) ^ 3 :=
          mul_le_mul_of_nonneg_right hK2 (by positivity)
  exact_mod_cast hlt.le

end OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H2.lean
section
-- Step Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H2: hypothesis H2 of reduction Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1
-- Credit: @tox5tox5

/-
The primes of `x * y` are the union of the primes of `x` and of `y`, so the product over them is the
product over `x`'s primes times the product over `y`'s primes, divided by the product over the
common primes (which is at least 1).
-/

theorem OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1_H2 : OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1.H2 := by
  intro x y hx hy
  rw [Nat.primeFactors_mul hx hy, ← Finset.prod_union_inter]
  exact Nat.le_mul_of_pos_right _ (Finset.prod_pos fun p hp =>
    (Nat.prime_of_mem_primeFactors (Finset.mem_inter.mp hp).1).pos)
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos936.erdos_936.variants.factorial_sub_one.R1.H3.R1.H3.lean
section
theorem OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1_H3 : OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1.H3 := by
  intro n
  unfold primorial
  apply Finset.prod_le_prod_of_subset_of_one_le
  · intro p hp
    rw [Nat.mem_primeFactors] at hp
    obtain ⟨hpp, hd, _⟩ := hp
    rw [Finset.mem_filter, Finset.mem_range]
    exact ⟨Nat.lt_succ_of_le ((hpp.dvd_factorial).1 hd), hpp⟩
  · intro p hp _
    rw [Finset.mem_filter] at hp
    exact hp.2.one_lt.le
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos935.erdos_935.parts.iii.R1.lean
section
-- Reduction Erdos935.erdos_935.parts.iii.R1 of Erdős Problem 935 (Part iii)
-- Credit: @Oceanswave

/-
# Primorial Base-Case (`ℓ = 2`) Reduction of Erdős Problem 935 (Part iii)

Reduces Erdős Problem 935(iii) (`Q_2(n(n+1)⋯(n+ℓ)) / n^(ℓ+1) → 0` for all `ℓ ≥ 2`) to the single
base case `ℓ = 2`:
1. `H1`: **Primorial Reduction from Arbitrary `ℓ ≥ 2` to `ℓ = 2`** — any prime `p` dividing both
   `A = n(n+1)(n+2)` and `B = (n+3)⋯(n+ℓ)` satisfies `p ≤ ℓ`, yielding the exact divisibility
   `Q_2(A * B) ∣ (∏_{p ≤ ℓ} p) * Q_2(A) * B` and hence `Q_2(A * B) / n^(ℓ+1) → 0` from `ℓ = 2`.
2. `H2`: **Consecutive-Triple Core (`ℓ = 2`)** — `Q_2(n(n+1)(n+2)) / n^3 → 0` as `n → ∞`.
-/

namespace OMA.R_Erdos935_erdos_935_parts_iii_R1

open Filter
open scoped Classical

/-- Primorial reduction to `ℓ = 2`: `Q_2(n(n+1)(n+2)) / n^3 → 0` implies
`Q_2(n(n+1)⋯(n+ℓ)) / n^(ℓ+1) → 0` for every `ℓ ≥ 2`. -/
def H1 : Prop :=
  Tendsto
    (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ) / (n : ℝ) ^ 3)
    atTop (nhds 0) →
  ∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto
    (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1))
    atTop (nhds 0)

/-- Consecutive-triple powerful-part core (`ℓ = 2`): `Q_2(n(n+1)(n+2)) / n^3 → 0` as `n → ∞`. -/
def H2 : Prop :=
  Tendsto
    (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ) / (n : ℝ) ^ 3)
    atTop (nhds 0)

theorem main : H1 → H2 → (∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0)) := by
  intro h1 h2
  exact h1 h2

end OMA.R_Erdos935_erdos_935_parts_iii_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos935.erdos_935.parts.iii.R1.H1.lean
section
-- Credit: @Oceanswave
/- Primorial reduction of Erdős Problem 935(iii) to `ℓ = 2` (`Erdos935.erdos_935.parts.iii.R1.H1`). -/

open Filter
open scoped Classical

private lemma B_two_ne_zero (m : ℕ) : Erdos367.B 2 m ≠ 0 := by
  unfold Erdos367.B
  rw [Finset.prod_ne_zero_iff]
  intro p hp
  have hp_mem : p ∈ m.factorization.support := (Finset.mem_filter.mp hp).1
  have hp_prime : Nat.Prime p :=
    Nat.prime_of_mem_primeFactors (by simpa [Nat.support_factorization] using hp_mem)
  exact pow_ne_zero _ hp_prime.ne_zero

private lemma B_two_factorization (m p : ℕ) :
    (Erdos367.B 2 m).factorization p =
      if 2 ≤ m.factorization p then m.factorization p else 0 := by
  unfold Erdos367.B
  rw [Nat.factorization_prod]
  · simp only [Finsupp.finsetSum_apply]
    have hterm : ∀ q ∈ m.factorization.support.filter (fun i => 2 ≤ m.factorization i),
        (q ^ m.factorization q).factorization p =
          if q = p then m.factorization p else 0 := by
      intro q hq
      have hq_supp : q ∈ m.factorization.support := (Finset.mem_filter.mp hq).1
      have hq_prime : Nat.Prime q :=
        Nat.prime_of_mem_primeFactors (by simpa [Nat.support_factorization] using hq_supp)
      rw [hq_prime.factorization_pow, Finsupp.single_apply]
      split_ifs with hqp
      · subst hqp; rfl
      · rfl
    rw [Finset.sum_congr rfl hterm, Finset.sum_ite_eq']
    split_ifs with hmem h2 h2
    · rfl
    · exact False.elim (h2 (Finset.mem_filter.mp hmem).2)
    · exfalso; apply hmem
      refine Finset.mem_filter.mpr ⟨Finsupp.mem_support_iff.mpr (by omega), h2⟩
    · rfl
  · intro q hq
    have hq_supp : q ∈ m.factorization.support := (Finset.mem_filter.mp hq).1
    have hq_prime : Nat.Prime q :=
      Nat.prime_of_mem_primeFactors (by simpa [Nat.support_factorization] using hq_supp)
    exact pow_ne_zero _ hq_prime.ne_zero

theorem OMA.proved_Erdos935_erdos_935_parts_iii_R1_H1 : OMA.R_Erdos935_erdos_935_parts_iii_R1.H1 := by
  intro h2 ℓ hℓ
  let P : ℕ := ∏ p ∈ (Finset.Icc 1 ℓ).filter Nat.Prime, p
  have hP_pos : 0 < P := Finset.prod_pos fun p hp => (Finset.mem_filter.mp hp).2.pos
  have hP_fac : ∀ p : ℕ, Nat.Prime p → p ≤ ℓ → P.factorization p = 1 := by
    intro p hp hpℓ
    dsimp only [P]
    rw [Nat.factorization_prod]
    · simp only [Finsupp.finsetSum_apply]
      have hterm : ∀ q ∈ (Finset.Icc 1 ℓ).filter Nat.Prime,
          q.factorization p = if q = p then 1 else 0 := by
        intro q hq
        rw [(Finset.mem_filter.mp hq).2.factorization, Finsupp.single_apply]
      rw [Finset.sum_congr rfl hterm, Finset.sum_ite_eq']
      rw [ite_eq_left (Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hp.one_le, hpℓ⟩, hp⟩)]
    · intro q hq; exact (Finset.mem_filter.mp hq).2.ne_zero
  let C : ℝ := (P : ℝ) * (2 : ℝ) ^ (ℓ - 2)
  have hupper : Tendsto
      (fun n : ℕ => C * (((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ) / (n : ℝ) ^ 3))
      atTop (nhds 0) := by
    simpa [mul_zero] using h2.const_mul C
  refine squeeze_zero' (Eventually.of_forall fun n => by positivity) ?_ hupper
  filter_upwards [eventually_ge_atTop (max ℓ 1)] with n hn
  have hnℓ : ℓ ≤ n := le_trans (le_max_left ℓ 1) hn
  have hn1 : 1 ≤ n := le_trans (le_max_right ℓ 1) hn
  let A : ℕ := ∏ m ∈ Finset.Icc n (n + 2), m
  let B : ℕ := ∏ m ∈ Finset.Icc (n + 3) (n + ℓ), m
  have hA_pos : 0 < A := Finset.prod_pos fun m hm => by have := (Finset.mem_Icc.mp hm).1; omega
  have hB_pos : 0 < B := Finset.prod_pos fun m hm => by have := (Finset.mem_Icc.mp hm).1; omega
  have hsplit : (∏ m ∈ Finset.Icc n (n + ℓ), m) = A * B := by
    have hunion : Finset.Icc n (n + ℓ) = Finset.Icc n (n + 2) ∪ Finset.Icc (n + 3) (n + ℓ) := by
      ext m; simp only [Finset.mem_Icc, Finset.mem_union]; omega
    have hdisj : Disjoint (Finset.Icc n (n + 2)) (Finset.Icc (n + 3) (n + ℓ)) := by
      refine Finset.disjoint_left.mpr fun m hm1 hm2 => ?_
      have := (Finset.mem_Icc.mp hm1).2
      have := (Finset.mem_Icc.mp hm2).1
      omega
    rw [hunion, Finset.prod_union hdisj]
  have hdvd : Erdos367.B 2 (A * B) ∣ P * Erdos367.B 2 A * B := by
    have hrhs_ne : P * Erdos367.B 2 A * B ≠ 0 :=
      mul_ne_zero (mul_ne_zero hP_pos.ne' (B_two_ne_zero A)) hB_pos.ne'
    rw [← Nat.factorization_le_iff_dvd (B_two_ne_zero _) hrhs_ne]
    intro p
    have hAB_fac : (A * B).factorization p = A.factorization p + B.factorization p := by
      rw [Nat.factorization_mul hA_pos.ne' hB_pos.ne', Finsupp.add_apply]
    have hRHS_fac : (P * Erdos367.B 2 A * B).factorization p =
        P.factorization p + (Erdos367.B 2 A).factorization p + B.factorization p := by
      rw [Nat.factorization_mul (mul_ne_zero hP_pos.ne' (B_two_ne_zero A)) hB_pos.ne',
        Nat.factorization_mul hP_pos.ne' (B_two_ne_zero A),
        Finsupp.add_apply, Finsupp.add_apply]
    rw [B_two_factorization, hAB_fac, hRHS_fac, B_two_factorization]
    by_cases hp : Nat.Prime p
    · split_ifs with h2ab hA2
      · omega
      · by_cases hA0 : A.factorization p = 0
        · omega
        · have hA1 : A.factorization p = 1 := by omega
          have hB1 : 1 ≤ B.factorization p := by omega
          have hpA : p ∣ A := Nat.dvd_of_factorization_pos (by omega)
          have hpB : p ∣ B := Nat.dvd_of_factorization_pos (by omega)
          obtain ⟨a, ha, hpa⟩ := hp.prime.exists_mem_finset_dvd hpA
          obtain ⟨b, hb, hpb⟩ := hp.prime.exists_mem_finset_dvd hpB
          have haI := Finset.mem_Icc.mp ha
          have hbI := Finset.mem_Icc.mp hb
          have hpℓ : p ≤ ℓ := by
            have hsub : p ∣ b - a := Nat.dvd_sub hpb hpa
            have hle := Nat.le_of_dvd (by omega) hsub
            omega
          rw [hP_fac p hp hpℓ]
          omega
      · omega
      · omega
    · rw [Nat.factorization_eq_zero_of_not_prime A hp, Nat.factorization_eq_zero_of_not_prime B hp]
      simp
  have hB_le : B ≤ (2 * n) ^ (ℓ - 2) := by
    calc B = ∏ m ∈ Finset.Icc (n + 3) (n + ℓ), m := rfl
      _ ≤ ∏ _m ∈ Finset.Icc (n + 3) (n + ℓ), (2 * n) := by
          refine Finset.prod_le_prod fun m hm => ?_
          have := (Finset.mem_Icc.mp hm).2
          omega
      _ = (2 * n) ^ (Finset.Icc (n + 3) (n + ℓ)).card := Finset.prod_const _
      _ = (2 * n) ^ (ℓ - 2) := by
          rw [Nat.card_Icc]
          congr 1; omega
  have hnat_le : Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) ≤
      P * Erdos367.B 2 A * (2 * n) ^ (ℓ - 2) := by
    rw [hsplit]
    have h1 := Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos hP_pos (Nat.pos_of_ne_zero (B_two_ne_zero A))) hB_pos) hdvd
    exact h1.trans (Nat.mul_le_mul_left _ hB_le)
  have hreal_le : ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) ≤
      C * ((Erdos367.B 2 A : ℕ) : ℝ) * (n : ℝ) ^ (ℓ - 2) := by
    have h1 : ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) ≤
        ((P * Erdos367.B 2 A * (2 * n) ^ (ℓ - 2) : ℕ) : ℝ) := by exact_mod_cast hnat_le
    have h2 : ((P * Erdos367.B 2 A * (2 * n) ^ (ℓ - 2) : ℕ) : ℝ) =
        C * ((Erdos367.B 2 A : ℕ) : ℝ) * (n : ℝ) ^ (ℓ - 2) := by
      dsimp only [C]
      push_cast
      rw [mul_pow]
      ring
    linarith
  have hn_posR : (0 : ℝ) < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
  have hpow_split : (n : ℝ) ^ (ℓ + 1) = (n : ℝ) ^ 3 * (n : ℝ) ^ (ℓ - 2) := by
    rw [← pow_add]
    congr 1; omega
  rw [div_le_iff₀ (pow_pos hn_posR (ℓ + 1)), hpow_split]
  have hEq : C * (((Erdos367.B 2 A : ℕ) : ℝ) / (n : ℝ) ^ 3) * ((n : ℝ) ^ 3 * (n : ℝ) ^ (ℓ - 2)) =
      C * ((Erdos367.B 2 A : ℕ) : ℝ) * (n : ℝ) ^ (ℓ - 2) := by
    have hne : (n : ℝ) ^ 3 ≠ 0 := (pow_pos hn_posR 3).ne'
    field_simp [hne]
  linarith
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos935.erdos_935.parts.iii.R1.H2.R1.lean
section
-- Reduction Erdos935.erdos_935.parts.iii.R1.H2.R1 of step Erdos935.erdos_935.parts.iii.R1.H2
-- Credit: @Oceanswave

/-
# Pure-`ℕ` Cleared-Denominator & Product-Unfolded Reduction of Erdős Problem 935 part (iii) (`R1.H2.R1`)

Reduces `OMA.R_Erdos935_erdos_935_parts_iii_R1.H2` completely out of `Tendsto`, `nhds 0`, `ℝ`,
division, and `Finset.Icc`: unfolds `∏ m ∈ Finset.Icc n (n + 2), m = n * (n + 1) * (n + 2)` and
clears denominators into the pure-`ℕ` inequality
`k * Erdos367.B 2 (n * (n + 1) * (n + 2)) ≤ n ^ 3` for every `k ≥ 1` and all sufficiently large `n`.
-/

namespace OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1

open Filter
open scoped Classical

def H1 : Prop :=
  (∀ k : ℕ, 1 ≤ k → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    k * Erdos367.B 2 (n * (n + 1) * (n + 2)) ≤ n ^ 3) →
  (
    Tendsto
      (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + 2), m) : ℕ) : ℝ) / (n : ℝ) ^ 3)
      atTop (nhds 0)
  )

def H2 : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
    k * Erdos367.B 2 (n * (n + 1) * (n + 2)) ≤ n ^ 3

theorem main : H1 → H2 → OMA.R_Erdos935_erdos_935_parts_iii_R1.H2 :=
  fun h1 h2 => h1 h2

end OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos935.erdos_935.parts.iii.R1.H2.R1.H1.lean
section
/-
Le contrôle à toute précision entière proposé par @Oceanswave entraîne
la limite réelle de la partie (iii) d'Erdős 935.
Source : https://www.erdosproblems.com/935
-/
open Filter

theorem OMA.proved_Erdos935_erdos_935_parts_iii_R1_H2_R1_H1 : OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1.H1 := by
  intro bounds
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  obtain ⟨k, hk⟩ := exists_nat_gt (1 / ε)
  have hkpos : (0 : ℝ) < k := (div_pos one_pos hε).trans hk
  have hprecision : 1 / (k:ℝ) < ε := by
    apply (div_lt_iff₀ hkpos).mpr
    linarith [(div_lt_iff₀ hε).mp hk]
  obtain ⟨N, hN⟩ := bounds k (by exact_mod_cast hkpos)
  filter_upwards [eventually_ge_atTop (max N 1)] with n hn
  have hnpos : 0 < n := (le_max_right N 1).trans hn
  have hp : (∏ m ∈ Finset.Icc n (n+2), m) = n*(n+1)*(n+2) := by
    rw [show n+2 = (n+1)+1 by omega,
        Finset.prod_Icc_succ_top (a := n) (b := n+1) (by omega),
        Finset.prod_Icc_succ_top (a := n) (b := n) (by omega)]
    simp
  have hreal : (k : ℝ) * (Erdos367.B 2 (n*(n+1)*(n+2)) : ℝ) ≤ (n:ℝ)^3 := by
    exact_mod_cast hN n ((le_max_left N 1).trans hn)
  rw [hp, Real.dist_eq, sub_zero, abs_of_nonneg (by positivity)]
  apply lt_of_le_of_lt _ hprecision
  exact (div_le_div_iff₀ (by positivity) hkpos).mpr (by linarith)
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/reductions/Erdos935.erdos_935.parts.iii.R1.H2.R1.H2.R1.lean
section
-- Reduction Erdos935.erdos_935.parts.iii.R1.H2.R1.H2.R1 of step Erdos935.erdos_935.parts.iii.R1.H2.R1.H2
-- Credit: @tox5tox5

/-
# The powerful part of `n(n+1)(n+2)` is `o(n³)`, from the abc conjecture

Write `m = n(n+1)(n+2)`, `Q = Q₂(m)` (`Erdos367.B 2 m`) and `R = rad m`. Splitting `m` into its
squarefree part `s` and `Q` gives `R = s · rad Q` and `rad Q ² ≤ Q`, so `Q · R² ≤ m²` (`H2`).

Apply abc at `ε = 1/4` to the coprime triple `1 + n(n+2) = (n+1)²`, whose radical is `R`:
`(n+1)² < K R^(5/4)`, so `(n+1)¹⁶ < K⁸ R¹⁰`. If `k Q > n³` then `n³ R² < k m²`, so
`n¹⁵ R¹⁰ < k⁵ m¹⁰ ≤ k⁵ (n+1)³⁰`. Together `n¹⁵ < K⁸ k⁵ (n+1)¹⁴ ≤ 2¹⁴ K⁸ k⁵ n¹⁴`, false once
`n > 2¹⁴ K⁸ k⁵`.

* `H1` (the hard part): the abc conjecture in its constant form. This is the statement of
  `ABC.abc.variants.lt_constant_mul`, with the radical written out as the product of the prime
  factors.
* `H2` (elementary): `Q₂(m) · rad(m)² ≤ m²`.

With `R1.H1` of `Erdos935.erdos_935.parts.iii.R1` and `R1.H1` of its `H2.R1`, this makes all of
Erdős 935 (iii) follow from abc.
-/

namespace OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1

/-- The abc conjecture, constant form (the statement of `ABC.abc.variants.lt_constant_mul`, with
the radical written out). -/
def H1 : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

/-- The powerful part times the square of the radical is at most the square. -/
def H2 : Prop :=
  ∀ m : ℕ, 0 < m → Erdos367.B 2 m * (∏ p ∈ m.primeFactors, p) ^ 2 ≤ m ^ 2

lemma pairwise_of_sum (A B : ℕ) (hAB : A.Coprime B) :
    ({A, B, A + B} : Set ℕ).Pairwise Nat.Coprime := by
  have h1 : A.Coprime (A + B) := Nat.coprime_self_add_right.mpr hAB
  have h2 : B.Coprime (A + B) := Nat.coprime_add_self_right.mpr hAB.symm
  intro x hx y hy hxy
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hxy
    | assumption
    | exact Nat.Coprime.symm (by assumption)

lemma primeFactors_triple (n : ℕ) (hn : 1 ≤ n) :
    (1 * (n * (n + 2)) * (n + 1) ^ 2).primeFactors = (n * (n + 1) * (n + 2)).primeFactors := by
  have h0 : n ≠ 0 := by omega
  have h1 : n + 1 ≠ 0 := by omega
  have h2 : n + 2 ≠ 0 := by omega
  rw [one_mul, Nat.primeFactors_mul (mul_ne_zero h0 h2) (pow_ne_zero 2 h1),
    Nat.primeFactors_pow _ two_ne_zero, Nat.primeFactors_mul h0 h2,
    Nat.primeFactors_mul (mul_ne_zero h0 h1) h2, Nat.primeFactors_mul h0 h1,
    Finset.union_right_comm]

theorem main : H1 → H2 → OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1.H2 := by
  intro habc hB k hk
  obtain ⟨K, hK⟩ := habc (1 / 4) (by norm_num)
  refine ⟨⌈2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5⌉₊ + 1, fun n hn => ?_⟩
  by_contra hcon
  push Not at hcon
  have hn1 : 1 ≤ n := by omega
  have hcop : ({1, n * (n + 2), (n + 1) ^ 2} : Set ℕ).Pairwise Nat.Coprime := by
    have h := pairwise_of_sum 1 (n * (n + 2)) (Nat.coprime_one_left _)
    have e : 1 + n * (n + 2) = (n + 1) ^ 2 := by ring
    rwa [e] at h
  have habc' := hK 1 (n * (n + 2)) ((n + 1) ^ 2) one_pos (by positivity) (by positivity) hcop
    (by ring)
  rw [primeFactors_triple n hn1] at habc'
  set m := n * (n + 1) * (n + 2) with hm
  set R := ∏ p ∈ m.primeFactors, p with hR
  have hm0 : 0 < m := by positivity
  have hQR : Erdos367.B 2 m * R ^ 2 ≤ m ^ 2 := hB m hm0
  have hR0 : 0 < R := Finset.prod_pos (fun p hp => (Nat.prime_of_mem_primeFactors hp).pos)
  have h1 : n ^ 3 * R ^ 2 < k * m ^ 2 := by
    calc n ^ 3 * R ^ 2 < k * Erdos367.B 2 m * R ^ 2 :=
          Nat.mul_lt_mul_of_pos_right hcon (by positivity)
      _ = k * (Erdos367.B 2 m * R ^ 2) := by ring
      _ ≤ k * m ^ 2 := Nat.mul_le_mul_left k hQR
  have h2 : n ^ 15 * R ^ 10 < k ^ 5 * m ^ 10 := by
    have := Nat.pow_lt_pow_left h1 (by norm_num : (5 : ℕ) ≠ 0)
    calc n ^ 15 * R ^ 10 = (n ^ 3 * R ^ 2) ^ 5 := by ring
      _ < (k * m ^ 2) ^ 5 := this
      _ = k ^ 5 * m ^ 10 := by ring
  set r : ℝ := (R : ℝ) with hr
  have hr0 : 0 ≤ r := Nat.cast_nonneg _
  have hc0 : (0 : ℝ) < (((n + 1) ^ 2 : ℕ) : ℝ) := by positivity
  have e8 : (r ^ (1 + 1 / 4 : ℝ)) ^ 8 = r ^ 10 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hr0, ← Real.rpow_natCast]
    norm_num
  have h3 : (((n + 1) ^ 2 : ℕ) : ℝ) ^ 8 < K ^ 8 * r ^ 10 := by
    have := pow_lt_pow_left₀ habc' hc0.le (by norm_num : (8 : ℕ) ≠ 0)
    rwa [mul_pow, e8] at this
  have hK8 : 0 ≤ K ^ 8 := by positivity
  have h2r : (n : ℝ) ^ 15 * r ^ 10 < (k : ℝ) ^ 5 * (m : ℝ) ^ 10 := by
    rw [hr]
    exact_mod_cast h2
  have hmle : (m : ℝ) ≤ ((n : ℝ) + 1) ^ 3 := by
    have : m ≤ (n + 1) ^ 3 := by rw [hm]; nlinarith
    exact_mod_cast this
  have hnr : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hn15 : (0 : ℝ) < (n : ℝ) ^ 15 := pow_pos (by linarith) 15
  have hn14 : (0 : ℝ) < (n : ℝ) ^ 14 := pow_pos (by linarith) 14
  have hk5 : (0 : ℝ) ≤ (k : ℝ) ^ 5 := by positivity
  have key : (n : ℝ) ^ 15 * ((n : ℝ) + 1) ^ 16 < K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 30 := by
    have hc8 : (((n + 1) ^ 2 : ℕ) : ℝ) ^ 8 = ((n : ℝ) + 1) ^ 16 := by push_cast; ring
    calc (n : ℝ) ^ 15 * ((n : ℝ) + 1) ^ 16 = (n : ℝ) ^ 15 * (((n + 1) ^ 2 : ℕ) : ℝ) ^ 8 := by
          rw [hc8]
      _ < (n : ℝ) ^ 15 * (K ^ 8 * r ^ 10) := mul_lt_mul_of_pos_left h3 hn15
      _ = K ^ 8 * ((n : ℝ) ^ 15 * r ^ 10) := by ring
      _ ≤ K ^ 8 * ((k : ℝ) ^ 5 * (m : ℝ) ^ 10) := mul_le_mul_of_nonneg_left h2r.le hK8
      _ ≤ K ^ 8 * ((k : ℝ) ^ 5 * (((n : ℝ) + 1) ^ 3) ^ 10) := by gcongr
      _ = K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 30 := by ring
  have key2 : (n : ℝ) ^ 15 < K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 14 := by
    have hpos : (0 : ℝ) < ((n : ℝ) + 1) ^ 16 := by positivity
    have : (n : ℝ) ^ 15 * ((n : ℝ) + 1) ^ 16 <
        (K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 14) * ((n : ℝ) + 1) ^ 16 := by
      calc (n : ℝ) ^ 15 * ((n : ℝ) + 1) ^ 16 < K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 30 := key
        _ = (K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 14) * ((n : ℝ) + 1) ^ 16 := by ring
    exact lt_of_mul_lt_mul_right this hpos.le
  have hle2 : ((n : ℝ) + 1) ^ 14 ≤ 2 ^ 14 * (n : ℝ) ^ 14 := by
    calc ((n : ℝ) + 1) ^ 14 ≤ (2 * (n : ℝ)) ^ 14 :=
          pow_le_pow_left₀ (by positivity) (by linarith) 14
      _ = 2 ^ 14 * (n : ℝ) ^ 14 := by ring
  have key3 : (n : ℝ) < 2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5 := by
    have : (n : ℝ) * (n : ℝ) ^ 14 < (2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5) * (n : ℝ) ^ 14 := by
      calc (n : ℝ) * (n : ℝ) ^ 14 = (n : ℝ) ^ 15 := by ring
        _ < K ^ 8 * (k : ℝ) ^ 5 * ((n : ℝ) + 1) ^ 14 := key2
        _ ≤ K ^ 8 * (k : ℝ) ^ 5 * (2 ^ 14 * (n : ℝ) ^ 14) :=
            mul_le_mul_of_nonneg_left hle2 (mul_nonneg hK8 hk5)
        _ = (2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5) * (n : ℝ) ^ 14 := by ring
    exact lt_of_mul_lt_mul_right this hn14.le
  have hceil : 2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5 ≤ (⌈2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5⌉₊ : ℝ) :=
    Nat.le_ceil _
  have hn' : ((⌈2 ^ 14 * K ^ 8 * (k : ℝ) ^ 5⌉₊ : ℕ) : ℝ) + 1 ≤ n := by exact_mod_cast hn
  linarith

end OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1
end

-- Source: https://github.com/lefttosolve2/open-math-agents/blob/e123e2b36501ac044cc3c7a538c70b62c26bad82/proofs/Erdos935.erdos_935.parts.iii.R1.H2.R1.H2.R1.H2.lean
section
-- P. Erdős (1976), Problems and results on number theoretic properties of consecutive integers
-- and related questions, pp. 25–44. https://www.erdosproblems.com/935
-- Erdős 935(iii), reduction by tox5tox5. Mathlib's Nat factorization API
-- (Stuart Presnell and contributors) lets us compare the exponents prime by prime.
theorem OMA.proved_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1_H2 : OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1.H2 := by
  intro m hm
  unfold Erdos367.B
  conv_rhs => rw [Nat.prod_primeFactors_pow_factorization hm.ne']
  rw [Nat.support_factorization, Finset.prod_filter, ← Finset.prod_pow,
      ← Finset.prod_pow, ← Finset.prod_mul_distrib]
  refine Finset.prod_le_prod fun p hp => ?_
  have h := (Nat.prime_of_mem_primeFactors hp).pos
  have he : m.factorization p ≠ 0 := Finsupp.mem_support_iff.mp hp
  rw [← pow_mul]
  split_ifs
  · rw [← pow_add]
    exact Nat.pow_le_pow_right h (by omega)
  · rw [one_mul]
    exact Nat.pow_le_pow_right h (by omega)
end

namespace ABCConsequences

theorem weakHall (abcBound : ConstantABC) :
    (∀ ε : ℝ, ε > 0 → Hall.HallConjectureExp (2⁻¹ - ε)) :=
  OMA.R_Hall_weak_hall_conjecture_R2.main
    abcBound
    OMA.proved_Hall_weak_hall_conjecture_R2_H2

#print axioms weakHall

theorem powerPlusOne (abcBound : ConstantABC) :
    Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1) :=
  OMA.R_Erdos936_erdos_936_variants_two_pow_add_one_R3.main
    abcBound
    OMA.proved_Erdos936_erdos_936_variants_two_pow_add_one_R3_H2

#print axioms powerPlusOne

theorem factorialPlusOne (abcBound : ConstantABC) :
    Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1) :=
  OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1.main
    OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H1
    OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H2
    (OMA.R_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1.main
    abcBound
    OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1_H2
    OMA.proved_Erdos936_erdos_936_variants_factorial_add_one_R1_H3_R1_H3)

#print axioms factorialPlusOne

theorem factorialMinusOne (abcBound : ConstantABC) :
    Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1) :=
  OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1.main
    OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H1
    OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H2
    (OMA.R_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1.main
    abcBound
    OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1_H2
    OMA.proved_Erdos936_erdos_936_variants_factorial_sub_one_R1_H3_R1_H3)

#print axioms factorialMinusOne

theorem consecutivePowerfulPart (abcBound : ConstantABC) :
    (∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0)) :=
  OMA.R_Erdos935_erdos_935_parts_iii_R1.main
    OMA.proved_Erdos935_erdos_935_parts_iii_R1_H1
    (OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1.main
    OMA.proved_Erdos935_erdos_935_parts_iii_R1_H2_R1_H1
    (OMA.R_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1.main
    abcBound
    OMA.proved_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1_H2))

#print axioms consecutivePowerfulPart

end ABCConsequences
