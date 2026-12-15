import Erdos1052ActualSimpleForest

/-!
# Canonical terminals and ancestry levels in the actual simple-prime forest

This file constructs the graph-specific data required by
`Erdos1052BoundaryDepthCard.card_vertices_le_terminals_mul_depth` for the
canonical `simpleVertices` and `simpleSupplier` graph.

A terminal is a simple prime with no simple child. Starting at any simple
prime, strong induction on the prime label follows a child whenever one
exists. Children are strictly smaller by
`simple_prime_lt_supplier_of_nonroot`, so this process reaches a terminal.
The resulting witness records a terminal and a number of supplier iterations
which recover the original vertex.
-/

namespace Erdos1052ActualSimpleTerminalDepth

open Erdos1052ActualSimpleForest

/-- Actual simple vertices with no actual simple child. -/
noncomputable def simpleTerminals {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Finset ℕ := by
  classical
  exact (simpleVertices n).filter fun p ↦
    ∀ c ∈ simpleVertices n, simpleSupplier h c ≠ p

theorem simpleTerminals_subset_vertices {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    simpleTerminals h ⊆ simpleVertices n := by
  classical
  exact Finset.filter_subset _ _

/-- Every actual simple vertex has a terminal descendant. Iterating the
canonical supplier map from that terminal recovers the original vertex. -/
theorem exists_terminal_descendant_and_level {n p : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ simpleVertices n) :
    ∃ t ∈ simpleTerminals h, ∃ k : ℕ,
      ((simpleSupplier h)^[k]) t = p := by
  classical
  induction p using Nat.strong_induction_on with
  | h p ih =>
      by_cases hterminal :
          ∀ c ∈ simpleVertices n, simpleSupplier h c ≠ p
      · exact ⟨p, Finset.mem_filter.mpr ⟨hp, hterminal⟩, 0, rfl⟩
      · push Not at hterminal
        obtain ⟨c, hc, hparent⟩ := hterminal
        have hc_not_root : c ∉ simpleRoots h := by
          intro hcroot
          have hsupplier_outside : simpleSupplier h c ∉ simpleVertices n :=
            (Finset.mem_filter.mp hcroot).2
          exact hsupplier_outside (hparent ▸ hp)
        have hc_nonroot : c ∈ simpleVertices n \ simpleRoots h :=
          Finset.mem_sdiff.mpr ⟨hc, hc_not_root⟩
        have hcp : c < p := by
          have := simple_prime_lt_supplier_of_nonroot h hc_nonroot
          simpa [hparent] using this
        obtain ⟨t, ht, k, hrecover⟩ := ih c hcp hc
        refine ⟨t, ht, k + 1, ?_⟩
        rw [Function.iterate_succ_apply', hrecover, hparent]

/-- A total terminal/level pair. Away from the actual simple vertices it is
set to `(p,0)`; all theorems below use it only on `simpleVertices`. -/
noncomputable def simpleTerminalData {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (p : ℕ) : ℕ × ℕ := by
  classical
  exact if hp : p ∈ simpleVertices n then
    let witness := exists_terminal_descendant_and_level h hp
    let t := Classical.choose witness
    let ht := Classical.choose_spec witness
    let k := Classical.choose ht.2
    (t, k)
  else (p, 0)

theorem simpleTerminalData_terminal_mem {n p : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ simpleVertices n) :
    (simpleTerminalData h p).1 ∈ simpleTerminals h := by
  classical
  rw [simpleTerminalData, dif_pos hp]
  dsimp only
  exact (Classical.choose_spec
    (exists_terminal_descendant_and_level h hp)).1

theorem simpleTerminalData_recover {n p : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ simpleVertices n) :
    ((simpleSupplier h)^[(simpleTerminalData h p).2])
      (simpleTerminalData h p).1 = p := by
  classical
  rw [simpleTerminalData, dif_pos hp]
  dsimp only
  exact Classical.choose_spec
    (Classical.choose_spec
      (exists_terminal_descendant_and_level h hp)).2

/-- Concrete cardinality bridge for the canonical simple-prime forest. A
uniform strict upper bound `d` on the selected ancestry levels gives
`|simpleVertices| ≤ |simpleTerminals| d`. -/
theorem simpleVertices_card_le_terminals_mul_depth {n d : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (level_lt : ∀ p ∈ simpleVertices n,
      (simpleTerminalData h p).2 < d) :
    (simpleVertices n).card ≤ (simpleTerminals h).card * d := by
  classical
  calc
    (simpleVertices n).card ≤
        ((simpleTerminals h).product (Finset.range d)).card := by
      apply Finset.card_le_card_of_injOn (simpleTerminalData h)
      · intro p hp
        exact Finset.mem_product.mpr
          ⟨simpleTerminalData_terminal_mem h hp,
            Finset.mem_range.mpr (level_lt p hp)⟩
      · intro p hp q hq hpq
        have hterminal :
            (simpleTerminalData h p).1 = (simpleTerminalData h q).1 :=
          congrArg Prod.fst hpq
        have hlevel :
            (simpleTerminalData h p).2 = (simpleTerminalData h q).2 :=
          congrArg Prod.snd hpq
        calc
          p = ((simpleSupplier h)^[(simpleTerminalData h p).2])
                (simpleTerminalData h p).1 :=
              (simpleTerminalData_recover h hp).symm
          _ = ((simpleSupplier h)^[(simpleTerminalData h q).2])
                (simpleTerminalData h q).1 := by rw [hterminal, hlevel]
          _ = q := simpleTerminalData_recover h hq
    _ = (simpleTerminals h).card * d := by simp

#print axioms Erdos1052ActualSimpleTerminalDepth.exists_terminal_descendant_and_level
#print axioms Erdos1052ActualSimpleTerminalDepth.simpleTerminalData_terminal_mem
#print axioms Erdos1052ActualSimpleTerminalDepth.simpleTerminalData_recover
#print axioms Erdos1052ActualSimpleTerminalDepth.simpleVertices_card_le_terminals_mul_depth

end Erdos1052ActualSimpleTerminalDepth
