import OAI.NumberTheory.ABC.Main
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.NumberTheory.Primorial
import Mathlib.Analysis.SpecificLimits.Basic

/-!
Erdős 393. Steven Kearney with OpenAI Codex.
Definition of f and target types from Formal Conjectures (Apache 2.0),
copyright 2026 The Formal Conjectures Authors.
-/
open Filter
open scoped Nat
namespace Erdos393
noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | 1 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}

open OAI.NumberTheory.ABC

/-- Only the exponent two in abc is needed. -/
lemma smooth_sum : ∃ C : ℕ, ∀ n x y : ℕ, 0 < x → 0 < y → x.Coprime y →
    x ∣ n ! → y ≤ n → x + y ∣ n ! → x + y ≤ C * 16 ^ n := by
  obtain ⟨K,hK⟩ := abc.variants.lt_constant_mul 1 one_pos
  obtain ⟨C,hC⟩ := exists_nat_gt K
  refine ⟨C, ?_⟩
  intro n x y hx hy hcop hxd hyn hzd
  have hp : ({x,y,x+y} : Set ℕ).Pairwise Nat.Coprime := by
    have h₁ : x.Coprime (x+y) := Nat.coprime_self_add_right.mpr hcop
    have h₂ : y.Coprime (x+y) := Nat.coprime_add_self_right.mpr hcop.symm
    intro u hu v hv hne
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hu hv
    rcases hu with rfl | rfl | rfl <;> rcases hv with rfl | rfl | rfl <;>
      first | exact absurd rfl hne | assumption | exact Nat.Coprime.symm (by assumption)
  have hr : radical (x*y*(x+y)) ≤ primorial n := by
    unfold radical primorial
    apply Finset.prod_le_prod_of_subset_of_one_le
    · intro p h
      have pp := Nat.prime_of_mem_primeFactors h
      have hd := Nat.dvd_of_mem_primeFactors h
      have hpn : p ≤ n := by
        rcases pp.dvd_mul.mp hd with hxy | hz
        · rcases pp.dvd_mul.mp hxy with hpx | hpy
          · exact pp.dvd_factorial.mp (dvd_trans hpx hxd)
          · exact (Nat.le_of_dvd hy hpy).trans hyn
        · exact pp.dvd_factorial.mp (dvd_trans hz hzd)
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega),pp⟩
    · intro p h _
      exact (Finset.mem_filter.mp h).2.one_le
  have h := hK x y (x+y) hx hy (by omega) hp rfl
  rw [show (1:ℝ) + 1 = ((2:ℕ):ℝ) by norm_num, Real.rpow_natCast] at h
  have hb : x+y ≤ C * radical (x*y*(x+y)) ^ 2 := by
    have ht := h.le.trans (mul_le_mul_of_nonneg_right hC.le (sq_nonneg _))
    exact_mod_cast ht
  apply hb.trans
  rw [show (16:ℕ)^n = (4^n)^2 by rw [← pow_mul, mul_comm n, pow_mul]; norm_num]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (hr.trans (primorial_le_four_pow n)) _)

/-- Two divisors of n! with a small positive difference have bounded height. -/
theorem endpoints : ∃ C : ℕ, ∀ n a m : ℕ, 0 < a → 0 < m → m ≤ n →
    a ∣ n ! → a+m ∣ n ! → a+m ≤ m * (C * 16^n) := by
  obtain ⟨C,hC⟩ := smooth_sum
  refine ⟨C, ?_⟩
  intro n a m ha hm hmn had hbd
  let g := a.gcd m
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ ha
  have hga : g ∣ a := Nat.gcd_dvd_left _ _
  have hgm : g ∣ m := Nat.gcd_dvd_right _ _
  let x := a / g
  let y := m / g
  have hax : g*x = a := Nat.mul_div_cancel' hga
  have hmy : g*y = m := Nat.mul_div_cancel' hgm
  have hb : g*(x+y) = a+m := by rw [mul_add,hax,hmy]
  have hx : 0 < x := Nat.div_pos (Nat.le_of_dvd ha hga) hg
  have hy : 0 < y := Nat.div_pos (Nat.le_of_dvd hm hgm) hg
  have hc : x.Coprime y := Nat.coprime_div_gcd_div_gcd hg
  have hxd : x ∣ a := ⟨g,by rw [mul_comm,hax]⟩
  have hzd : x+y ∣ a+m := ⟨g,by rw [mul_comm,hb]⟩
  have hu := hC n x y hx hy hc (hxd.trans had) ((Nat.div_le_self m g).trans hmn)
    (hzd.trans hbd)
  exact hb.symm.le.trans (Nat.mul_le_mul (Nat.le_of_dvd hm hgm) hu)

