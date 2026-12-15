import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.Factorial.BigOperators
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

open scoped BigOperators

namespace Erdos1052SharedSpacing

theorem even_multiple_of_odd_successor {m x : ℕ} (hm : Odd m)
    (hx : Odd x) (hdiv : m ∣ x + 1) : 2 * m ∣ x + 1 := by
  have htwo : 2 ∣ x + 1 := by
    obtain ⟨k, hk⟩ := hx
    use k + 1
    omega
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd hm.coprime_two_right.symm htwo hdiv

theorem shared_site_spacing {m x y : ℕ} (hm : Odd m) (hx : Odd x)
    (hy : Odd y) (hxdiv : m ∣ x + 1) (hydiv : m ∣ y + 1)
    (hxy : x < y) : 2 * m ≤ y - x := by
  have hxd := even_multiple_of_odd_successor hm hx hxdiv
  have hyd := even_multiple_of_odd_successor hm hy hydiv
  have hd : 2 * m ∣ y - x := by
    have h := Nat.dvd_sub hyd hxd
    simpa using h
  have hpos : 0 < y - x := Nat.sub_pos_of_lt hxy
  exact Nat.le_of_dvd hpos hd

theorem finite_shared_site_lower_bound (m : ℕ) (f : ℕ → ℕ) (hm : Odd m)
    (n : ℕ) :
    (∀ i, i < n → f i < f (i + 1)) →
    (∀ i, i ≤ n → Odd (f i)) →
    (∀ i, i ≤ n → m ∣ f i + 1) →
    2 * m * (n + 1) ≤ f n + 1 := by
  induction n with
  | zero =>
    intro _ hodd hdiv
    have hd := even_multiple_of_odd_successor hm (hodd 0 le_rfl) (hdiv 0 le_rfl)
    simpa using Nat.le_of_dvd (Nat.zero_lt_succ (f 0)) hd
  | succ n ih =>
    intro hinc hodd hdiv
    have hprevious := ih (fun i hi => hinc i (by omega))
      (fun i hi => hodd i (by omega)) (fun i hi => hdiv i (by omega))
    have hs := shared_site_spacing hm (hodd n (by omega)) (hodd (n + 1) (by omega))
      (hdiv n (by omega)) (hdiv (n + 1) (by omega)) (hinc n (by omega))
    have hgap := Nat.add_le_of_le_sub (Nat.le_of_lt (hinc n (by omega))) hs
    have hadd : f n + 1 + 2 * m ≤ f (n + 1) + 1 := by
      simpa [Nat.succ_eq_add_one, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc] using
        Nat.add_le_add_right hgap 1
    rw [show n.succ + 1 = (n + 1) + 1 by omega, Nat.mul_succ]
    exact (Nat.add_le_add_right hprevious (2 * m)).trans hadd

theorem finite_shared_site_product_lower_bound (m : ℕ) (f : ℕ → ℕ)
    (hm : Odd m) (n : ℕ)
    (hinc : ∀ i, i + 1 < n → f i < f (i + 1))
    (hodd : ∀ i, i < n → Odd (f i))
    (hdiv : ∀ i, i < n → m ∣ f i + 1) :
    (2 * m) ^ n * n.factorial ≤ ∏ i ∈ Finset.range n, (f i + 1) := by
  have hp : (∏ i ∈ Finset.range n, (2 * m) * (i + 1)) ≤
      ∏ i ∈ Finset.range n, (f i + 1) := by
    apply Finset.prod_le_prod'
    intro i hi
    have hi' : i < n := Finset.mem_range.mp hi
    exact finite_shared_site_lower_bound m f hm i
      (fun j hj => hinc j (by omega))
      (fun j hj => hodd j (by omega))
      (fun j hj => hdiv j (by omega))
  simpa [Finset.prod_mul_distrib, Finset.prod_range_add_one_eq_factorial] using hp

theorem finite_shared_site_reciprocal_bound (m : ℕ) (f : ℕ → ℕ)
    (hm : Odd m) (n : ℕ)
    (hinc : ∀ i, i + 1 < n → f i < f (i + 1))
    (hodd : ∀ i, i < n → Odd (f i))
    (hdiv : ∀ i, i < n → m ∣ f i + 1) :
    (∑ i ∈ Finset.range n, (1 : ℚ) / f i) ≤
      (1 / ((2 * m - 1 : ℕ) : ℚ)) *
        ∑ i ∈ Finset.range n, (1 : ℚ) / (i + 1) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have hi' : i < n := Finset.mem_range.mp hi
  have hsite := finite_shared_site_lower_bound m f hm i
    (fun j hj => hinc j (by omega))
    (fun j hj => hodd j (by omega))
    (fun j hj => hdiv j (by omega))
  have hmpos : 0 < m := hm.pos
  have hsub : 2 * m - 1 + 1 = 2 * m := by omega
  have hnat : (2 * m - 1) * (i + 1) ≤ f i := by nlinarith
  have hbase : 0 < 2 * m - 1 := by omega
  have hpos : 0 < (2 * m - 1) * (i + 1) := Nat.mul_pos hbase (by omega)
  have hrat : (1 : ℚ) / f i ≤ 1 / (((2 * m - 1) * (i + 1) : ℕ) : ℚ) :=
    one_div_le_one_div_of_le (by exact_mod_cast hpos) (by exact_mod_cast hnat)
  simpa [Nat.cast_mul, Nat.cast_add, Nat.cast_one, one_div, mul_inv_rev, mul_comm] using hrat

