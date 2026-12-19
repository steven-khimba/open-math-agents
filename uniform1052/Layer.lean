import Spacing
/-! Two-sided errors in the output of a cyclotomic factor. -/
namespace Uniform1052
open Real

theorem layer_width {q r Q d z ε : ℝ} (hq : 0 < q) (hqr : q ≤ r) (hr : r ≤ 2*Q)
    (hd : 0 < d) (hqerr : |z - d * log q| ≤ ε) (hrerr : |z - d * log r| ≤ ε) :
    d * (r-q) ≤ 2*Q*(2*ε) := by
  apply width (z := z+ε) hq hqr hr hd
  · linarith [(abs_le.mp hrerr).1]
  · linarith [(abs_le.mp hqerr).2]

theorem layer_deficit {q w j c V : ℕ} (hq : 2 ≤ q) (hw : 1 ≤ w) (hv : 1 ≤ V)
    (hzero : c = 0 → j = 0)
    (h : 2^c * V * q^j < 2 * q^w) : j < w := by
  by_cases hc : c = 0
  · rw [hzero hc]
    exact hw
  exact positive_deficit (by omega) (by omega) hv h

theorem harmonic_count (N : ℕ) (Z : ℝ)
    (a : ℕ → ℝ)
    (ha : ∀ i ∈ Finset.range N, a i ≤ Z / (i+1:ℝ)) :
    ∑ i ∈ Finset.range N, a i ≤ Z * ∑ i ∈ Finset.range N, 1 / (i+1:ℝ) := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => by simpa [div_eq_mul_inv] using ha i hi

#print axioms layer_width
#print axioms layer_deficit
#print axioms harmonic_count
end Uniform1052
