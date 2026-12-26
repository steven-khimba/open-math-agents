import Mathlib.Tactic
namespace RadicalPacking1052

-- Two entries in the same congruence class, with larger entry second.
theorem spacing (p q d : ℕ) (h : p < q) (hd : d ∣ q-p) :
    p + d ≤ q := by
  have := Nat.le_of_dvd (by omega : 0 < q-p) hd
  omega

-- Distinct increasing entries in a single class give a factorial.
theorem packing (p : ℕ → ℕ) (d : ℕ)
    (inc : StrictMono p)
    (same : ∀ i, d ∣ p (i+1) - p i) (n : ℕ) :
    d^n * n.factorial ≤ ∏ i ∈ Finset.range n, p (i+1) := by
  have step (i : ℕ) : d*i ≤ p i := by
    induction i with
    | zero => simp
    | succ i ih =>
      have := spacing _ _ _ (inc (Nat.lt_succ_self i)) (same i)
      rw [Nat.mul_succ]
      change d*i+d ≤ p (i+1)
      exact le_trans (Nat.add_le_add_right ih d) this
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, Nat.factorial_succ, pow_succ]
    calc
      _ = d^n * n.factorial * (d*(n+1)) := by ring
      _ ≤ _ := Nat.mul_le_mul ih (step (n+1))

#print axioms spacing
#print axioms packing
end RadicalPacking1052
