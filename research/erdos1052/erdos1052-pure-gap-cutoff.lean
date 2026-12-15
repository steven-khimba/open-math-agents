import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

namespace Erdos1052PureGapCutoff

/-- The numerical cutoff step for a positive low/high product split.

The positivity of `ell` and `Alo` is essential: `Real.log` is defined using
absolute value away from zero, so a logarithmic comparison alone does not
imply a positive lower product bound. -/
theorem low_factor_between {C T ell u h v Alo Ahi : ℝ}
    (hAlo : 0 < Alo) (hell : 0 < ell) (hu : 0 < u)
    (hhi_one : 1 ≤ Ahi) (hhi_exp : Ahi ≤ Real.exp (C / T))
    (hratio : C / T < Real.log (ell / u))
    (hprod_lo : ell ≤ Alo * Ahi) (hprod_hi : Alo * Ahi ≤ h)
    (hhv : h < v) :
    u < Alo ∧ Alo < v := by
  have hratio_pos : 0 < ell / u := div_pos hell hu
  have hexp_lt : Real.exp (C / T) < ell / u := by
    rw [← Real.exp_log hratio_pos]
    exact (Real.exp_lt_exp).mpr hratio
  have hhi_lt : Ahi < ell / u := lt_of_le_of_lt hhi_exp hexp_lt
  have hmul : Ahi * u < ell := (lt_div_iff₀ hu).mp hhi_lt
  have hhi_pos : 0 < Ahi := lt_of_lt_of_le zero_lt_one hhi_one
  have hlow : u < Alo := by
    apply lt_of_mul_lt_mul_right (a := Ahi) _ hhi_pos.le
    calc
      u * Ahi = Ahi * u := by ring
      _ < ell := hmul
      _ ≤ Alo * Ahi := hprod_lo
  have hupprod : Alo ≤ Alo * Ahi := le_mul_of_one_le_right hAlo.le hhi_one
  have hupp : Alo < v := hupprod.trans_lt (hprod_hi.trans_lt hhv)
  exact ⟨hlow, hupp⟩

end Erdos1052PureGapCutoff
