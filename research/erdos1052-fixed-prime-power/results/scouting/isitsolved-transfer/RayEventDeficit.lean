import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring

namespace Erdos1052

/-- Clear the dyadic denominator in the difference between the current
endpoint product and the target `numerator / denominator`. -/
def rayDeficit (denominator numerator endpointProduct dyadicScale : ℤ) : ℤ :=
  denominator * endpointProduct - numerator * dyadicScale

/-- Appending one mark multiplies one endpoint by `jump`, subtracts one,
and multiplies the dyadic scale by `jump`. The other endpoints give the
cofactor in the integer recurrence. -/
theorem rayDeficit_next {ι : Type*} [DecidableEq ι] (rays : Finset ι)
    (endpoint : ι → ℤ) {ray : ι} (h : ray ∈ rays)
    (denominator numerator scale jump : ℤ) :
    rayDeficit denominator numerator
        (∏ i ∈ rays, if i = ray then jump * endpoint i - 1 else endpoint i)
        (jump * scale) =
      jump * rayDeficit denominator numerator (∏ i ∈ rays, endpoint i) scale -
        denominator * ∏ i ∈ rays.erase ray, endpoint i := by
  rw [← rays.mul_prod_erase _ h, ← rays.mul_prod_erase endpoint h]
  rw [if_pos rfl]
  have hcofactor :
      (∏ i ∈ rays.erase ray, if i = ray then jump * endpoint i - 1 else endpoint i) =
        ∏ i ∈ rays.erase ray, endpoint i := by
    apply Finset.prod_congr rfl
    intro i hi
    exact if_neg (Finset.ne_of_mem_erase hi)
  rw [hcofactor]
  unfold rayDeficit
  ring

end Erdos1052

#print axioms Erdos1052.rayDeficit_next
