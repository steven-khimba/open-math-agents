import Mathlib.Tactic
namespace SecondaryTail1052

theorem compression (H O I g E r s C η : ℝ)
    (nn : 0 ≤ g) (he : E ≤ O + I + 1)
    (hs : 0 ≤ η)
    (abc : (1-η)*(H+I-g) ≤ O + I + E - g + r + s + C) :
    (1-η)*H ≤ 2*O+(1+η)*I + 1 + r + s + C := by
  nlinarith [mul_nonneg hs nn]

theorem branches (vertices arcs roots forks marks : ℕ)
    (indeg : arcs + roots ≤ vertices + marks)
    (outdeg : vertices + forks ≤ arcs) :
    roots + forks ≤ marks := by omega

theorem budgets (fC fW fU jC jW bC bW outCW inWC inCC m I O η err J : ℝ)
    (hu : 0 ≤ fU)
    (hη : 0 ≤ η) (hfW : 0 ≤ fW)
    (cut : fW + outCW ≤ bW+jW+inWC)
    (direct : fU + jC + jW ≤ J)
    (core : (1-η)*fC ≤ 2*O+(1+η)*I+err)
    (sides : O ≤ bC+jC+outCW+inCC)
    (inputs : I ≤ m)
    (merged : inWC+inCC ≤ m) :
    (1-η)*(fC+fW+fU) ≤ 2*(bC+bW+J)+(3+η)*m+err := by
  have h1 : (1+η)*I ≤ (1+η)*m :=
    mul_le_mul_of_nonneg_left inputs (by linarith)
  nlinarith [mul_nonneg hη hfW, mul_nonneg hη hu]

end SecondaryTail1052
#print axioms SecondaryTail1052.compression
#print axioms SecondaryTail1052.branches
#print axioms SecondaryTail1052.budgets
