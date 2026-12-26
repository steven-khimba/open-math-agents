import Mathlib.Tactic
namespace RamificationDepth1052

theorem expose (count canonical localCost inc height atTwo b : ℝ)
    (budget : count - canonical + localCost ≤ b)
    (countBound : inc ≤ height - atTwo) :
    count + inc - (canonical + height) + (localCost + atTwo) ≤ b := by
  linarith

theorem pullback (count canonical localCost discrepancy nextCost b : ℝ)
    (budget : count - canonical + localCost ≤ b)
    (eff : 0 ≤ discrepancy) (reduced : nextCost ≤ localCost) :
    count - (canonical + discrepancy) + nextCost ≤ b := by
  linarith

theorem block (n : ℕ) (g b : ℕ → ℝ) (hg : Antitone g)
    (hb : ∀ i, g i ≤ b i) :
    (n:ℝ) * g (2*n) ≤ ∑ i ∈ Finset.range n, b (n+i) := by
  calc
    _ = ∑ _i ∈ Finset.range n, g (2*n) := by simp
    _ ≤ _ := Finset.sum_le_sum fun i hi => by
      have := Finset.mem_range.mp hi
      exact (hg (show n+i ≤ 2*n by omega)).trans (hb _)

theorem index (c m b : ℝ) (hc : 0 < c) (_hm : 0 < m)
    (cost : c/m ≤ b) : 1/m ≤ b/c := by
  rw [le_div_iff₀ hc]
  rw [div_mul_eq_mul_div, one_mul]
  exact cost

#print axioms expose
#print axioms pullback
#print axioms block
#print axioms index
end RamificationDepth1052
