import OMAReductions.R_Erdos1052_erdos_1052_R2_H2_R1_H2_R2
import BoundedForestTransfer
import OfficialBalance

/-! The exact existing cardinality reduction is equivalent to fixed-core finiteness. -/

open scoped BigOperators

namespace UnitaryBalance

/-- The uniform cardinality hypothesis alone suffices for the existing H2. -/
theorem official_cardinality_suffices :
    OMA.R_Erdos1052_erdos_1052_R2_H2_R1_H2_R2.H1 →
      OMA.R_Erdos1052_erdos_1052_R2_H2_R1.H2 := by
  intro h c hc hpow hcard hc9
  obtain ⟨M, hM⟩ := h c hc hpow hcard hc9
  obtain ⟨q, e, hq, hq2, he, hce⟩ := singlePrimePower hc hpow hcard
  apply (Erdos1052.finite_forest_exponents_of_card c M hc).subset
  intro a ha
  obtain ⟨ha5, S, hcard4, hsub, hS, hE⟩ := ha
  have hb : S.card ≤ M := hM a S ha5 hcard4 hsub hS hE
  refine ⟨by omega, S, hb, hS, ?_⟩
  rw [hce] at hE ⊢
  have raw := officialCoreIdentity hq hq2 (by omega) (by omega) hE
  simpa only [pow_succ', mul_assoc] using raw

/-- Once admissible exponents form a finite set, their allowed prime
intervals give a uniform bound on witness cardinalities. -/
theorem official_finiteness_gives_cardinality :
    OMA.R_Erdos1052_erdos_1052_R2_H2_R1.H2 →
      OMA.R_Erdos1052_erdos_1052_R2_H2_R1_H2_R2.H1 := by
  intro h c hc hpow hcard hc9
  obtain ⟨A, hA⟩ := (h c hc hpow hcard hc9).bddAbove
  refine ⟨(2^A+1)*(c+1), ?_⟩
  intro a S b u ha5 hcard4 hsub hS hE
  have haA : a ≤ A := by
    apply hA
    exact ⟨ha5, S, hcard4, hsub, hS, hE⟩
  have he : u = (2^a+1)*(c+1) :=
    Erdos1052.one_odd_prime_component_product (a := a) (by omega) hc hcard
  calc
    S.card ≤ (Finset.Icc 3 u).card := Finset.card_le_card hsub
    _ ≤ u := by rw [Nat.card_Icc]; omega
    _ = (2^a+1)*(c+1) := he
    _ ≤ (2^A+1)*(c+1) := Nat.mul_le_mul_right _ (Nat.add_le_add_right
      (Nat.pow_le_pow_right (by decide) haA) 1)

theorem official_cardinality_iff :
    OMA.R_Erdos1052_erdos_1052_R2_H2_R1_H2_R2.H1 ↔
      OMA.R_Erdos1052_erdos_1052_R2_H2_R1.H2 :=
  ⟨official_cardinality_suffices, official_finiteness_gives_cardinality⟩

end UnitaryBalance

#print axioms UnitaryBalance.official_cardinality_iff
