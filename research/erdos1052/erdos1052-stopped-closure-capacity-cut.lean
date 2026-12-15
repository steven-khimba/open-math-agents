import Erdos1052ActualSimpleForest

/-!
# Exact stopped-closure capacity cuts

The logarithmic stopped-closure estimate

`log selected < cost + log capacity`

is formalised below in its stronger integer form

`selected < 2 ^ cost * capacity`.

The first theorem assumes an exact finite physical-cut identity. The second
derives that identity from the checked forest telescoping framework. These are
abstract finite-product theorems: they do **not** assert that an arbitrary
informally described stopped closure has been constructed inside a unitary
perfect number. Applying them to such a closure requires proofs of every
displayed incidence, local factorisation, input, and capacity hypothesis.

The final corollary is deliberately narrower. It applies to the canonical
binary-reachable simple forest already constructed in
`erdos1052-actual-simple-forest.lean`; that construction, and only that one, is
used as an actual unitary-perfect forest here.
-/

open scoped BigOperators

namespace Erdos1052StoppedClosureCapacityCut

/--
Exact finite-cut capacity inequality.

`input` is the complete exterior odd input, `output` the complete exterior odd
output, and `capacity` an honest receiving-capacity multiple of `output`.
`selected` may be any divisor of the exterior input. Nonemptiness makes the
retained vertices' abundance strictly greater than one, which is the sole
source of strictness.
-/
theorem finite_cut_capacity
    {ι : Type*} [DecidableEq ι]
    (vertices : Finset ι) (label : ι → ℕ)
    (cost input output selected capacity : ℕ)
    (hnonempty : vertices.Nonempty)
    (hlabel_positive : ∀ u ∈ vertices, 0 < label u)
    (hinput_positive : 0 < input)
    (hcapacity_positive : 0 < capacity)
    (hcut :
      input * ∏ u ∈ vertices, (label u + 1) =
        2 ^ cost * output * ∏ u ∈ vertices, label u)
    (hselected_dvd : selected ∣ input)
    (houtput_dvd : output ∣ capacity) :
    selected < 2 ^ cost * capacity := by
  have hlabel_product_positive : 0 < ∏ u ∈ vertices, label u :=
    Finset.prod_pos hlabel_positive
  have habundance_strict :
      (∏ u ∈ vertices, label u) <
        ∏ u ∈ vertices, (label u + 1) := by
    exact Finset.prod_lt_prod_of_nonempty
      (fun u hu ↦ hlabel_positive u hu)
      (fun u hu ↦ Nat.lt_succ_self (label u)) hnonempty
  have hscaled := (Nat.mul_lt_mul_left hinput_positive).mpr habundance_strict
  rw [hcut] at hscaled
  have hinput_lt : input < 2 ^ cost * output := by
    apply (Nat.mul_lt_mul_right hlabel_product_positive).mp
    simpa only [mul_assoc, mul_comm, mul_left_comm] using hscaled
  have hselected_le : selected ≤ input :=
    Nat.le_of_dvd hinput_positive hselected_dvd
  have houtput_le : output ≤ capacity :=
    Nat.le_of_dvd hcapacity_positive houtput_dvd
  exact hselected_le.trans_lt
    (hinput_lt.trans_le (Nat.mul_le_mul_left (2 ^ cost) houtput_le))

/--
Forest form of `finite_cut_capacity`.

The hypotheses describe a finite stopped forest exactly. Every non-root has a
parent in the retained set, every local successor is completely factorised
into dyadic cost, exterior output, and retained children, the selected funding
divides the full root input, and all exterior output fits into `capacity`.
Nothing here constructs those data from an informal reachability rule.
-/
theorem stopped_forest_capacity_cut
    {ι : Type*} [DecidableEq ι]
    (vertices roots : Finset ι) (parent : ι → ι)
    (label cost external : ι → ℕ) (selected capacity : ℕ)
    (hnonempty : vertices.Nonempty)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hlabel_positive : ∀ u ∈ vertices, 0 < label u)
    (hcapacity_positive : 0 < capacity)
    (hlocal : ∀ u ∈ vertices,
      label u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u, label v)
    (hselected_dvd : selected ∣ ∏ r ∈ roots, label r)
    (houtput_dvd : (∏ u ∈ vertices, external u) ∣ capacity) :
    selected < 2 ^ (∑ u ∈ vertices, cost u) * capacity := by
  have hroot_product_positive : 0 < ∏ r ∈ roots, label r :=
    Finset.prod_pos fun r hr ↦ hlabel_positive r (hroots hr)
  apply finite_cut_capacity vertices label
    (∑ u ∈ vertices, cost u)
    (∏ r ∈ roots, label r)
    (∏ u ∈ vertices, external u)
    selected capacity hnonempty hlabel_positive hroot_product_positive
    hcapacity_positive
  · exact Erdos1052ForestTelescoping.forest_product_telescopes
      vertices roots parent label cost external hroots hparent hlocal
  · exact hselected_dvd
  · exact houtput_dvd

/--
Capacity cut for the canonical binary-reachable simple forest of an actual
unitary perfect number. This does not claim that a different high-row stopped
closure is canonical or even closed; those applications remain conditional on
the explicit hypotheses of `stopped_forest_capacity_cut`.
-/
theorem actual_binary_forest_capacity_cut
    {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (selected capacity : ℕ)
    (hnonempty : (Erdos1052ActualSimpleForest.binaryVertices h).Nonempty)
    (hcapacity_positive : 0 < capacity)
    (hselected_dvd : selected ∣
      Erdos1052ActualSimpleForest.binaryRootProduct h)
    (houtput_dvd : Erdos1052ActualSimpleForest.binaryTransfer h ∣ capacity) :
    selected <
      2 ^ (∑ u ∈ Erdos1052ActualSimpleForest.binaryVertices h,
        Erdos1052ActualSimpleForest.simpleCost n u) * capacity := by
  open Erdos1052ActualSimpleForest in
    apply stopped_forest_capacity_cut
      (binaryVertices h) (binaryRoots h) (simpleSupplier h)
      (fun u ↦ u ^ n.factorization u) (simpleCost n) (simpleExternal h)
      selected capacity hnonempty (binaryRoots_subset_vertices h)
      (by
        intro v hv
        exact binarySupplier_mem_vertices_of_nonroot h hv)
      (by
        intro u hu
        have huSimple := binaryVertices_subset_simpleVertices h hu
        have huPrime : u.Prime := Nat.prime_of_mem_primeFactors
          (Finset.mem_of_mem_erase (Finset.mem_filter.mp huSimple).1)
        exact pow_pos huPrime.pos _)
      hcapacity_positive
      (by
        intro u hu
        exact binary_forest_local_factorization h hu)
      (by simpa only [binaryRootProduct] using hselected_dvd)
      (by simpa only [binaryTransfer] using houtput_dvd)

end Erdos1052StoppedClosureCapacityCut

#print axioms Erdos1052StoppedClosureCapacityCut.finite_cut_capacity
#print axioms Erdos1052StoppedClosureCapacityCut.stopped_forest_capacity_cut
#print axioms Erdos1052StoppedClosureCapacityCut.actual_binary_forest_capacity_cut
