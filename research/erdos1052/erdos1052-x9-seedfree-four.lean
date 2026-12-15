import Erdos1052X9RepeatedAncestry
import Erdos1052GrahamSquarefree

/-!
# The seed-free threshold-nine consequence

This file connects the checked threshold-nine complement classification to
Graham's checked classification of unitary perfect numbers with squarefree
odd part.  It also isolates the remaining `3^2 * 5` replacement branch.
-/

namespace Erdos1052ActualStoppedClosure

open Erdos1052ActualSimpleForest

theorem odd_vertex_simple_of_no_high_seed_of_remaining_empty {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hremaining : remainingVertices h 9 = ∅)
    (hqOdd : q ∈ oddVertices n) :
    n.factorization q = 1 := by
  have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
    (Finset.mem_of_mem_erase hqOdd)
  have hqPos : 1 ≤ n.factorization q :=
    hqPrime.factorization_pos_of_dvd h.2.ne'
      (Nat.dvd_of_mem_primeFactors (Finset.mem_of_mem_erase hqOdd))
  by_contra hqNotOne
  have hqRepeated : 2 ≤ n.factorization q := by omega
  have hboundary := repeated_is_three_squared_of_no_high_transfer_seed
    h hseeds hqOdd hqRepeated
  rcases hboundary with ⟨rfl, hqExp⟩
  have hqLow : 3 ∈ lowRepeatedVertices n 9 := by
    apply Finset.mem_filter.mpr
    constructor
    · exact Finset.mem_filter.mpr ⟨hqOdd, hqRepeated⟩
    · simp [rowLabel, hqExp]
  have hqRemaining := lowRepeatedVertices_subset_remaining h 9 hqLow
  rw [hremaining] at hqRemaining
  simp at hqRemaining

theorem oddPart_squarefree_of_no_high_seed_of_remaining_empty {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hremaining : remainingVertices h 9 = ∅) :
    Squarefree (n / 2 ^ padicValNat 2 n) := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hfac : n.factorization 2 = padicValNat 2 n :=
    Nat.factorization_def n Nat.prime_two
  rw [← hfac]
  let s := n / 2 ^ n.factorization 2
  have hsOdd : ¬ 2 ∣ s := Nat.not_dvd_ordCompl Nat.prime_two hn0
  have hs0 : s ≠ 0 := by
    intro hs
    apply hsOdd
    rw [hs]
    exact dvd_zero 2
  apply (Nat.squarefree_iff_factorization_le_one hs0).2
  intro p
  by_cases hp : p.Prime
  · by_cases hpDvd : p ∣ s
    · have hpNeTwo : p ≠ 2 := by
        intro hpTwo
        exact hsOdd (hpTwo ▸ hpDvd)
      have htwoPartDvd : 2 ^ n.factorization 2 ∣ n :=
        Nat.ordProj_dvd n 2
      have hsDvdN : s ∣ n := Nat.div_dvd_of_dvd htwoPartDvd
      have hpDvdN : p ∣ n := hpDvd.trans hsDvdN
      have hpOdd : p ∈ oddVertices n := by
        apply Finset.mem_erase.mpr
        exact ⟨hpNeTwo, Nat.mem_primeFactors.mpr ⟨hp, hpDvdN, hn0⟩⟩
      have hpOne := odd_vertex_simple_of_no_high_seed_of_remaining_empty
        h hseeds hremaining hpOdd
      change (n / 2 ^ n.factorization 2).factorization p ≤ 1
      rw [Nat.factorization_div]
      · simp [Finsupp.tsub_apply, hpOne]
      · exact htwoPartDvd
    · rw [Nat.factorization_eq_zero_of_not_dvd hpDvd]
      omega
  · rw [Nat.factorization_eq_zero_of_not_prime s hp]
    omega

theorem graham_classification_of_no_high_seed_of_remaining_empty {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hremaining : remainingVertices h 9 = ∅) :
    n = 6 ∨ n = 60 ∨ n = 87360 := by
  exact graham_H1 n h
    (oddPart_squarefree_of_no_high_seed_of_remaining_empty
      h hseeds hremaining)

