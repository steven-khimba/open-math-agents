import OMAReductions.R_Erdos1052_erdos_1052_R1
import Erdos1052ForestTelescoping

/-!
This adapter is an exact integration check against the genuine upstream
`Erdos1052.IsUnitaryPerfect` declaration and the genuine upstream R1 product
lemmas.  No Erdős 1052 definition is repeated here.

The upstream sources can be compiled narrowly without building all of Mathlib:
use a temporary `FormalConjecturesUtil` umbrella module that publicly imports
the small Mathlib surface used here plus
`FormalConjecturesUtil.Attributes.Basic`; compile the unmodified upstream
`FormalConjectures/ErdosProblems/1052.lean`, then the unmodified upstream R1
reduction, into the same temporary `LEAN_PATH`.

The upstream problem file contains unrelated admitted theorem declarations.
The `#print axioms` audit below verifies that none of the adapter theorems depends
on those declarations.
-/

open scoped BigOperators

namespace Erdos1052UpstreamGlobalIdentity

open OMA.R_Erdos1052_erdos_1052_R1

/-- An independent parity proof over the actual upstream definition. -/
theorem two_dvd_of_isUnitaryPerfect {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : 2 ∣ n := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hprod := prod_eq_two_mul h
  by_contra h2
  have hev : ∀ p ∈ n.primeFactors, 2 ∣ 1 + p ^ n.factorization p := by
    intro p hp
    have hpp := Nat.prime_of_mem_primeFactors hp
    have hp2 : p ≠ 2 := fun e ↦ h2 (e ▸ Nat.dvd_of_mem_primeFactors hp)
    have hpo : Odd p := hpp.odd_of_ne_two hp2
    have heven := (hpo.pow (n := n.factorization p)).add_one
    rw [add_comm]
    exact even_iff_two_dvd.mp heven
  have h2k : 2 ^ n.primeFactors.card ∣ 2 * n := by
    rw [← hprod, ← Finset.prod_const]
    exact Finset.prod_dvd_prod_of_dvd _ _ hev
  have hcard : n.primeFactors.card ≤ 1 := by
    by_contra hc
    have h4 : 2 ^ 2 ∣ 2 * n := (pow_dvd_pow 2 (by omega)).trans h2k
    norm_num at h4
    omega
  rcases Nat.lt_or_ge n.primeFactors.card 1 with hc | hc
  · have h0 : n.primeFactors = ∅ := Finset.card_eq_zero.mp (by omega)
    have hself := prod_primeFactors_pow_self hn0
    rw [h0, Finset.prod_empty] at hprod hself
    omega
  · obtain ⟨p, hp⟩ := Finset.card_eq_one.mp
      (by omega : n.primeFactors.card = 1)
    have hself := prod_primeFactors_pow_self hn0
    rw [hp, Finset.prod_singleton] at hprod hself
    have h1 : n = 1 := by omega
    rw [h1] at hp
    simp at hp

/-- The exact global odd-row identity over the actual upstream definition. -/
theorem global_odd_row_product_identity {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (2 ^ padicValNat 2 n + 1) *
        (∏ p ∈ n.primeFactors.erase 2, (p ^ n.factorization p + 1)) =
      2 ^ (padicValNat 2 n + 1) *
        ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hprod := prod_eq_two_mul h
  have hself := prod_primeFactors_pow_self hn0
  have h2 : 2 ∣ n := two_dvd_of_isUnitaryPerfect h
  have h2mem : 2 ∈ n.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_two, h2, hn0⟩
  have ha : n.factorization 2 = padicValNat 2 n :=
    Nat.factorization_def n Nat.prime_two
  rw [← Finset.mul_prod_erase _ _ h2mem] at hprod hself
  rw [← ha]
  calc
    (2 ^ n.factorization 2 + 1) *
        (∏ p ∈ n.primeFactors.erase 2, (p ^ n.factorization p + 1)) =
        2 * n := by simpa [add_comm] using hprod
    _ = 2 * (2 ^ n.factorization 2 *
        ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p) := by
      rw [hself]
    _ = 2 ^ (n.factorization 2 + 1) *
        ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p := by
      rw [pow_succ]
      ac_rfl

/-- The complete forest receiver cut over the actual upstream definition. -/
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
    simpa only [label] using global_odd_row_product_identity h
  apply Erdos1052ForestTelescoping.receiver_power_cut_of_global_odd_identity_and_forest
    (n.primeFactors.erase 2) vertices roots parent label cost external
    (padicValNat 2 n) q T hvertices hroots hparent hlabel_positive
    hexternal_positive
  · simpa only [label] using hlocal
  · exact hglobal
  · exact hselected_dvd

end Erdos1052UpstreamGlobalIdentity

#print axioms Erdos1052UpstreamGlobalIdentity.two_dvd_of_isUnitaryPerfect
#print axioms Erdos1052UpstreamGlobalIdentity.global_odd_row_product_identity
#print axioms Erdos1052UpstreamGlobalIdentity.receiver_power_cut_of_unitary_perfect
