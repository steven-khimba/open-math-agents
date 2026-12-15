import Erdos1052ActualSimpleTerminalAdapter
import Erdos1052WikiBoundedPrimeComponentsValidation

/-!
# End-to-end concrete boundary-depth composition

This module combines the actual simple-prime terminal/depth support bound with
the independently validated bounded-prime-support theorem.
-/

namespace Erdos1052ActualBoundaryDepthComposition

open Erdos1052ActualSimpleForest
open Erdos1052ActualSimpleTerminalDepth
open Erdos1052ActualSimpleTerminalAdapter

/-- For an actual unitary perfect number, a strict bound `d` on every selected
canonical simple ancestry level gives the explicit binary-exponent bound with
`H = 1 + |R| + |T|d`. -/
theorem actual_padicValNat_two_le_of_boundary_depth {n d : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (level_lt : ∀ p ∈ simpleVertices n,
      (simpleTerminalData h p).2 < d) :
    let H := 1 + (repeatedVertices n).card +
      (divisibilityTerminals n).card * d
    padicValNat 2 n ≤ (2 ^ H) ^ (2 ^ H) := by
  let H := 1 + (repeatedVertices n).card +
    (divisibilityTerminals n).card * d
  have support : n.primeFactors.card ≤ H := by
    simpa [H] using primeFactors_card_le_boundary_depth h level_lt
  exact OMA.BoundedPrimeComponents.valuation_bound H n h support

/-- Boundary-width form of the concrete result. If the number of repeated odd
rows plus divisibility terminals is at most `K`, then `D = max 1 d` gives the
support cap `1 + K*D` used in the synthesis note. -/
theorem actual_padicValNat_two_le_of_boundary_width_and_depth {n d K : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (level_lt : ∀ p ∈ simpleVertices n,
      (simpleTerminalData h p).2 < d)
    (boundary_width :
      (repeatedVertices n).card + (divisibilityTerminals n).card ≤ K) :
    let D := max 1 d
    let H := 1 + K * D
    padicValNat 2 n ≤ (2 ^ H) ^ (2 ^ H) := by
  let D := max 1 d
  let H := 1 + K * D
  have support0 := primeFactors_card_le_boundary_depth h level_lt
  have hDpos : 0 < D := by dsimp [D]; omega
  have hdD : d ≤ D := Nat.le_max_right 1 d
  have repeated_scaled :
      (repeatedVertices n).card ≤ (repeatedVertices n).card * D :=
    Nat.le_mul_of_pos_right _ hDpos
  have terminal_scaled :
      (divisibilityTerminals n).card * d ≤
        (divisibilityTerminals n).card * D :=
    Nat.mul_le_mul_left _ hdD
  have boundary_scaled :
      (repeatedVertices n).card + (divisibilityTerminals n).card * d ≤
        ((repeatedVertices n).card +
          (divisibilityTerminals n).card) * D := by
    rw [Nat.add_mul]
    exact Nat.add_le_add repeated_scaled terminal_scaled
  have boundary_K :
      ((repeatedVertices n).card +
        (divisibilityTerminals n).card) * D ≤ K * D :=
    Nat.mul_le_mul_right D boundary_width
  have support : n.primeFactors.card ≤ H := by
    dsimp [H]
    omega
  exact OMA.BoundedPrimeComponents.valuation_bound H n h support

#print axioms Erdos1052ActualBoundaryDepthComposition.actual_padicValNat_two_le_of_boundary_depth
#print axioms Erdos1052ActualBoundaryDepthComposition.actual_padicValNat_two_le_of_boundary_width_and_depth

end Erdos1052ActualBoundaryDepthComposition
