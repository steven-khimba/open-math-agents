import Mathlib.Tactic
namespace RadicalForest1052

theorem singleCopyCost (b m : ℝ) (base : 0 ≤ b) (copies : 2 ≤ m) :
    m*b ≤ 2*((m-1)*b) := by nlinarith

theorem maxPayment {ι : Type} (s : Finset ι) (base extra largest : ι → ℝ)
    (row : ∀ i ∈ s, largest i ≤ base i + extra i)
    (rad : ∑ i ∈ s, base i ≤ 3) (rep : ∑ i ∈ s, extra i ≤ 3) :
    ∑ i ∈ s, largest i ≤ 6 := by
  calc
    _ ≤ ∑ i ∈ s, (base i + extra i) := Finset.sum_le_sum row
    _ ≤ 6 := by rw [Finset.sum_add_distrib]; linarith

theorem firstBad (H paid d : ℝ) (pos : 0 ≤ d)
    (share : H ≤ d*paid) (budget : paid ≤ 6) : H ≤ 6*d := by nlinarith

theorem expansion (old new prior repeated simple D : ℝ)
    (sources : prior ≤ old+1) (copies : repeated ≤ 6)
    (other : simple ≤ 3*(D-1)) (total : new ≤ old+prior+repeated+simple) :
    new ≤ 2*old+1+6+3*(D-1) := by linarith

theorem unused {ι : Type} (suppliers used : Finset ι)
    (more : used.card < suppliers.card) :
    ∃ x ∈ suppliers, x ∉ used := by
  by_contra! h
  exact (not_le_of_gt more) (Finset.card_le_card h)

theorem finiteRounds (B : ℕ → ℝ) (cost : ℝ) (h : ℕ)
    (step : ∀ i < h, B (i+1) ≤ B 0 + B i + cost) :
    B h ≤ ((h:ℝ)+1)*B 0 + (h:ℝ)*cost := by
  induction h with
  | zero => simp
  | succ h ih =>
    push_cast
    linarith [ih (fun i hi => step i (by omega)), step h (by omega)]

#print axioms finiteRounds
#print axioms singleCopyCost
#print axioms maxPayment
#print axioms firstBad
#print axioms expansion
#print axioms unused
end RadicalForest1052
