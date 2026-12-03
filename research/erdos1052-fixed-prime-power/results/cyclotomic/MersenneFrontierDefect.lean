import Mathlib

/-- A positive integer in the negative Mersenne residue class is large. -/
theorem mersenne_frontier_defect_bound (u d p n scale : ℤ)
    (hu : 0 ≤ u) (hn : 1 ≤ n) (hp : 2 * p ≤ u + 1)
    (h : scale * d + p = n * u) :
    u - 1 ≤ 2 * (scale * d) := by
  have hn' : 0 ≤ (n - 1) * u := mul_nonneg (by omega) hu
  nlinarith

/-- A defect before a one-root graft has a large transformed defect afterwards. -/
theorem mersenne_singleton_graft_multiple (a m d d' c multiplier receipt : ℤ)
    (h : d' + m = multiplier * (c * d - a * receipt)) :
    multiplier * c ∣ d' + m + multiplier * a * receipt := by
  use d
  rw [h]
  ring

#print axioms mersenne_frontier_defect_bound
#print axioms mersenne_singleton_graft_multiple
