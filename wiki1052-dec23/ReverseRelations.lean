import Mathlib.Tactic
namespace ReverseRelations1052

theorem single (old new start finish loss : ℝ)
    (step : new ≤ old + finish - start - loss) :
    new - finish ≤ old - start - loss := by linarith

theorem chain (n : ℕ) (s b l : ℕ → ℝ)
    (step : ∀ i < n, s (i+1) ≤ s i + b (i+1) - b i - l i) :
    s n + ∑ i ∈ Finset.range n, l i ≤ s 0 + b n - b 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    linarith [ih (fun i hi => step i (by omega)),step n (by omega)]

theorem charge (old new b g last loss : ℝ)
    (terminal : 0 ≤ new) (initial : old + g ≤ b)
    (chainBound : new + loss ≤ old + last - b) :
    g + loss ≤ last := by linarith

theorem nullity (n m d r : ℕ)
    (r1 : r ≤ d + m) (r2 : n + 1 ≤ r + m) :
    n + 1 ≤ d + 2*m := by omega

theorem globalBound (total basis missing radical : ℝ)
    (partition : total = basis + missing) (input : basis ≤ radical) :
    total-radical ≤ missing := by linarith

theorem run (first lastBase mult split : ℝ)
    (cost : split ≤ mult*lastBase)
    (net : 0 < (first-lastBase) - (mult-1)*lastBase) :
    split < first := by linarith

#print axioms run
#print axioms single
#print axioms chain
#print axioms charge
#print axioms nullity
#print axioms globalBound
end ReverseRelations1052
