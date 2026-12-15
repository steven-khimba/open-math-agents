import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

open scoped BigOperators

namespace Erdos1052ForestTelescoping

/--
The exact finite-product identity behind the forest abundance argument.

`vertices` is a finite collection of forest vertices and `roots` is its set
of roots.  Every non-root has one specified parent in `vertices`.  At a
vertex `u`, the local successor factorisation says that `label u + 1` is a
power of two, times an external output, times the labels of all children of
`u` in the forest.

Multiplying the local identities counts each non-root label exactly once as
a child.  Multiplication by the root labels then restores the product of all
vertex labels, yielding the stated telescoping identity.  Acyclicity is not
needed for this algebraic identity: unique parentage and the separation of
roots from non-roots are exactly the incidence facts used in the proof.
-/
theorem forest_product_telescopes {ι : Type*} [DecidableEq ι]
    (vertices roots : Finset ι) (parent : ι → ι)
    (label cost external : ι → ℕ)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hlocal : ∀ u ∈ vertices,
      label u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u, label v) :
    (∏ r ∈ roots, label r) * (∏ u ∈ vertices, (label u + 1)) =
      2 ^ (∑ u ∈ vertices, cost u) *
        (∏ u ∈ vertices, external u) *
          (∏ u ∈ vertices, label u) := by
  have hchildren :
      (∏ u ∈ vertices,
          ∏ v ∈ vertices \ roots with parent v = u, label v) =
        ∏ v ∈ vertices \ roots, label v := by
    exact Finset.prod_fiberwise_of_maps_to hparent label
  have hlocal_product :
      (∏ u ∈ vertices, (label u + 1)) =
        2 ^ (∑ u ∈ vertices, cost u) *
          (∏ u ∈ vertices, external u) *
            (∏ v ∈ vertices \ roots, label v) := by
    calc
      (∏ u ∈ vertices, (label u + 1)) =
          ∏ u ∈ vertices,
            (2 ^ cost u * external u *
              ∏ v ∈ vertices \ roots with parent v = u, label v) :=
        Finset.prod_congr rfl hlocal
      _ = (∏ u ∈ vertices, 2 ^ cost u) *
            (∏ u ∈ vertices, external u) *
              (∏ u ∈ vertices,
                ∏ v ∈ vertices \ roots with parent v = u, label v) := by
        simp only [Finset.prod_mul_distrib]
      _ = 2 ^ (∑ u ∈ vertices, cost u) *
            (∏ u ∈ vertices, external u) *
              (∏ v ∈ vertices \ roots, label v) := by
        rw [Finset.prod_pow_eq_pow_sum, hchildren]
  rw [hlocal_product]
  have hpartition :
      (∏ v ∈ vertices \ roots, label v) * (∏ r ∈ roots, label r) =
        ∏ u ∈ vertices, label u :=
    Finset.prod_sdiff hroots
  rw [← hpartition]
  ac_rfl

/--
The form consumed by a receiver-layer cut.  Once the product of the local
successor ratios is below two, the telescoping identity turns that analytic
bound into a strict bound on the total external output by twice the root
product.
-/
theorem forest_output_lt_twice_root_product {ι : Type*} [DecidableEq ι]
    (vertices roots : Finset ι) (parent : ι → ι)
    (label cost external : ι → ℕ)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hpositive : ∀ u ∈ vertices, 0 < label u)
    (hlocal : ∀ u ∈ vertices,
      label u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u, label v)
    (habundance :
      (∏ u ∈ vertices, (label u + 1)) <
        2 * ∏ u ∈ vertices, label u) :
    2 ^ (∑ u ∈ vertices, cost u) *
        (∏ u ∈ vertices, external u) <
      2 * ∏ r ∈ roots, label r := by
  have htel := forest_product_telescopes vertices roots parent label cost external
    hroots hparent hlocal
  have hroot_positive : 0 < ∏ r ∈ roots, label r :=
    Finset.prod_pos fun r hr ↦ hpositive r (hroots hr)
  have hlabels_positive : 0 < ∏ u ∈ vertices, label u :=
    Finset.prod_pos hpositive
  have hscaled := (Nat.mul_lt_mul_left hroot_positive).mpr habundance
  rw [htel] at hscaled
  apply (Nat.mul_lt_mul_right hlabels_positive).mp
  simpa only [mul_assoc, mul_comm, mul_left_comm] using hscaled