theorem remaining_empty_or_three_squared_five_of_no_high_seed {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅) :
    remainingVertices h 9 = ∅ ∨
      (n.factorization 3 = 2 ∧ n.factorization 5 = 1 ∧
        remainingVertices h 9 = {3, 5}) := by
  have hstopped := stoppedVertices_eq_empty_of_highTransferSeeds_eq_empty
    h 9 hseeds
  rcases x9_remaining_complement_classification h with
      hempty | hpair | hrepeated
  · exact Or.inl hempty
  · exact Or.inr ⟨hpair.1, hpair.2.1, hpair.2.2.1⟩
  · have hfiveStopped := hrepeated.2.2.1
    rw [hstopped] at hfiveStopped
    simp at hfiveStopped

theorem odd_vertex_simple_unless_three_of_no_high_seed {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hqOdd : q ∈ oddVertices n)
    (hqNeThree : q ≠ 3) :
    n.factorization q = 1 := by
  have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
    (Finset.mem_of_mem_erase hqOdd)
  have hqPos : 1 ≤ n.factorization q :=
    hqPrime.factorization_pos_of_dvd h.2.ne'
      (Nat.dvd_of_mem_primeFactors (Finset.mem_of_mem_erase hqOdd))
  by_contra hqNotOne
  have hqRepeated : 2 ≤ n.factorization q := by omega
  have hqStopped := repeated_ne_three_mem_stopped_nine
    h hqOdd hqRepeated hqNeThree
  rw [stoppedVertices_eq_empty_of_highTransferSeeds_eq_empty h 9 hseeds]
    at hqStopped
  simp at hqStopped

theorem replacement_oddPart_squarefree_of_no_high_seed {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hthree : n.factorization 3 = 2)
    (hfive : n.factorization 5 = 1) :
    Squarefree ((n / 15) / 2 ^ padicValNat 2 (n / 15)) := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hthreePow : 3 ^ 2 ∣ n := by
    rw [← hthree]
    exact Nat.ordProj_dvd n 3
  have hthreeDvd : 3 ∣ n := (by norm_num : 3 ∣ 3 ^ 2).trans hthreePow
  have hfivePow : 5 ^ 1 ∣ n := by
    rw [← hfive]
    exact Nat.ordProj_dvd n 5
  have hfiveDvd : 5 ∣ n := by simpa using hfivePow
  have hfifteenDvd : 15 ∣ n := by
    simpa using (Nat.Coprime.mul_dvd_of_dvd_of_dvd
      (by norm_num : Nat.Coprime 3 5) hthreeDvd hfiveDvd)
  let m := n / 15
  have hm0 : m ≠ 0 := by
    exact (Nat.div_pos (Nat.le_of_dvd h.2 hfifteenDvd) (by norm_num)).ne'
  have hmFac : m.factorization 2 = padicValNat 2 m :=
    Nat.factorization_def m Nat.prime_two
  rw [← hmFac]
  let s := m / 2 ^ m.factorization 2
  have hsOdd : ¬ 2 ∣ s := Nat.not_dvd_ordCompl Nat.prime_two hm0
  have hs0 : s ≠ 0 := by
    intro hs
    apply hsOdd
    rw [hs]
    exact dvd_zero 2
  apply (Nat.squarefree_iff_factorization_le_one hs0).2
  intro p
  by_cases hp : p.Prime
  · by_cases hpDvd : p ∣ s
    · have hpNeTwo : p ≠ 2 := by
        intro hpTwo
        exact hsOdd (hpTwo ▸ hpDvd)
      have htwoPartDvd : 2 ^ m.factorization 2 ∣ m :=
        Nat.ordProj_dvd m 2
      have hsDvdM : s ∣ m := Nat.div_dvd_of_dvd htwoPartDvd
      have hmDvdN : m ∣ n := Nat.div_dvd_of_dvd hfifteenDvd
      have hpDvdN : p ∣ n := hpDvd.trans (hsDvdM.trans hmDvdN)
      have hpOdd : p ∈ oddVertices n := by
        apply Finset.mem_erase.mpr
        exact ⟨hpNeTwo, Nat.mem_primeFactors.mpr ⟨hp, hpDvdN, hn0⟩⟩
      change (m / 2 ^ m.factorization 2).factorization p ≤ 1
      rw [Nat.factorization_div htwoPartDvd]
      simp only [Finsupp.tsub_apply]
      have hmFactorization : m.factorization p =
          n.factorization p - (15 : ℕ).factorization p := by
        dsimp [m]
        rw [Nat.factorization_div hfifteenDvd, Finsupp.tsub_apply]
      rw [hmFactorization]
      by_cases hpThree : p = 3
      · subst p
        have h15three : (15 : ℕ).factorization 3 = 1 := by
          change (3 * 5).factorization 3 = 1
          rw [Nat.factorization_mul (by norm_num) (by norm_num),
            Finsupp.add_apply, Nat.prime_three.factorization_self,
            Nat.factorization_eq_zero_of_not_dvd (by norm_num)]
        rw [hthree, h15three,
          Nat.Prime.factorization_pow Nat.prime_two]
        simp
      · have hpOne := odd_vertex_simple_unless_three_of_no_high_seed
          h hseeds hpOdd hpThree
        rw [hpOne]
        omega
    · rw [Nat.factorization_eq_zero_of_not_dvd hpDvd]
      omega
  · rw [Nat.factorization_eq_zero_of_not_prime s hp]
    omega

