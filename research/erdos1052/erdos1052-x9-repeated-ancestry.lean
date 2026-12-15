import Erdos1052X9RepeatedFiveClosure

/-!
# Binary ancestry of every repeated row away from 3

The exact threshold-nine complement classification implies that every
repeated odd row except the possible boundary row `3^2` belongs to the
stopped closure.  Membership in that closure supplies an actual ancestry
from a high repeated row receiving complete binary transfer.
-/

namespace Erdos1052ActualStoppedClosure

open Erdos1052ActualSimpleForest

theorem StoppedReachable.highTransferSeeds_nonempty {n q : ℕ}
    {h : Erdos1052.IsUnitaryPerfect n} {X : ℕ}
    (hq : StoppedReachable h X q) :
    (highTransferSeeds h X).Nonempty := by
  induction hq with
  | seed hseed => exact ⟨_, hseed⟩
  | step hu _ _ _ ih => exact ih

theorem repeated_mem_stopped_nine_unless_three_squared {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hqOdd : q ∈ oddVertices n)
    (hqRepeated : 2 ≤ n.factorization q)
    (hqNotBoundary : ¬ (q = 3 ∧ n.factorization q = 2)) :
    q ∈ stoppedVertices h 9 := by
  classical
  have hqNotBinary : q ∉ binaryVertices h := by
    intro hqBinary
    have hqSimple : n.factorization q = 1 :=
      (Finset.mem_filter.mp
        (binaryVertices_subset_simpleVertices h hqBinary)).2
    omega
  have hqResidual : q ∈ residualVertices h := by
    exact Finset.mem_sdiff.mpr ⟨hqOdd, hqNotBinary⟩
  by_contra hqNotStopped
  have hqRemaining : q ∈ remainingVertices h 9 :=
    Finset.mem_sdiff.mpr ⟨hqResidual, hqNotStopped⟩
  rcases x9_remaining_complement_classification h with
      hempty | hsimple | hrepeated
  · rw [hempty] at hqRemaining
    simp at hqRemaining
  · rcases hsimple with ⟨hthreeSquared, hfiveSimple, hremaining, _⟩
    rw [hremaining] at hqRemaining
    simp only [Finset.mem_insert, Finset.mem_singleton] at hqRemaining
    rcases hqRemaining with hqThree | hqFive
    · exact hqNotBoundary ⟨hqThree, hqThree ▸ hthreeSquared⟩
    · subst q
      omega
  · rcases hrepeated with ⟨hthreeSquared, _, _, hremaining, _⟩
    rw [hremaining] at hqRemaining
    have hqThree := Finset.mem_singleton.mp hqRemaining
    exact hqNotBoundary ⟨hqThree, hqThree ▸ hthreeSquared⟩

theorem repeated_ne_three_mem_stopped_nine {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hqOdd : q ∈ oddVertices n)
    (hqRepeated : 2 ≤ n.factorization q)
    (hqNeThree : q ≠ 3) :
    q ∈ stoppedVertices h 9 := by
  apply repeated_mem_stopped_nine_unless_three_squared h hqOdd hqRepeated
  exact fun hboundary ↦ hqNeThree hboundary.1

theorem repeated_ne_three_has_binary_funded_ancestor {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hqOdd : q ∈ oddVertices n)
    (hqRepeated : 2 ≤ n.factorization q)
    (hqNeThree : q ≠ 3) :
    (highTransferSeeds h 9).Nonempty := by
  apply StoppedReachable.highTransferSeeds_nonempty
  exact (mem_stoppedVertices_iff h 9).1
    (repeated_ne_three_mem_stopped_nine h hqOdd hqRepeated hqNeThree)

theorem stoppedVertices_eq_empty_of_highTransferSeeds_eq_empty {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (X : ℕ)
    (hseeds : highTransferSeeds h X = ∅) :
    stoppedVertices h X = ∅ := by
  apply Finset.Subset.antisymm
  · intro q hqStopped
    have hreach := (mem_stoppedVertices_iff h X).1 hqStopped
    have hnonempty := StoppedReachable.highTransferSeeds_nonempty hreach
    rw [hseeds] at hnonempty
    exact (Finset.not_nonempty_empty hnonempty).elim
  · exact Finset.empty_subset _

theorem repeated_is_three_squared_of_no_high_transfer_seed {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hqOdd : q ∈ oddVertices n)
    (hqRepeated : 2 ≤ n.factorization q) :
    q = 3 ∧ n.factorization q = 2 := by
  by_contra hqNotBoundary
  have hqStopped := repeated_mem_stopped_nine_unless_three_squared
    h hqOdd hqRepeated hqNotBoundary
  rw [stoppedVertices_eq_empty_of_highTransferSeeds_eq_empty h 9 hseeds]
    at hqStopped
  simp at hqStopped

end Erdos1052ActualStoppedClosure

#print axioms Erdos1052ActualStoppedClosure.StoppedReachable.highTransferSeeds_nonempty
#print axioms Erdos1052ActualStoppedClosure.repeated_mem_stopped_nine_unless_three_squared
#print axioms Erdos1052ActualStoppedClosure.repeated_ne_three_mem_stopped_nine
#print axioms Erdos1052ActualStoppedClosure.repeated_ne_three_has_binary_funded_ancestor
#print axioms Erdos1052ActualStoppedClosure.stoppedVertices_eq_empty_of_highTransferSeeds_eq_empty
#print axioms Erdos1052ActualStoppedClosure.repeated_is_three_squared_of_no_high_transfer_seed
