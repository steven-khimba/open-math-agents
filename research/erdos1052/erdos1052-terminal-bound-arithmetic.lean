import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

/-! Exact rational certificates for the terminal-prime abundance bounds. -/

namespace OMA.Erdos1052TerminalBounds

open scoped BigOperators

private def headProduct : ℚ :=
  ∏ p ∈ (Finset.Icc 3 100).filter Nat.Prime, (1 + 1 / (p : ℚ) ^ 2)

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
theorem repeated_component_ceiling : headProduct * (198 / 197) < 61 / 50 := by
  decide +kernel

theorem single_chain_ceiling :
    (3 / 2 : ℚ) * (61 / 50) < 32 / 17 ∧
    (8 / 5 : ℚ) * (61 / 50) * (9 / 10) < 32 / 17 ∧
    (16 / 9 : ℚ) * (61 / 50) * (9 / 10) * (25 / 26) < 32 / 17 := by
  norm_num

private def correctedFactor (p : ℚ) : ℚ := p * (p + 1) / (p ^ 2 + 1)
private def correctedTail (p : ℚ) : ℚ := correctedFactor p * p / (p - 1)

private def pathThreeCeiling : ℚ :=
  correctedFactor 3 * correctedFactor 5 * correctedFactor 19 *
    correctedFactor 37 * correctedFactor 73 * correctedTail 1021

private def pathThirteenCeiling : ℚ :=
  correctedFactor 13 * correctedFactor 103 * correctedTail 617

theorem corrected_path_comparisons :
    correctedFactor 3 * correctedTail 11 < pathThreeCeiling ∧
    correctedFactor 3 * correctedFactor 5 * correctedTail 29 < pathThreeCeiling ∧
    correctedFactor 3 * correctedFactor 5 * correctedFactor 19 *
      correctedTail 75 < pathThreeCeiling ∧
    correctedFactor 3 * correctedFactor 5 * correctedFactor 19 *
      correctedFactor 37 * correctedTail 147 < pathThreeCeiling ∧
    correctedFactor 13 * correctedTail 181 < pathThirteenCeiling ∧
    (3801 / 3125 : ℚ) * pathThreeCeiling * pathThirteenCeiling < 2048 / 1025 := by
  norm_num [correctedFactor, correctedTail, pathThreeCeiling, pathThirteenCeiling]

private def fixedSimpleFactors : List ℕ := [7, 11, 17, 43, 67, 83, 257, 331, 661]

theorem three_eleven_fixed_abundance :
    ((3 : ℚ) ^ 11 + 1) / (3 : ℚ) ^ 11 *
      (fixedSimpleFactors.map fun q => 1 + 1 / (q : ℚ)).prod = 262144 / 187353 := by
  norm_num [fixedSimpleFactors]

theorem two_extra_terminal_ceilings :
    (24 / 22 : ℚ) * (32 / 30) < 729 / 512 ∧
    (4 / 3 : ℚ) * (16 / 15) < 729 / 512 ∧
    (4 / 3 : ℚ) * (18 / 17) < 729 / 512 := by
  norm_num

end OMA.Erdos1052TerminalBounds

#print axioms OMA.Erdos1052TerminalBounds.repeated_component_ceiling
#print axioms OMA.Erdos1052TerminalBounds.single_chain_ceiling
#print axioms OMA.Erdos1052TerminalBounds.corrected_path_comparisons
#print axioms OMA.Erdos1052TerminalBounds.three_eleven_fixed_abundance
