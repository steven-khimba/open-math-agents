import Erdos1052UnitaryGlobalIdentity
import Erdos1052ForestTelescoping

/-!
This bridge is checked against two small, temporary research-module oleans:
`erdos1052-unitary-global-identity.lean` and
`erdos1052-forest-telescoping.lean`.  It does not require a repository-wide
build.  Compile those files with the research directory as Lean's `-R` root,
naming the outputs `Erdos1052UnitaryGlobalIdentity.olean` and
`Erdos1052ForestTelescoping.olean` in one temporary directory; prepend that
directory to the `lake env` `LEAN_PATH` when checking this file.

The global-identity module repeats the two upstream Erdős 1052 definitions
verbatim. Separately, `check-upstream-global-identity-adapter.sh` checks this
unchanged bridge against the actual upstream definitions using narrowly
compiled upstream modules and a compatibility module.
-/

open scoped BigOperators

namespace Erdos1052UnitaryForestBridge

/--
An actual unitary perfect number supplies the global odd-row balance needed by
the abstract forest receiver cut.

The forest vertices index actual odd prime-power rows of `n` by their prime
bases. Apart from membership in the odd support, the explicit hypotheses are
the forest construction data (roots and unique-parent incidence), the local
successor factorisations, and the selected receiver divisibility.  Positivity
of row labels follows from primality, while positivity of every external factor
follows from its local factorisation.
-/
theorem receiver_power_cut_of_unitary_perfect
    {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (vertices roots : Finset ℕ) (parent : ℕ → ℕ)
    (cost external : ℕ → ℕ) (q T : ℕ)
    (hvertices : vertices ⊆ n.primeFactors.erase 2)
    (hroots : roots ⊆ vertices)
    (hparent : ∀ v ∈ vertices \ roots, parent v ∈ vertices)
    (hlocal : ∀ u ∈ vertices,
      u ^ n.factorization u + 1 =
        2 ^ cost u * external u *
          ∏ v ∈ vertices \ roots with parent v = u,
            v ^ n.factorization v)
    (hselected_dvd : q ^ T ∣ ∏ u ∈ vertices, external u) :
    2 ^ (∑ u ∈ vertices, cost u) * q ^ T <
      2 * ∏ r ∈ roots, r ^ n.factorization r := by
  let label : ℕ → ℕ := fun p ↦ p ^ n.factorization p
  have hlabel_positive : ∀ u ∈ vertices, 0 < label u := by
    intro u hu
    have huPrime : u.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase (hvertices hu))
    exact pow_pos huPrime.pos _
  have hexternal_positive : ∀ u ∈ vertices, 0 < external u := by
    intro u hu
    have hloc := hlocal u hu
    by_contra hnot
    have hz : external u = 0 := Nat.eq_zero_of_not_pos hnot
    simp only [hz, mul_zero, zero_mul] at hloc
    omega
  have hglobal :
      (2 ^ padicValNat 2 n + 1) *
          (∏ u ∈ n.primeFactors.erase 2, (label u + 1)) =
        2 ^ (padicValNat 2 n + 1) *
          ∏ u ∈ n.primeFactors.erase 2, label u := by
    simpa only [label] using
      Erdos1052.GlobalOddIdentity.global_odd_row_product_identity h
  apply Erdos1052ForestTelescoping.receiver_power_cut_of_global_odd_identity_and_forest
    (n.primeFactors.erase 2) vertices roots parent label cost external
    (padicValNat 2 n) q T hvertices hroots hparent hlabel_positive
    hexternal_positive
  · simpa only [label] using hlocal
  · exact hglobal
  · exact hselected_dvd

end Erdos1052UnitaryForestBridge

#print axioms Erdos1052UnitaryForestBridge.receiver_power_cut_of_unitary_perfect