theorem isUnitaryPerfect_of_prod_eq_two_mul {m : ℕ}
    (hm : 0 < m)
    (hprod : ∏ p ∈ m.primeFactors,
      (1 + p ^ m.factorization p) = 2 * m) :
    Erdos1052.IsUnitaryPerfect m := by
  refine ⟨?_, hm⟩
  have hsum := Graham1052.sum_udiv_eq_prod hm.ne'
  have herase := Graham1052.sum_udiv_eq_sum_proper_add hm.ne'
  rw [hprod] at hsum
  omega

theorem replacement_is_unitaryPerfect {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : n.factorization 3 = 2)
    (hfive : n.factorization 5 = 1) :
    Erdos1052.IsUnitaryPerfect (n / 15) := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hthreePow : 3 ^ 2 ∣ n := by
    rw [← hthree]
    exact Nat.ordProj_dvd n 3
  have hthreeDvd : 3 ∣ n := (by norm_num : 3 ∣ 3 ^ 2).trans hthreePow
  have hfivePow : 5 ^ 1 ∣ n := by
    rw [← hfive]
    exact Nat.ordProj_dvd n 5
  have hfiveDvd : 5 ∣ n := by simpa using hfivePow
  have hfifteenDvd : 15 ∣ n := by
    simpa using (Nat.Coprime.mul_dvd_of_dvd_of_dvd
      (by norm_num : Nat.Coprime 3 5) hthreeDvd hfiveDvd)
  let m := n / 15
  have hmPos : 0 < m :=
    Nat.div_pos (Nat.le_of_dvd h.2 hfifteenDvd) (by norm_num)
  have hm0 : m ≠ 0 := hmPos.ne'
  have hmul : 15 * m = n := by
    dsimp [m]
    exact Nat.mul_div_cancel' hfifteenDvd
  have h15three : (15 : ℕ).factorization 3 = 1 := by
    change (3 * 5).factorization 3 = 1
    rw [Nat.factorization_mul (by norm_num) (by norm_num),
      Finsupp.add_apply, Nat.prime_three.factorization_self,
      Nat.factorization_eq_zero_of_not_dvd (by norm_num)]
  have h15five : (15 : ℕ).factorization 5 = 1 := by
    change (3 * 5).factorization 5 = 1
    rw [Nat.factorization_mul (by norm_num) (by norm_num),
      Finsupp.add_apply, Nat.factorization_eq_zero_of_not_dvd (by norm_num),
      Nat.prime_five.factorization_self, zero_add]
  have hmFactorization (p : ℕ) :
      m.factorization p = n.factorization p - (15 : ℕ).factorization p := by
    dsimp [m]
    rw [Nat.factorization_div hfifteenDvd, Finsupp.tsub_apply]
  have hmThree : m.factorization 3 = 1 := by
    rw [hmFactorization, hthree, h15three]
  have hmFive : m.factorization 5 = 0 := by
    rw [hmFactorization, hfive, h15five]
  have hthreeMem : 3 ∈ m.primeFactors := by
    rw [← Nat.support_factorization, Finsupp.mem_support_iff]
    omega
  have hfiveNotMem : 5 ∉ m.primeFactors := by
    rw [← Nat.support_factorization, Finsupp.mem_support_iff]
    exact not_ne_iff.mpr hmFive
  have h15PrimeFactors : (15 : ℕ).primeFactors = {3, 5} := by
    change (3 * 5).primeFactors = {3, 5}
    rw [Nat.primeFactors_mul (by norm_num) (by norm_num),
      Nat.prime_three.primeFactors, Nat.prime_five.primeFactors]
    ext p
    simp
  have hnPrimeFactors : n.primeFactors = insert 5 m.primeFactors := by
    rw [← hmul, Nat.primeFactors_mul (by norm_num) hm0,
      h15PrimeFactors]
    ext p
    simp [hthreeMem]
  have hfactorEq : ∀ p ∈ m.primeFactors.erase 3,
      n.factorization p = m.factorization p := by
    intro p hp
    have hpM : p ∈ m.primeFactors := Finset.mem_of_mem_erase hp
    have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors hpM
    have hpNeThree : p ≠ 3 := Finset.ne_of_mem_erase hp
    have hpNeFive : p ≠ 5 := by
      intro hpFive
      exact hfiveNotMem (hpFive ▸ hpM)
    have hpNotDvd15 : ¬ p ∣ 15 := by
      intro hpDvd
      have hpCases : p ∣ 3 ∨ p ∣ 5 := by
        apply hpPrime.dvd_mul.mp
        simpa using hpDvd
      rcases hpCases with hp3 | hp5
      · exact hpNeThree (Nat.dvd_prime Nat.prime_three |>.mp hp3 |>.resolve_left hpPrime.ne_one)
      · exact hpNeFive (Nat.dvd_prime Nat.prime_five |>.mp hp5 |>.resolve_left hpPrime.ne_one)
    have h15zero : (15 : ℕ).factorization p = 0 :=
      Nat.factorization_eq_zero_of_not_dvd hpNotDvd15
    rw [hmFactorization, h15zero, Nat.sub_zero]
  have hrestEq :
      ∏ p ∈ m.primeFactors.erase 3, (1 + p ^ n.factorization p) =
        ∏ p ∈ m.primeFactors.erase 3, (1 + p ^ m.factorization p) := by
    apply Finset.prod_congr rfl
    intro p hp
    rw [hfactorEq p hp]
  have hprodN := Graham1052.prod_eq_two_mul h
  rw [hnPrimeFactors, Finset.prod_insert hfiveNotMem,
    ← Finset.mul_prod_erase m.primeFactors
      (fun p ↦ 1 + p ^ n.factorization p) hthreeMem,
    hfive, hthree, hrestEq, ← hmul] at hprodN
  norm_num at hprodN
  change Erdos1052.IsUnitaryPerfect m
  apply isUnitaryPerfect_of_prod_eq_two_mul hmPos
  rw [← Finset.mul_prod_erase m.primeFactors
    (fun p ↦ 1 + p ^ m.factorization p) hthreeMem, hmThree]
  norm_num
  nlinarith

