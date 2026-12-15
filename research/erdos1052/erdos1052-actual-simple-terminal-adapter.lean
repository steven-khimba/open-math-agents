import Erdos1052ActualSimpleTerminalDepth

/-!
# Adapter from canonical supplier terminals to divisibility terminals

The boundary proof found through the LTS Wiki uses simple terminals defined by
the absence of a simple prime divisor of `p+1`.  The canonical local forest
uses the unique supplier function.  This file proves that the two notions are
identical for an actual unitary perfect number and derives the concrete prime
support bound needed by the boundary-depth composition theorem.
-/

namespace Erdos1052ActualSimpleTerminalAdapter

open Erdos1052ActualSimpleForest
open Erdos1052ActualSimpleTerminalDepth

/-- Simple vertices with no simple divisor child. This is the terminal set
used in the `CoreBoundary` proof. -/
def divisibilityTerminals (n : ℕ) : Finset ℕ :=
  (simpleVertices n).filter fun p ↦
    ∀ c ∈ simpleVertices n, ¬c ∣ p + 1

/-- Odd prime rows which are not simple. For prime divisors, this is
equivalent to exponent at least two. -/
def repeatedVertices (n : ℕ) : Finset ℕ :=
  (n.primeFactors.erase 2).filter fun p ↦ n.factorization p ≠ 1

/-- On actual simple vertices, canonical supply by `p` is exactly divisibility
of `p+1`. -/
theorem simpleSupplier_eq_iff_dvd_add_one {n c p : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hc : c ∈ simpleVertices n) (hp : p ∈ simpleVertices n) :
    simpleSupplier h c = p ↔ c ∣ p + 1 := by
  have hcodd : c ∈ n.primeFactors.erase 2 :=
    (Finset.mem_filter.mp hc).1
  have hcsimple : n.factorization c = 1 :=
    (Finset.mem_filter.mp hc).2
  have hpodd : p ∈ n.primeFactors.erase 2 :=
    (Finset.mem_filter.mp hp).1
  have hpsimple : n.factorization p = 1 :=
    (Finset.mem_filter.mp hp).2
  constructor
  · intro hsupplier
    have hdvd := (simpleSupplier_spec h hcodd hcsimple).2.1
    rw [hsupplier, hpsimple, pow_one, add_comm] at hdvd
    exact hdvd
  · intro hdvd
    have hp_mem : p ∈ n.primeFactors := Finset.mem_of_mem_erase hpodd
    have hrow_dvd : c ∣ 1 + p ^ n.factorization p := by
      simpa [hpsimple, pow_one, add_comm] using hdvd
    have hcPrime : c.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase hcodd)
    have hrow_ne : 1 + p ^ n.factorization p ≠ 0 := by positivity
    have hp_val_ne :
        (1 + p ^ n.factorization p).factorization c ≠ 0 := by
      have hpos := (hcPrime.dvd_iff_one_le_factorization hrow_ne).mp hrow_dvd
      omega
    have htotal := simple_odd_prime_total_supplier_valuation h hcodd hcsimple
    have htotal_le :
        ∑ r ∈ n.primeFactors,
          (1 + r ^ n.factorization r).factorization c ≤ 1 := by
      omega
    have hp_val :
        (1 + p ^ n.factorization p).factorization c = 1 :=
      ((Finset.sum_le_one_iff.mp htotal_le)
        p p hp_mem hp_mem hp_val_ne hp_val_ne).2
    obtain ⟨supplier, hsupplier, unique⟩ :=
      simple_odd_prime_has_unique_supplier h hcodd hcsimple
    have hchosen := simpleSupplier_spec h hcodd hcsimple
    have chosen_eq : simpleSupplier h c = supplier := unique _ hchosen
    have p_eq : p = supplier := unique _ ⟨hp_mem, hrow_dvd, hp_val⟩
    exact chosen_eq.trans p_eq.symm