/--
A selected receiver power can replace the full external-output product in the
forest bound.  This is the exact strict inequality expected by the
receiver-layer cut, with total forest cost as `C` and the product of forest
roots as `R`.
-/
theorem selected_receiver_power_lt_twice_root_product
    {ι : Type*} [DecidableEq ι]
    (vertices roots : Finset ι) (parent : ι → ι)
    (label cost external : ι → ℕ) (q T : ℕ)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hpositive : ∀ u ∈ vertices, 0 < label u)
    (hlocal : ∀ u ∈ vertices,
      label u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u, label v)
    (habundance :
      (∏ u ∈ vertices, (label u + 1)) <
        2 * ∏ u ∈ vertices, label u)
    (hselected : q ^ T ≤ ∏ u ∈ vertices, external u) :
    2 ^ (∑ u ∈ vertices, cost u) * q ^ T <
      2 * ∏ r ∈ roots, label r := by
  have hforest := forest_output_lt_twice_root_product
    vertices roots parent label cost external hroots hparent hpositive hlocal habundance
  exact (Nat.mul_le_mul_left _ hselected).trans_lt hforest

/--
Divisibility is a convenient sufficient condition for the selected-output
hypothesis above.  Positivity of every external factor makes their product
positive, so a divisor `q ^ T` is bounded by that product.
-/
theorem selected_receiver_power_dvd_lt_twice_root_product
    {ι : Type*} [DecidableEq ι]
    (vertices roots : Finset ι) (parent : ι → ι)
    (label cost external : ι → ℕ) (q T : ℕ)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hlabel_positive : ∀ u ∈ vertices, 0 < label u)
    (hexternal_positive : ∀ u ∈ vertices, 0 < external u)
    (hlocal : ∀ u ∈ vertices,
      label u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u, label v)
    (habundance :
      (∏ u ∈ vertices, (label u + 1)) <
        2 * ∏ u ∈ vertices, label u)
    (hselected_dvd : q ^ T ∣ ∏ u ∈ vertices, external u) :
    2 ^ (∑ u ∈ vertices, cost u) * q ^ T <
      2 * ∏ r ∈ roots, label r := by
  apply selected_receiver_power_lt_twice_root_product
    vertices roots parent label cost external q T hroots hparent hlabel_positive
    hlocal habundance
  exact Nat.le_of_dvd (Finset.prod_pos hexternal_positive) hselected_dvd

/--
An exact global odd-row abundance identity forces abundance below two for
every selected subcollection of rows.