lemma witness (n : ℕ) (hn : 2 ≤ n) :
    1 ≤ f n ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + f n), a ∈ s ∧ a + f n ∈ s ∧
      ∏ i ∈ s, i = n ! := by
  refine Nat.sInf_mem (s := {m : ℕ | 1 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}) ?_
  refine ⟨n-1, by omega, 1, Finset.Ico 1 (n+1), ?_, ?_, ?_, Finset.prod_Ico_id_eq_factorial n⟩
  · intro i hi
    simp only [Finset.mem_Ico] at hi
    exact Finset.mem_Icc.mpr (by omega)
  · exact Finset.mem_Ico.mpr (by omega)
  · exact Finset.mem_Ico.mpr (by omega)

/-- The formal target of Erdős problem 393. -/
theorem erdos_393 : Tendsto f atTop atTop := by
  obtain ⟨C,hC⟩ := endpoints
  rw [tendsto_atTop]
  intro B
  filter_upwards [eventually_ge_atTop 2, eventually_ge_atTop B,
    Nat.eventually_mul_pow_lt_factorial_sub ((B*C)^(B+1)) (16^(B+1)) 0] with n hn hBn hbig
  by_contra! hsmall
  obtain ⟨hm,a,s,hs,ha,hb,hprod⟩ := witness n hn
  have hd : ∀ i ∈ s, i ∣ n ! := by
    intro i hi
    rw [← hprod]
    exact Finset.dvd_prod_of_mem (fun j => j) hi
  have ha0 : 0 < a := Nat.pos_of_dvd_of_pos (hd a ha) (Nat.factorial_pos n)
  have he := hC n a (f n) ha0 hm (by omega) (hd _ ha) (hd _ hb)
  have hcard := Finset.card_le_card hs
  rw [Nat.card_Icc] at hcard
  have hle : n ! ≤ ((B*C)*16^n)^(B+1) := by
    calc
      n ! = ∏ i ∈ s, i := hprod.symm
      _ ≤ (a+f n)^s.card := Finset.prod_le_pow_card s (fun i => i) _
            (fun i hi => (Finset.mem_Icc.mp (hs hi)).2)
      _ ≤ (a+f n)^(B+1) := Nat.pow_le_pow_right (by omega) (by omega)
      _ ≤ ((B*C)*16^n)^(B+1) := by
        apply Nat.pow_le_pow_left
        rw [mul_assoc]
        exact he.trans (Nat.mul_le_mul_right _ hsmall.le)
  rw [mul_pow, ← pow_mul, mul_comm n (B+1), pow_mul] at hle
  exact (not_lt_of_ge hle) (by simpa using hbig)

theorem finite_width_one : {n : ℕ | f n = 1}.Finite := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (erdos_393.eventually (eventually_ge_atTop 2))
  refine (Set.finite_Iio N).subset ?_
  intro n hn
  change f n = 1 at hn
  exact lt_of_not_ge fun h => by have := hN n h; omega

end Erdos393

#print axioms OAI.NumberTheory.ABC.abc.variants.lt_constant_mul
#print axioms Erdos393.smooth_sum
#print axioms Erdos393.endpoints
#print axioms Erdos393.erdos_393
#print axioms Erdos393.finite_width_one
