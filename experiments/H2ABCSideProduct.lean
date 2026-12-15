import OAI.NumberTheory.ABC.Basic
import Mathlib.Data.Nat.Squarefree
import Mathlib.NumberTheory.Divisors
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

/-!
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