theorem replacement_branch_is_ninety {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : n.factorization 3 = 2)
    (hfive : n.factorization 5 = 1)
    (hreplacement : Erdos1052.IsUnitaryPerfect (n / 15))
    (hreplacementSquarefree :
      Squarefree ((n / 15) / 2 ^ padicValNat 2 (n / 15))) :
    n = 90 := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hthreePow : 3 ^ 2 ∣ n := by
    rw [← hthree]
    exact Nat.ordProj_dvd n 3
  have hthreeDvd : 3 ∣ n := (by norm_num : 3 ∣ 3 ^ 2).trans hthreePow
  have hfivePow : 5 ^ 1 ∣ n := by
    rw [← hfive]
    exact Nat.ordProj_dvd n 5
  have hfiveDvd : 5 ∣ n := by simpa using hfivePow
  have hfifteenDvd : 15 ∣ n := by
    simpa using (Nat.Coprime.mul_dvd_of_dvd_of_dvd
      (by norm_num : Nat.Coprime 3 5) hthreeDvd hfiveDvd)
  have hmul : 15 * (n / 15) = n := Nat.mul_div_cancel' hfifteenDvd
  rcases graham_H1 (n / 15) hreplacement hreplacementSquarefree with
      hsix | hsixty | hwall
  · omega
  · have htwentyFive : 5 ^ 2 ∣ n := by
      rw [← hmul, hsixty]
      norm_num
    have := (Nat.prime_five.pow_dvd_iff_le_factorization hn0).1 htwentyFive
    omega
  · have htwentyFive : 5 ^ 2 ∣ n := by
      rw [← hmul, hwall]
      norm_num
    have := (Nat.prime_five.pow_dvd_iff_le_factorization hn0).1 htwentyFive
    omega

