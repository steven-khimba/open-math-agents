import Mathlib.Data.Nat.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

open scoped BigOperators

namespace Erdos1052ReceiverLayerCut

/--
The log-free finite-product core of the selected receiver-layer cut.

`R` is the product of the selected simple seed roots, `C` is the total
dyadic cost of their components, and `q ^ T` is the selected output to one
repeated receiver.  The hypotheses abstract the two mathematical inputs:

* selected abundance below two gives `2 ^ C * q ^ T < 2 * R`;
* roots in half-order layer `d i` divide `2 ^ (d i) + 1`, giving the product
  upper bound on `R`.

The conclusion is exactly the integer inequality before logarithms are
taken.  It is conditional arithmetic only; it does not formalise the forest
construction or prove the Erdős 1052 conjecture.
-/
theorem selected_layer_product_cut {ι : Type*} (S : Finset ι)
    (d : ι → ℕ) (C q T R : ℕ)
    (hne : S.Nonempty)
    (hcard : S.card ≤ C)
    (habundance : 2 ^ C * q ^ T < 2 * R)
    (hroots : R ≤ ∏ i ∈ S, (2 ^ d i + 1)) :
    2 ^ (S.card - 1) * q ^ T < ∏ i ∈ S, (2 ^ d i + 1) := by
  have hcard_pos : 0 < S.card := Finset.card_pos.mpr hne
  have hdouble_pow : 2 * 2 ^ (S.card - 1) = 2 ^ S.card := by
    calc
      2 * 2 ^ (S.card - 1) = 2 ^ (S.card - 1) * 2 := Nat.mul_comm _ _
      _ = 2 ^ ((S.card - 1) + 1) := (pow_succ _ _).symm
      _ = 2 ^ S.card := by congr; omega
  have hpow : 2 ^ S.card ≤ 2 ^ C := Nat.pow_le_pow_right (by omega) hcard
  have hdouble : 2 * (2 ^ (S.card - 1) * q ^ T) < 2 * R := by
    calc
      2 * (2 ^ (S.card - 1) * q ^ T) = 2 ^ S.card * q ^ T := by
        rw [← mul_assoc, hdouble_pow]
      _ ≤ 2 ^ C * q ^ T := Nat.mul_le_mul_right _ hpow
      _ < 2 * R := habundance
  have hlt : 2 ^ (S.card - 1) * q ^ T < R := by omega
  exact hlt.trans_le hroots

/-- A convenient singleton form of `selected_layer_product_cut`. -/
theorem singleton_layer_cut {ι : Type*} (i : ι) (d : ι → ℕ)
    (C q T R : ℕ)
    (hcost : 1 ≤ C)
    (habundance : 2 ^ C * q ^ T < 2 * R)
    (hroot : R ≤ 2 ^ d i + 1) :
    q ^ T < 2 ^ d i + 1 := by
  simpa using selected_layer_product_cut ({i} : Finset ι) d C q T R
    (by simp) (by simpa using hcost) habundance (by simpa using hroot)

end Erdos1052ReceiverLayerCut

#print axioms Erdos1052ReceiverLayerCut.selected_layer_product_cut
#print axioms Erdos1052ReceiverLayerCut.singleton_layer_cut
