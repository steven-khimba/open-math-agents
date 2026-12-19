import Mathlib
/-! Width of an interval of possible repeated bases at fixed net exponent,
dyadic cost and external output. -/
namespace Uniform1052
open Real

theorem width {q r Q d z ε : ℝ} (hq : 0 < q) (hqr : q ≤ r) (hr : r ≤ 2*Q)
    (hd : 0 < d) (lo : d * log r ≤ z) (hi : z ≤ d * log q + ε) :
    d * (r-q) ≤ 2*Q*ε := by
  have hp := hq.trans_le hqr
  have he : 0 ≤ ε := by
    have := mul_le_mul_of_nonneg_left (log_le_log hq hqr) hd.le
    linarith
  have h := Real.log_le_sub_one_of_pos (div_pos hq hp)
  rw [Real.log_div hq.ne' hp.ne'] at h
  have h' : (r-q)/r ≤ log r - log q := by
    rw [sub_div, div_self hp.ne']
    linarith
  have hw : d*((r-q)/r) ≤ ε := by
    apply (mul_le_mul_of_nonneg_left h' hd.le).trans
    linarith
  rw [← mul_div_assoc] at hw
  exact ((div_le_iff₀ hp).mp hw).trans (by rw [mul_comm ε]; exact mul_le_mul_of_nonneg_right hr he)

theorem positive_deficit {q t j c V : ℕ} (hq : 1 ≤ q) (hc : 1 ≤ c) (hv : 1 ≤ V)
    (h : 2^c * V * q^j < 2 * q^t) : j < t := by
  by_contra! hle
  have ha : 2 ≤ 2^c := by
    simpa using Nat.pow_le_pow_right (by decide : 0 < 2) hc
  have hb : 2 ≤ 2^c * V := ha.trans (Nat.le_mul_of_pos_right _ hv)
  exact (not_lt_of_ge (Nat.mul_le_mul hb (Nat.pow_le_pow_right hq hle))) h
#print axioms width
#print axioms positive_deficit
end Uniform1052
