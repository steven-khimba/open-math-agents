import Mathlib.Tactic
namespace SeedDispersion1052

-- The exceptional set consists of multiples of the possible orders.
theorem union_bound {ι : Type} (s : Finset ι)
    (f : ι → Finset ℕ) (B : ℕ) (h : ∀ i ∈ s, (f i).card ≤ B) :
    (s.biUnion f).card ≤ s.card * B := by
  calc
    _ ≤ ∑ i ∈ s, (f i).card := Finset.card_biUnion_le
    _ ≤ ∑ _i ∈ s, B := Finset.sum_le_sum h
    _ = _ := by simp

-- A cutoff permits a single recurrence even after crossing the target.
theorem capped (z : ℕ → ℝ) (G D K : ℝ) 
    (hk : 0 ≤ K)
    (step : ∀ i, min G (z i) ≤ K * (D + ∑ j ∈ Finset.range i, min G (z j)))
    (n : ℕ) :
    D + ∑ j ∈ Finset.range n, min G (z j) ≤ (1+K)^n * D := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,pow_succ]
    have h := mul_le_mul_of_nonneg_left ih (show 0 ≤ 1+K by linarith)
    linarith [step n]

theorem dyadic_gap (N t u : ℕ) (h : t < N) : t ≠ N+u := by omega

#print axioms union_bound
#print axioms capped
#print axioms dyadic_gap
end SeedDispersion1052
