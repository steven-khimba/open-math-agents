import Mathlib.Tactic
namespace MovingCapacity1052

-- Total charge W, with light contributions and a deleted fraction.
theorem absorb (W k D c loss : ℝ)
    (h : (1-loss)*W ≤ k*c + 2*k*W/D)
    (pos : 0 < 1-loss-2*k/D) :
    W ≤ k*c/(1-loss-2*k/D) := by
  apply (le_div_iff₀ pos).mpr
  rw [mul_sub, ← mul_div_assoc]
  linarith [show W*(2*k)/D = 2*k*W/D by ring]

-- A geometric tower of virtual rows has unit charge at first occurrence.
theorem telescope (l : ℝ) (n : ℕ) :
    (1-1/l)*(∑ i ∈ Finset.range n, (1/l)^i) + (1/l)^n = 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, pow_succ]
    linarith

theorem tail (s excess k : ℝ) (hs : 0 ≤ s)
    (h : s + (2/3)*excess ≤ 3*k) : excess ≤ 9*k/2 := by linarith

#print axioms absorb
#print axioms telescope
#print axioms tail
end MovingCapacity1052
