import Mathlib.Algebra.Polynomial.Roots
import Consequences
/-! Evaluating a polynomial certificate for a consecutive interval. -/
open Polynomial Filter Finset

namespace E935

private theorem partial_bound (P : ℤ[X]) (d n : ℕ) (hn : 1 ≤ n) :
    |∑ i ∈ range (d+1), P.coeff i * (n : ℤ)^i| ≤
      (∑ i ∈ range (d+1), |P.coeff i|) * (n : ℤ)^d := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [sum_mul]
  refine sum_le_sum fun i hi => ?_
  rw [abs_mul, abs_pow, abs_of_nonneg (Int.natCast_nonneg n)]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ (by exact_mod_cast hn)
    (Nat.le_of_lt_succ (mem_range.mp hi))) (abs_nonneg _)

private theorem lower_bound (P : ℤ[X]) (hp : 0 < P.leadingCoeff)
    (hd : 0 < P.natDegree) (k : ℤ) :
    ∀ᶠ n : ℕ in atTop, (k.natAbs : ℤ) < P.eval (n : ℤ) ∧
      (n : ℝ)^P.natDegree ≤ 2 * ((P.eval (n : ℤ) : ℤ) : ℝ) := by
  let d := P.natDegree - 1
  have he : P.natDegree = d + 1 := by omega
  let S := ∑ i ∈ range (d+1), |P.coeff i|
  filter_upwards [eventually_ge_atTop 1,
    (tendsto_natCast_atTop_atTop (R := ℤ)).eventually (eventually_ge_atTop (2*S)),
    eventually_gt_atTop (2*k.natAbs)] with n hn hS hk
  have h1 : (1 : ℤ) ≤ n := by exact_mod_cast hn
  have lead : 1 ≤ P.coeff (d+1) := by
    rw [← he]; exact hp
  have hle : (n : ℤ)^P.natDegree ≤ 2 * P.eval (n : ℤ) := by
    rw [eval_eq_sum_range, he, sum_range_succ]
    have h := (abs_le.mp (partial_bound P d n hn)).1
    change -(S * (n : ℤ)^d) ≤ _ at h
    have hu := mul_le_mul_of_nonneg_right hS (show 0 ≤ (n : ℤ)^d by positivity)
    have hv := mul_le_mul_of_nonneg_right lead (show 0 ≤ (n : ℤ)^(d+1) by positivity)
    rw [pow_succ] at hv ⊢
    linarith
  constructor
  · have hh := pow_le_pow_right₀ h1 hd
    rw [pow_one] at hh
    omega
  · exact_mod_cast hle

private theorem upper_bound (T : ℤ[X]) (ht : T ≠ 0) :
    ∃ B : ℝ, 0 < B ∧ ∀ᶠ n : ℕ in atTop,
      T.eval (n : ℤ) ≠ 0 ∧ ((T.eval (n : ℤ)).natAbs : ℝ) ≤ B * (n : ℝ)^T.natDegree := by
  let S := ∑ i ∈ range (T.natDegree+1), |T.coeff i|
  have hs : 0 ≤ S := sum_nonneg fun i _ => abs_nonneg _
  refine ⟨((S+1 : ℤ) : ℝ), by exact_mod_cast (show 0 < S+1 by omega), ?_⟩
  have hf := (finite_setOfPred_isRoot ht).eventually_cofinite_notMem
  have hh : ∀ᶠ z : ℤ in atTop, T.eval z ≠ 0 := hf.filter_mono atTop_le_cofinite
  filter_upwards [eventually_ge_atTop 1, tendsto_natCast_atTop_atTop.eventually hh] with n hn h
  refine ⟨h, ?_⟩
  have hv : ((T.eval (n : ℤ)).natAbs : ℤ) ≤ (S+1) * (n : ℤ)^T.natDegree := by
    rw [Int.natCast_natAbs, eval_eq_sum_range]
    exact (partial_bound _ _ _ hn).trans
      (mul_le_mul_of_nonneg_right (show S ≤ S + 1 by omega) (by positivity))
  have hv' := (Int.cast_le (R := ℝ)).mpr hv
  simp only [Int.cast_natCast, Int.cast_mul, Int.cast_pow] at hv'
  exact hv'