theorem replacement_branch_is_ninety_of_no_high_seed {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅)
    (hthree : n.factorization 3 = 2)
    (hfive : n.factorization 5 = 1)
    (hreplacement : Erdos1052.IsUnitaryPerfect (n / 15)) :
    n = 90 := by
  exact replacement_branch_is_ninety h hthree hfive hreplacement
    (replacement_oddPart_squarefree_of_no_high_seed
      h hseeds hthree hfive)

theorem seedfree_four_example_classification {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hseeds : highTransferSeeds h 9 = ∅) :
    n = 6 ∨ n = 60 ∨ n = 90 ∨ n = 87360 := by
  rcases remaining_empty_or_three_squared_five_of_no_high_seed h hseeds with
      hremaining | hpair
  · rcases graham_classification_of_no_high_seed_of_remaining_empty
      h hseeds hremaining with hsix | hsixty | hwall
    · exact Or.inl hsix
    · exact Or.inr (Or.inl hsixty)
    · exact Or.inr (Or.inr (Or.inr hwall))
  · have hninety := replacement_branch_is_ninety_of_no_high_seed
      h hseeds hpair.1 hpair.2.1
      (replacement_is_unitaryPerfect h hpair.1 hpair.2.1)
    exact Or.inr (Or.inr (Or.inl hninety))

end Erdos1052ActualStoppedClosure

#print axioms Erdos1052ActualStoppedClosure.odd_vertex_simple_of_no_high_seed_of_remaining_empty
#print axioms Erdos1052ActualStoppedClosure.oddPart_squarefree_of_no_high_seed_of_remaining_empty
#print axioms Erdos1052ActualStoppedClosure.graham_classification_of_no_high_seed_of_remaining_empty
#print axioms Erdos1052ActualStoppedClosure.remaining_empty_or_three_squared_five_of_no_high_seed
#print axioms Erdos1052ActualStoppedClosure.odd_vertex_simple_unless_three_of_no_high_seed
#print axioms Erdos1052ActualStoppedClosure.replacement_oddPart_squarefree_of_no_high_seed
#print axioms Erdos1052ActualStoppedClosure.isUnitaryPerfect_of_prod_eq_two_mul
#print axioms Erdos1052ActualStoppedClosure.replacement_is_unitaryPerfect
#print axioms Erdos1052ActualStoppedClosure.replacement_branch_is_ninety
#print axioms Erdos1052ActualStoppedClosure.replacement_branch_is_ninety_of_no_high_seed
#print axioms Erdos1052ActualStoppedClosure.seedfree_four_example_classification
