import Finite137
import Inclusive137
import Cut137
import Height137
/-! Unconditional conclusions, with both interval conventions. -/
namespace Erdos137.erdos_137.variants
theorem multiple_powerful_factors : Target137 :=
  OMA.R_Erdos137_erdos_137_variants_multiple_powerful_factors_R2.main
    OMA.solution Cut137.largeWindow

theorem inclusive : Inclusive137 := inclusive_of_target multiple_powerful_factors

theorem finite_powerful_blocks :
    {z : ℕ × ℕ | 3 ≤ z.1 ∧ (∏ x ∈ Finset.Ioc z.2 (z.2+z.1), x).Powerful}.Finite :=
  Blocks137.finite_of_inclusive inclusive

#print axioms finite_powerful_blocks
#print axioms multiple_powerful_factors
#print axioms inclusive
end Erdos137.erdos_137.variants
