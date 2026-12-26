import Mathlib.Tactic
namespace BalancedLayers1052

-- Round-robin sums differ by at most the initial spread.
-- A_i ≥ B_i ≥ A_(i+1) for the earlier and later columns.
theorem round_robin (A B : ℕ → ℝ) (n : ℕ)
    (h : ∀ i < n, A (i+1) ≤ B i) :
    (∑ i ∈ Finset.range n, A i) - (∑ i ∈ Finset.range n, B i)
      ≤ A 0 - A n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    have prev := ih (fun i hi => h i (by omega))
    have step := h n (by omega)
    linarith

-- The mass cannot decrease too slowly when the maximal term is excessive.
theorem trim {L x r : ℝ}
    (h : L / (1000*r) < x) :
    L-x < (1-1/(1000*r))*L := by
  have he : 1/(1000*r)*L = L/(1000*r) := by ring
  rw [sub_mul, one_mul, he]
  linarith

-- One valuation coordinate prevents the small product being exactly one.
theorem private_prime (x c err B : ℝ) (hx : B < x) (hb : 0 ≤ B)
    (hc : 1 ≤ |c|) (he : |err| ≤ B) : c*x + err ≠ 0 := by
  intro h
  have hp : 0 ≤ x := by linarith
  have ht := mul_le_mul_of_nonneg_right hc hp
  have heq : c*x = -err := by linarith
  have hk : |c| * x = |err| := by
    rw [← abs_of_nonneg hp, ← abs_mul, heq, abs_neg]
  linarith

-- In a combination from fast blocks the first logarithm dominates all later terms.
theorem first_term (x rest : ℝ) (h : |rest| < |x|) : x+rest ≠ 0 := by
  intro he
  rw [show rest = -x by linarith, abs_neg] at h
  exact lt_irrefl _ h

-- Sum the lower bounds from disjoint blocks and use h ≤ cL.
theorem combine (h r L m t c : ℝ) (hh : 0 < h) (hr : 0 < r)
    (hc : 0 ≤ c) (ht : 0 ≤ t) (hm : 0 ≤ m) (hl : h ≤ c*L)
    (hcov : h*h*L ≤ m*r*(h*t + r*L)) :
    h*h ≤ m*r*(c*t+r) := by
  have hL : 0 < L := by
    by_contra! hneg
    have he := mul_nonpos_of_nonneg_of_nonpos hc hneg
    linarith
  apply le_of_mul_le_mul_right _ hL
  calc
    h*h*L ≤ m*r*(h*t+r*L) := hcov
    _ ≤ m*r*((c*L)*t+r*L) := by gcongr
    _ = m*r*(c*t+r)*L := by ring

#print axioms round_robin
#print axioms trim
#print axioms private_prime
#print axioms first_term
#print axioms combine
end BalancedLayers1052
