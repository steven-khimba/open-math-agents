import Mathlib
/-! Comparison and uniqueness for finite successor systems in logarithmic coordinates. -/
namespace Uniform1052
open Real Finset

noncomputable def rise (x : ℝ) : ℝ := log ((exp x + 1)/2)

theorem strict_scale {x c : ℝ} (hx : 0 < x) (hc : 1 < c) :
    c * rise x < rise (c*x) := by
  have hh := (strictConvexOn_rpow hc).2
    (show exp x ∈ Set.Ici (0:ℝ) from (exp_pos x).le)
    (show (1:ℝ) ∈ Set.Ici (0:ℝ) from (show (0:ℝ) ≤ 1 by norm_num))
    (ne_of_gt (one_lt_exp_iff.mpr hx))
    (by norm_num : (0:ℝ) < 1/2) (by norm_num : (0:ℝ) < 1/2) (by norm_num)
  simp only [smul_eq_mul,one_rpow] at hh
  unfold rise
  apply Real.exp_lt_exp.mp
  rw [exp_log (show 0 < (exp (c*x)+1)/2 by positivity)]
  rw [mul_comm c, Real.exp_mul, Real.exp_log (by positivity)]
  rw [mul_comm c x, Real.exp_mul]
  rw [show (exp x + 1)/2 = (1/2:ℝ)*exp x + (1/2:ℝ)*1 by ring,
      show ((exp x)^c + 1)/2 = (1/2:ℝ)*(exp x)^c + (1/2:ℝ)*1 by ring]
  exact hh

variable {ι : Type*} [Fintype ι]

theorem compare_rows {x y b d : ι → ℝ} {M N : ι → ι → ℝ}
    (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (hb : ∀ i, b i ≤ d i) (hd : ∀ i, 0 ≤ d i)
    (hm : ∀ i j, 0 ≤ M i j) (hmn : ∀ i j, M i j ≤ N i j)
    (ex : ∀ i, rise (x i) = b i + ∑ j, M i j * x j)
    (ey : ∀ i, rise (y i) = d i + ∑ j, N i j * y j) :
    ∀ i, x i ≤ y i := by
  intro i
  by_contra! hi
  obtain ⟨r,_,hr⟩ := exists_max_image univ (fun j => x j / y j) ⟨i,mem_univ i⟩
  let c := x r / y r
  have hc : 1 < c := (one_lt_div (hy i)).mpr hi |>.trans_le (hr i (mem_univ i))
  have he : c * y r = x r := div_mul_cancel₀ _ (hy r).ne'
  have ht := strict_scale (hy r) hc
  rw [he,ex,ey,mul_add,mul_sum] at ht
  apply (not_lt_of_ge (add_le_add ((hb r).trans (le_mul_of_one_le_left (hd r) hc.le))
    (sum_le_sum (s := univ) (fun j _ => ?_)))) ht
  have hl : x j ≤ c*y j := (div_le_iff₀ (hy j)).mp (hr j (mem_univ j))
  calc
    _ ≤ N r j * (c*y j) := mul_le_mul (hmn r j) hl (hx j).le ((hm r j).trans (hmn r j))
    _ = _ := by ring

theorem unique_rows {x y b : ι → ℝ} {M : ι → ι → ℝ}
    (hx : ∀ i, 0 < x i) (hy : ∀ i, 0 < y i)
    (hb : ∀ i, 0 ≤ b i) (hm : ∀ i j, 0 ≤ M i j)
    (ex : ∀ i, rise (x i) = b i + ∑ j, M i j * x j)
    (ey : ∀ i, rise (y i) = b i + ∑ j, M i j * y j) : x = y := by
  have h := fun i => (le_refl (b i))
  have m := fun i j => (le_refl (M i j))
  exact funext fun i => le_antisymm (compare_rows hx hy h hb hm m ex ey i)
    (compare_rows hy hx h hb hm m ey ex i)

theorem row_format {X f t C : ι → ℕ} {a : ι → ι → ℕ}
    (hp : ∀ i, 1 < X i) (hf : ∀ i, 0 < f i) (ht : ∀ i, 0 < t i)
    (hc : ∀ i, 0 < C i)
    (eq : ∀ i, X i ^ f i + 1 = 2 ^ t i * C i * ∏ j, X j ^ a i j) (i : ι) :
    rise (log ((X i:ℝ)^f i)) =
      log ((2:ℝ)^(t i - 1)*C i) + ∑ j, ((a i j:ℝ) / f j) * log ((X j:ℝ)^f j) := by
  have hpos (j) : (0:ℝ) < X j := by exact_mod_cast (show 0 < X j by have := hp j; omega)
  have he : (X i:ℝ)^f i + 1 = (2:ℝ)^t i * C i * ∏ j, (X j:ℝ)^a i j := by
    exact_mod_cast eq i
  have hcc : (0:ℝ) < C i := by exact_mod_cast hc i
  have hxx : 0 < (X i:ℝ)^f i := pow_pos (hpos i) _
  have hpp : 0 < ∏ j, (X j:ℝ)^a i j := prod_pos fun j _ => pow_pos (hpos j) _
  unfold rise
  rw [exp_log hxx, he, show (2:ℝ)^t i = 2^(t i-1) * 2 by
    rw [← pow_succ, Nat.sub_add_cancel (ht i)]]
  rw [show (2:ℝ)^(t i-1)*2*C i*(∏ j, (X j:ℝ)^a i j)/2 =
     2^(t i-1)*C i*(∏ j, (X j:ℝ)^a i j) by ring]
  rw [Real.log_mul (by positivity) hpp.ne',
    Real.log_prod (fun j _ => (pow_pos (hpos j) _).ne')]
  congr 1
  refine sum_congr rfl fun j _ => ?_
  have hfj : (0:ℝ) < f j := by exact_mod_cast hf j
  rw [Real.log_pow,Real.log_pow]
  field_simp

#print axioms row_format
#print axioms strict_scale
#print axioms compare_rows
#print axioms unique_rows
end Uniform1052