The complement cannot decrease abundance: for each natural label `x`, its
successor factor `x + 1` is at least `x`.  Splitting the global products into
selected and complementary factors, the exact binary identity first gives a
strict global bound, and positivity permits cancellation of the binary and
complement products.
-/
theorem selected_abundance_lt_two_of_global_odd_identity
    {ι : Type*} [DecidableEq ι]
    (all selected : Finset ι) (label : ι → ℕ) (a : ℕ)
    (hselected : selected ⊆ all)
    (hglobal :
      (2 ^ a + 1) * (∏ u ∈ all, (label u + 1)) =
        2 ^ (a + 1) * ∏ u ∈ all, label u) :
    (∏ u ∈ selected, (label u + 1)) <
      2 * ∏ u ∈ selected, label u := by
  let complement := all \ selected
  have hall_successor_positive : 0 < ∏ u ∈ all, (label u + 1) :=
    Finset.prod_pos fun u hu ↦ by omega
  have hbinary_positive : 0 < 2 ^ a := Nat.pow_pos (by omega)
  have hstrict_global :
      2 ^ a * (∏ u ∈ all, (label u + 1)) <
        2 ^ (a + 1) * ∏ u ∈ all, label u := by
    calc
      2 ^ a * (∏ u ∈ all, (label u + 1)) <
          (2 ^ a + 1) * ∏ u ∈ all, (label u + 1) :=
        (Nat.mul_lt_mul_right hall_successor_positive).mpr (Nat.lt_add_one _)
      _ = 2 ^ (a + 1) * ∏ u ∈ all, label u := hglobal
  have hsuccessor_partition :
      (∏ u ∈ complement, (label u + 1)) *
          (∏ u ∈ selected, (label u + 1)) =
        ∏ u ∈ all, (label u + 1) :=
    Finset.prod_sdiff hselected
  have hlabel_partition :
      (∏ u ∈ complement, label u) * (∏ u ∈ selected, label u) =
        ∏ u ∈ all, label u :=
    Finset.prod_sdiff hselected
  have hpartitioned :
      2 ^ a *
          ((∏ u ∈ selected, (label u + 1)) *
            ∏ u ∈ complement, (label u + 1)) <
        2 ^ a *
          (2 * (∏ u ∈ selected, label u) *
            ∏ u ∈ complement, label u) := by
    calc
      2 ^ a *
          ((∏ u ∈ selected, (label u + 1)) *
            ∏ u ∈ complement, (label u + 1)) =
          2 ^ a * ∏ u ∈ all, (label u + 1) := by
        rw [← hsuccessor_partition]
        ac_rfl
      _ < 2 ^ (a + 1) * ∏ u ∈ all, label u := hstrict_global
      _ = 2 ^ a *
          (2 * (∏ u ∈ selected, label u) *
            ∏ u ∈ complement, label u) := by
        rw [pow_succ, ← hlabel_partition]
        ac_rfl
  have hafter_binary_cancel :
      (∏ u ∈ selected, (label u + 1)) *
          (∏ u ∈ complement, (label u + 1)) <
        2 * (∏ u ∈ selected, label u) *
          ∏ u ∈ complement, label u :=
    (Nat.mul_lt_mul_left hbinary_positive).mp hpartitioned
  have hcomplement_le :
      (∏ u ∈ complement, label u) ≤
        ∏ u ∈ complement, (label u + 1) :=
    Finset.prod_le_prod (fun _ _ ↦ Nat.zero_le _) (fun _ _ ↦ by omega)
  have hcomplement_successor_positive :
      0 < ∏ u ∈ complement, (label u + 1) :=
    Finset.prod_pos fun u hu ↦ by omega
  apply (Nat.mul_lt_mul_right hcomplement_successor_positive).mp
  calc
    (∏ u ∈ selected, (label u + 1)) *
        (∏ u ∈ complement, (label u + 1)) <
      2 * (∏ u ∈ selected, label u) *
        ∏ u ∈ complement, label u := hafter_binary_cancel
    _ ≤ (2 * ∏ u ∈ selected, label u) *
        ∏ u ∈ complement, (label u + 1) :=
      Nat.mul_le_mul_left _ hcomplement_le

/--
End-to-end composition of the global odd-row identity with the finite forest
telescoping argument.  The selected forest vertices form a subcollection of
all odd rows.  The global identity supplies their abundance bound below two;
local forest factorisations telescope; and divisibility of the external
product by the selected receiver power yields the receiver-layer cut.
-/
theorem receiver_power_cut_of_global_odd_identity_and_forest
    {ι : Type*} [DecidableEq ι]
    (all vertices roots : Finset ι) (parent : ι → ι)
    (label cost external : ι → ℕ) (a q T : ℕ)
    (hvertices : vertices ⊆ all)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hlabel_positive : ∀ u ∈ vertices, 0 < label u)
    (hexternal_positive : ∀ u ∈ vertices, 0 < external u)
    (hlocal : ∀ u ∈ vertices,
      label u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u, label v)
    (hglobal :
      (2 ^ a + 1) * (∏ u ∈ all, (label u + 1)) =
        2 ^ (a + 1) * ∏ u ∈ all, label u)
    (hselected_dvd : q ^ T ∣ ∏ u ∈ vertices, external u) :
    2 ^ (∑ u ∈ vertices, cost u) * q ^ T <
      2 * ∏ r ∈ roots, label r := by
  have habundance := selected_abundance_lt_two_of_global_odd_identity
    all vertices label a hvertices hglobal
  exact selected_receiver_power_dvd_lt_twice_root_product
    vertices roots parent label cost external q T hroots hparent hlabel_positive
    hexternal_positive hlocal habundance hselected_dvd

end Erdos1052ForestTelescoping

#print axioms Erdos1052ForestTelescoping.forest_product_telescopes
#print axioms Erdos1052ForestTelescoping.forest_output_lt_twice_root_product
#print axioms Erdos1052ForestTelescoping.selected_receiver_power_lt_twice_root_product
#print axioms Erdos1052ForestTelescoping.selected_receiver_power_dvd_lt_twice_root_product
#print axioms Erdos1052ForestTelescoping.selected_abundance_lt_two_of_global_odd_identity
#print axioms Erdos1052ForestTelescoping.receiver_power_cut_of_global_odd_identity_and_forest