theorem finite_shared_site_log_abundance_bound (m : ℕ) (f : ℕ → ℕ)
    (hm : Odd m) (n : ℕ)
    (hinc : ∀ i, i + 1 < n → f i < f (i + 1))
    (hodd : ∀ i, i < n → Odd (f i))
    (hdiv : ∀ i, i < n → m ∣ f i + 1) :
    (∑ i ∈ Finset.range n, Real.log (1 + (1 : ℝ) / f i)) ≤
      (1 / ((2 * m - 1 : ℕ) : ℝ)) *
        ∑ i ∈ Finset.range n, (1 : ℝ) / (i + 1) := by
  have hsum : (∑ i ∈ Finset.range n, Real.log (1 + (1 : ℝ) / f i)) ≤
      ∑ i ∈ Finset.range n, (1 : ℝ) / f i := by
    apply Finset.sum_le_sum
    intro i _
    have hpos : (0 : ℝ) < 1 + (1 : ℝ) / f i := by positivity
    have hlog := Real.log_le_sub_one_of_pos hpos
    linarith
  have hrecip : (∑ i ∈ Finset.range n, (1 : ℝ) / f i) ≤
      (1 / ((2 * m - 1 : ℕ) : ℝ)) *
        ∑ i ∈ Finset.range n, (1 : ℝ) / (i + 1) := by
    have hq := finite_shared_site_reciprocal_bound m f hm n hinc hodd hdiv
    have hcast := (Rat.cast_le (K := ℝ)).mpr hq
    simpa [Rat.cast_sum, Rat.cast_mul, Rat.cast_div, Rat.cast_one, Rat.cast_natCast] using hcast
  exact hsum.trans hrecip

theorem finite_shared_site_log_product_bound (m : ℕ) (f : ℕ → ℕ)
    (hm : Odd m) (n : ℕ)
    (hinc : ∀ i, i + 1 < n → f i < f (i + 1))
    (hodd : ∀ i, i < n → Odd (f i))
    (hdiv : ∀ i, i < n → m ∣ f i + 1) :
    Real.log (∏ i ∈ Finset.range n, (1 + (1 : ℝ) / f i)) ≤
      (1 / ((2 * m - 1 : ℕ) : ℝ)) *
        ∑ i ∈ Finset.range n, (1 : ℝ) / (i + 1) := by
  rw [Real.log_prod (by intro i _; positivity)]
  exact finite_shared_site_log_abundance_bound m f hm n hinc hodd hdiv

theorem finite_harmonic_le_one_add_log (n : ℕ) :
    (∑ i ∈ Finset.range n, (1 : ℝ) / (i + 1)) ≤ 1 + Real.log n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    by_cases hn : n = 0
    · subst n
      simp
    · have hnpos : (0 : ℝ) < n := by exact_mod_cast Nat.pos_of_ne_zero hn
      have hratio : (0 : ℝ) < ((n : ℝ) + 1) / n := by positivity
      have hlog := Real.one_sub_inv_le_log_of_pos hratio
      rw [Real.log_div (by positivity) (ne_of_gt hnpos)] at hlog
      have hid : (1 : ℝ) - (((n : ℝ) + 1) / n)⁻¹ = 1 / ((n : ℝ) + 1) := by
        field_simp; ring
      rw [hid] at hlog
      push_cast
      linarith

theorem finite_shared_site_logarithmic_bound (m : ℕ) (f : ℕ → ℕ)
    (hm : Odd m) (n : ℕ)
    (hinc : ∀ i, i + 1 < n → f i < f (i + 1))
    (hodd : ∀ i, i < n → Odd (f i))
    (hdiv : ∀ i, i < n → m ∣ f i + 1) :
    Real.log (∏ i ∈ Finset.range n, (1 + (1 : ℝ) / f i)) ≤
      (1 / ((2 * m - 1 : ℕ) : ℝ)) * (1 + Real.log n) := by
  have hsites := finite_shared_site_log_product_bound m f hm n hinc hodd hdiv
  have hmult : (0 : ℝ) ≤ 1 / ((2 * m - 1 : ℕ) : ℝ) := by positivity
  exact hsites.trans (mul_le_mul_of_nonneg_left (finite_harmonic_le_one_add_log n) hmult)

end Erdos1052SharedSpacing
