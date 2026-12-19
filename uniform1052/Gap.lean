import Mathlib
/-! An effective obstruction to a small boundary radical after exact elimination.
All logarithms are natural. The radical input is an explicit hypothesis. -/
namespace Uniform1052
open Real

theorem obstruction {A B g R Z W H η L : ℝ}
    (hA : 0 < A) (hab : A < B) (hg : 1 ≤ g) (hdiv : g ≤ B-A)
    (hw : 0 < W) (hz : Z ≤ 3*W) (heta : 0 < η)
    (hr : log R ≤ W)
    (hgap : (B-A)/B ≤ exp (-3*W))
    (hB : log B ≤ L*H+1) (hsize : η*(L*H+1) ≤ W)
    (abc : Z ≤ log (B/g) →
      (1-η)*log (B/g) < log R + log ((B-A)/g)) : False := by
  have hb : 0 < B := hA.trans hab
  have hd : 0 < B-A := sub_pos.mpr hab
  have hg0 : 0 < g := by linarith
  have h := Real.log_le_log (div_pos hd hb) hgap
  rw [Real.log_exp, Real.log_div hd.ne' hb.ne'] at h
  have hdg := Real.log_le_log hg0 hdiv
  have hgl := Real.log_nonneg hg
  have hcut : Z ≤ log (B/g) := by
    rw [Real.log_div hb.ne' hg0.ne']
    linarith
  have hh := abc hcut
  rw [Real.log_div hb.ne' hg0.ne',Real.log_div hd.ne' hg0.ne'] at hh
  have hu := mul_le_mul_of_nonneg_left hB heta.le
  have hl := mul_nonneg heta.le hgl
  linarith

theorem growth_step {w v f : ℝ} (hf : 0 < f) (h : f*v ≤ 4*w) :
    w+v ≤ w*(1+4/f) := by
  rw [mul_add,mul_one,← mul_div_assoc]
  exact add_le_add_right ((le_div_iff₀ hf).mpr (by linarith)) _

theorem clearance {k D E H W : ℝ} (hd : 1 ≤ D) (he : 1 ≤ E) (hh : 1 ≤ H)
    (hk : 0 ≤ k) (hw : (k+2)*H/E ≤ W) :
    1/(4*D*E)*(D*H+1) ≤ W := by
  refine le_trans ?_ hw
  have hd' : 0 < D := by linarith
  have he' : 0 < E := by linarith
  field_simp
  nlinarith [mul_nonneg hk (show 0 ≤ D*H by positivity),one_le_mul_of_one_le_of_one_le hd hh]

#print axioms obstruction
#print axioms growth_step
#print axioms clearance
end Uniform1052