/-- The supplier-terminal and divisibility-terminal Finsets coincide. -/
theorem simpleTerminals_eq_divisibilityTerminals {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    simpleTerminals h = divisibilityTerminals n := by
  classical
  ext p
  simp only [simpleTerminals, divisibilityTerminals, Finset.mem_filter]
  constructor
  · rintro ⟨hp, hterminal⟩
    refine ⟨hp, fun c hc hdvd ↦ ?_⟩
    exact hterminal c hc ((simpleSupplier_eq_iff_dvd_add_one h hc hp).mpr hdvd)
  · rintro ⟨hp, hterminal⟩
    refine ⟨hp, fun c hc hsupplier ↦ ?_⟩
    exact hterminal c hc
      ((simpleSupplier_eq_iff_dvd_add_one h hc hp).mp hsupplier)

/-- Every prime divisor is either `2`, a repeated odd vertex, or a simple odd
vertex. This is the exact support decomposition interface required by the
abstract composition theorem. -/
theorem primeFactors_card_le_repeated_add_simple {n : ℕ} :
    n.primeFactors.card ≤
      1 + (repeatedVertices n).card + (simpleVertices n).card := by
  have hsubset : n.primeFactors ⊆
      insert 2 (repeatedVertices n ∪ simpleVertices n) := by
    intro p hp
    by_cases hp2 : p = 2
    · exact Finset.mem_insert.mpr (Or.inl hp2)
    · have hpodd : p ∈ n.primeFactors.erase 2 :=
        Finset.mem_erase.mpr ⟨hp2, hp⟩
      by_cases hsimple : n.factorization p = 1
      · exact Finset.mem_insert.mpr (Or.inr (Finset.mem_union_right _
          (Finset.mem_filter.mpr ⟨hpodd, hsimple⟩)))
      · exact Finset.mem_insert.mpr (Or.inr (Finset.mem_union_left _
          (Finset.mem_filter.mpr ⟨hpodd, hsimple⟩)))
  calc
    n.primeFactors.card ≤
        (insert 2 (repeatedVertices n ∪ simpleVertices n)).card :=
      Finset.card_le_card hsubset
    _ ≤ 1 + (repeatedVertices n ∪ simpleVertices n).card :=
      by simpa [Nat.add_comm] using
        (Finset.card_insert_le 2 (repeatedVertices n ∪ simpleVertices n))
    _ ≤ 1 + ((repeatedVertices n).card + (simpleVertices n).card) :=
      Nat.add_le_add_left (Finset.card_union_le _ _) 1
    _ = 1 + (repeatedVertices n).card + (simpleVertices n).card := by omega

/-- Fully concrete support bound in terms of repeated odd rows, actual simple
terminals, and a bound on the selected canonical ancestry levels. -/
theorem primeFactors_card_le_boundary_depth {n d : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (level_lt : ∀ p ∈ simpleVertices n,
      (simpleTerminalData h p).2 < d) :
    n.primeFactors.card ≤
      1 + (repeatedVertices n).card +
        (divisibilityTerminals n).card * d := by
  have hsupport := primeFactors_card_le_repeated_add_simple (n := n)
  have hforest := simpleVertices_card_le_terminals_mul_depth h level_lt
  rw [simpleTerminals_eq_divisibilityTerminals h] at hforest
  exact hsupport.trans
    (Nat.add_le_add_left hforest (1 + (repeatedVertices n).card))

#print axioms Erdos1052ActualSimpleTerminalAdapter.simpleSupplier_eq_iff_dvd_add_one
#print axioms Erdos1052ActualSimpleTerminalAdapter.simpleTerminals_eq_divisibilityTerminals
#print axioms Erdos1052ActualSimpleTerminalAdapter.primeFactors_card_le_repeated_add_simple
#print axioms Erdos1052ActualSimpleTerminalAdapter.primeFactors_card_le_boundary_depth

end Erdos1052ActualSimpleTerminalAdapter