private theorem rad_transfer {x a b m : ℕ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hd : x ∣ (a*b)^m) :
    (∏ p ∈ x.primeFactors, p) ≤ (∏ p ∈ a.primeFactors, p) * b := by
  have hab := mul_ne_zero ha hb
  have hsub : x.primeFactors ⊆ a.primeFactors ∪ b.primeFactors := by
    have hm := Nat.primeFactors_mono hd (pow_ne_zero m hab)
    by_cases h : m = 0
    · simp [h] at hm
      rcases hm with rfl | rfl <;> simp
    rw [Nat.primeFactors_pow _ h, Nat.primeFactors_mul ha hb] at hm
    exact hm
  have hpos : 0 < (∏ p ∈ a.primeFactors, p) * b :=
    mul_pos (prod_pos fun _ h => Nat.pos_of_mem_primeFactors h) (Nat.pos_of_ne_zero hb)
  refine Nat.le_of_dvd hpos ((prod_dvd_prod_of_subset _ _ id hsub).trans ?_)
  refine dvd_trans ?_ (mul_dvd_mul_left _ (Nat.prod_primeFactors_dvd b))
  rw [← prod_union_inter]
  exact dvd_mul_right _ _

private theorem eval_interval (n l : ℕ) :
    eval (n : ℤ) (∏ i ∈ range (l+1), (X + C (i : ℤ))) =
      ((∏ m ∈ Icc n (n+l), m : ℕ) : ℤ) := by
  rw [eval_prod, Nat.cast_prod]
  refine prod_bij (fun i _ => n+i) ?_ ?_ ?_ ?_
  · intro i hi; simp only [mem_range] at hi; rw [mem_Icc]; omega
  · intros; omega
  · intro b hb; rw [mem_Icc] at hb; exact ⟨b-n, mem_range.mpr (by omega), by omega⟩
  · intros; simp

end E935

namespace E935

theorem transfer (l : ℕ) (P T : ℤ[X]) (k : ℤ) (m : ℕ) (ht : T ≠ 0)
    (hp : P.leadingCoeff > 0) (hd : 0 < P.natDegree)
    (hdiv : P * (P - C k) ∣ ((∏ i ∈ range (l+1), (X + C (i : ℤ))) * T)^m)
    (δ : ℝ) (hdlt : 0 < δ)
    (hshift : ∃ K : ℝ, 0 < K ∧ ∀ z : ℤ, k.natAbs < z → (z : ℝ) ≤
      K * ((∏ p ∈ (z * (z-k)).natAbs.primeFactors, p : ℕ) : ℝ) ^ (1+δ)) :
    ∃ K : ℝ, 0 < K ∧ ∀ᶠ n : ℕ in atTop, (n : ℝ)^P.natDegree ≤ K *
      (((∏ p ∈ (∏ j ∈ Icc n (n+l), j).primeFactors, p : ℕ) : ℝ) *
      (n : ℝ)^T.natDegree) ^ (1+δ) := by
  obtain ⟨B,hB,hT⟩ := upper_bound T ht
  obtain ⟨K,hK,hs⟩ := hshift
  refine ⟨2 * K * B^(1+δ), by positivity, ?_⟩
  filter_upwards [lower_bound P hp hd k, hT, eventually_gt_atTop 0] with n hn htn hn0
  let z := P.eval (n : ℤ)
  let a := ∏ j ∈ Icc n (n+l), j
  let b := (T.eval (n : ℤ)).natAbs
  have ha : 0 < a := prod_pos fun j hj => hn0.trans_le (mem_Icc.mp hj).1
  have hb : b ≠ 0 := Int.natAbs_ne_zero.mpr htn.1
  have hdv : (z * (z-k)).natAbs ∣ (a*b)^m := by
    obtain ⟨q,hq⟩ := hdiv
    have hh := congrArg (eval (n : ℤ)) hq
    rw [eval_pow, eval_mul, eval_interval, eval_mul, eval_mul, eval_sub, eval_C] at hh
    have hi := congrArg Int.natAbs hh
    rw [Int.natAbs_pow, Int.natAbs_mul, Int.natAbs_natCast, Int.natAbs_mul] at hi
    exact ⟨_, hi⟩
  let r := (∏ p ∈ a.primeFactors, p : ℕ)
  let s := (∏ p ∈ (z * (z-k)).natAbs.primeFactors, p : ℕ)
  have he : (s : ℝ) ≤ (r : ℝ) * (b : ℝ) := by
    exact_mod_cast (rad_transfer ha.ne' hb hdv)
  have hr : (s : ℝ) ≤ B * (r * (n : ℝ)^T.natDegree) := by
    refine (he.trans (mul_le_mul_of_nonneg_left htn.2 (by positivity))).trans_eq ?_
    ring
  calc
    _ ≤ 2 * (z : ℝ) := hn.2
    _ ≤ 2 * (K * (s : ℝ)^(1+δ)) := by gcongr; exact hs z hn.1
    _ ≤ 2 * (K * (B * (r * (n : ℝ)^T.natDegree))^(1+δ)) := by
      gcongr
    _ = 2 * K * B^(1+δ) * (r * (n : ℝ)^T.natDegree)^(1+δ) := by
      rw [Real.mul_rpow hB.le (by positivity)]
      ring
end E935
