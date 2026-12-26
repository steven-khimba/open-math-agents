import Mathlib.Tactic
namespace DiffuseBranches1052

theorem row (H b c paid : ℝ) (model : H ≤ b + H - c - paid) :
    paid ≤ b - c := by linarith

theorem tail (H b c out top err : ℝ)
    (oddMass : H-c ≤ out+err)
    (budget : top ≤ b-c+err) :
    H-b ≤ out-top+2*err := by linarith

theorem fraction (H b c out top err : ℝ)
    (oddMass : H-c ≤ out+err) (power : 3*b ≤ H)
    (budget : top ≤ b-c+err) :
    3*top + 2*c ≤ out+4*err := by linarith

theorem radical (N R a T Q tailMass err : ℝ)
    (size : 3*a+T ≤ N+err)
    (decomp : N ≤ a+R+Q+err) (spread : Q ≤ tailMass+err) :
    2*a+T ≤ R+tailMass+3*err := by linarith

theorem disjoint {α : Type*} (S : Finset α) (H loss : α → ℝ)
    (eps : ℝ) (bound : ∀ i ∈ S, loss i ≤ eps * H i) :
    ∑ i ∈ S, loss i ≤ eps * ∑ i ∈ S, H i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum bound

#print axioms row
#print axioms tail
#print axioms fraction
#print axioms radical
#print axioms disjoint
end DiffuseBranches1052
