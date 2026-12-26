import Mathlib.Tactic
namespace RadicalTail1052

theorem tree_bound (h root extra outside rad tail marks logCount g size diff η C : ℝ)
    (hg : 0 ≤ g) (he : 0 ≤ η) (hs : size ≤ root+extra+1)
    (gap : diff ≤ size-h+extra+logCount)
    (abc : (1-η)*(size-g) ≤ rad+extra+outside+tail+marks+diff-g+C) :
    h ≤ marks + η*(root+extra+1)+rad+2*extra+outside+tail+logCount+C := by
  nlinarith [mul_nonneg he hg, mul_le_mul_of_nonneg_left hs he]

theorem recurrence (m : ℕ) (u : ℕ → ℝ) (D : ℝ) (zero : u 0 = 0)
    (step : ∀ i < m, u (i+1) ≤ 2*u i + D) :
    u m ≤ ((2:ℝ)^m-1)*D := by
  induction m with
  | zero => simp [zero]
  | succ m ih =>
    have h := ih (fun i hi => step i (by omega))
    rw [pow_succ]
    linarith [step m (by omega)]

theorem cycle_load (height externalWeight visits omitted flow : ℝ)
    (bal : height ≤ externalWeight+visits)
    (rem : visits ≤ omitted+flow) : height-omitted-externalWeight ≤ flow := by
  linarith

end RadicalTail1052
#print axioms RadicalTail1052.tree_bound
#print axioms RadicalTail1052.recurrence
#print axioms RadicalTail1052.cycle_load

namespace RadicalTail1052
theorem after_deletion (A j out tail marks w tax : ℝ)
    (hj : 0 ≤ j) (ht : 0 ≤ tax)
    (bal : A+j ≤ marks+out+tail)
    (rec_bound : marks ≤ (w-1)*(tail+out+2*j+tax)) :
    A ≤ w*(tail+out+2*j+tax) := by
  nlinarith

theorem transit {ι : Type*} [Fintype ι] (F : ι → ι → ℝ)
    (h f g : ι → ℝ) (res : ∀ i, g i ≤ h i)
    (nonneg : ∀ i j, 0 ≤ F i j) (hh : ∀ i, 0 < h i)
    (incoming : ∀ j, f j + ∑ i, F i j ≤ h j) (j : ι) :
    f j + ∑ i, (g i / h i) * F i j ≤ h j := by
  apply le_trans _ (incoming j)
  apply add_le_add_right
  apply Finset.sum_le_sum
  intro i _
  exact mul_le_of_le_one_left (nonneg i j) ((div_le_one (hh i)).mpr (res i))
end RadicalTail1052
#print axioms RadicalTail1052.after_deletion
#print axioms RadicalTail1052.transit
