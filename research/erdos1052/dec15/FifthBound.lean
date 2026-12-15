import OAI.NumberTheory.Beal.Cyclic.RationalBounds
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Tactic

/-!
An explicit consequence of the `c6` rational bound.  If `p^5 + 1` is
3-full, the prime base is smaller than `2^27`.
-/
namespace Erdos939

open OAI.NumberTheory.Beal OAI.NumberTheory.Beal.Cyclic

theorem fifthBound (rb : RationalBounds) {p : ℕ} (hp : p.Prime)
    (hf : Full 3 (p ^ 5 + 1)) : p < 2 ^ 27 := by
  by_contra hsmall
  push Not at hsmall
  let x : ℝ := p
  have hx : 0 < x := by
    dsimp [x]
    exact_mod_cast hp.pos
  have hx1 : 1 ≤ x := by
    dsimp [x]
    exact_mod_cast hp.one_le
  have hxlarge : (2 : ℝ) ^ 27 ≤ x := by
    dsimp [x]
    exact_mod_cast hsmall
  have hlogx : 27 * (69 / 100 : ℝ) < Real.log x := by
    have hmono := Real.log_le_log (by positivity : 0 < (2 : ℝ) ^ 27) hxlarge
    rw [Real.log_pow] at hmono
    have hlogtwo : (69 / 100 : ℝ) < Real.log 2 :=
      (by norm_num : (69 / 100 : ℝ) < 0.6931471803).trans Real.log_two_gt_d9
    calc
      27 * (69 / 100 : ℝ) < 27 * Real.log 2 :=
        mul_lt_mul_of_pos_left hlogtwo (by norm_num)
      _ ≤ Real.log x := by norm_num at hmono ⊢; exact hmono
  have hprim : PrimitiveSum (p ^ 5 + 1) (p ^ 5) 1 := by
    refine ⟨by positivity, by positivity, by norm_num,
      by simpa [Nat.coprime_comm] using Nat.coprime_add_self_right (p ^ 5) 1,
      by simp, by simp, Or.inl ?_⟩
    omega
  have hone : Full 6 1 := by
    intro q hq hd
    exact (hq.not_dvd_one hd).elim
  have hmain := rb.c6 hprim hf (Full.pow hp.pos 5) hone
  have hlogT : 5 * Real.log x ≤ Real.log (p ^ 5 + 1 : ℕ) := by
    calc
      5 * Real.log x = Real.log (x ^ 5) := (Real.log_pow x 5).symm
      _ ≤ Real.log (p ^ 5 + 1 : ℕ) := by
        apply Real.log_le_log (pow_pos hx 5)
        norm_num [x]
  have hlogU : Real.log (p ^ 5 : ℕ) = 5 * Real.log x := by
    norm_num [x, Real.log_pow]
  have hrpow : ((p ^ 5 : ℕ) : ℝ) ^ ((1 : ℝ) / 3) = x ^ ((5 : ℝ) / 3) := by
    rw [Nat.cast_pow, ← Real.rpow_natCast]
    rw [← Real.rpow_mul hx.le]
    norm_num
  let A : ℝ := x ^ ((5 : ℝ) / 3)
  have hAx : x ≤ A := by
    dsimp [A]
    conv_lhs => rw [← Real.rpow_one x]
    exact Real.rpow_le_rpow_of_exponent_le (x := x) (y := 1) (z := 5 / 3)
      hx1 (by norm_num)
  have hA100 : 100 ≤ A := by
    have : (100 : ℝ) ≤ (2 : ℝ) ^ 27 := by norm_num
    exact this.trans (hxlarge.trans hAx)
  have hApos : 0 < A := lt_of_lt_of_le hx hAx
  have hscale : A + 1 ≤ (101 / 100 : ℝ) * A := by
    nlinarith
  have hlogA : Real.log (A + 1) ≤ 1 / 100 + (5 / 3 : ℝ) * Real.log x := by
    have hmono := Real.log_le_log (by positivity : 0 < A + 1) hscale
    have hfactor : (101 / 100 : ℝ) ≠ 0 := by norm_num
    rw [Real.log_mul hfactor hApos.ne', Real.log_rpow hx] at hmono
    have hc := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 101 / 100)
    norm_num at hc
    linarith
  rw [hrpow] at hmain
  simp only [Nat.cast_one, Real.one_rpow] at hmain
  change (0.40026 : ℝ) * Real.log (p ^ 5 + 1 : ℕ) ≤
    Real.log (A + 1) + 3.002 + Real.log (p ^ 5 : ℕ) / 30 at hmain
  rw [hlogU] at hmain
  have hleft : (0.40026 : ℝ) * (5 * Real.log x) ≤
      (0.40026 : ℝ) * Real.log (p ^ 5 + 1 : ℕ) := by
    exact mul_le_mul_of_nonneg_left hlogT (by norm_num)
  have hcombined : (0.40026 : ℝ) * (5 * Real.log x) ≤
      1 / 100 + (5 / 3 : ℝ) * Real.log x + 3.002 +
        (5 * Real.log x) / 30 := hleft.trans (hmain.trans (by linarith))
  nlinarith

#print axioms fifthBound

end Erdos939
