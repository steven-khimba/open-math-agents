import Erdos1052WikiBoundedPrimeComponentsValidation
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

/-!
# A finite boundary-depth bridge for Erdős 1052

This file kernel-checks the combinatorial counting step used in
`erdos1052-wiki-boundary-depth-synthesis-new.md` and composes it with the
independently validated bounded-prime-support theorem.

The graph-specific input is deliberately explicit.  For every selected
vertex `v`, `terminal v` is a terminal descendant, `level v` is the number of
parent steps from that terminal back to `v`, and `recover` asserts that
iterating the unique-parent map that many times recovers `v`.  Thus a vertex
is determined by its terminal and level.  No conjecture or unproved forest
axiom is hidden in the counting lemma.
-/

namespace Erdos1052BoundaryDepthCard

/-- If each finite forest vertex is recoverable from a selected terminal and
an ancestry level below `d`, then the number of vertices is at most the
number of terminals times `d`.

This is the exact finite injection behind `|P| ≤ |T| d`: send `v` to
`(terminal v, level v)`. -/
theorem card_vertices_le_terminals_mul_depth
    {ι : Type*} [DecidableEq ι]
    (vertices terminals : Finset ι)
    (parent terminal : ι → ι) (level : ι → ℕ) (d : ℕ)
    (terminal_mem : ∀ v ∈ vertices, terminal v ∈ terminals)
    (level_lt : ∀ v ∈ vertices, level v < d)
    (recover : ∀ v ∈ vertices,
      (parent^[level v]) (terminal v) = v) :
    vertices.card ≤ terminals.card * d := by
  calc
    vertices.card ≤ (terminals.product (Finset.range d)).card := by
      apply Finset.card_le_card_of_injOn
        (fun v ↦ (terminal v, level v))
      · intro v hv
        exact Finset.mem_product.mpr
          ⟨terminal_mem v hv, Finset.mem_range.mpr (level_lt v hv)⟩
      · intro u hu v hv huv
        have hterminal : terminal u = terminal v := congrArg Prod.fst huv
        have hlevel : level u = level v := congrArg Prod.snd huv
        calc
          u = (parent^[level u]) (terminal u) := (recover u hu).symm
          _ = (parent^[level v]) (terminal v) := by rw [hterminal, hlevel]
          _ = v := recover v hv
    _ = terminals.card * d := by simp

/-- Compose the finite forest count with the accepted and independently
validated theorem that a unitary perfect number with at most `H` prime
components satisfies `v₂(n) ≤ (2^H)^(2^H)`.

`repeated`, `vertices`, and `terminals` are kept abstract here.  The only
number-theoretic bridge still required from the concrete forest is the stated
support decomposition. -/
theorem padicValNat_two_le_of_boundary_depth_encoding
    (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    {ι : Type*} [DecidableEq ι]
    (repeated vertices terminals : Finset ι)
    (parent terminal : ι → ι) (level : ι → ℕ) (d : ℕ)
    (support_decomposition :
      n.primeFactors.card ≤ 1 + repeated.card + vertices.card)
    (terminal_mem : ∀ v ∈ vertices, terminal v ∈ terminals)
    (level_lt : ∀ v ∈ vertices, level v < d)
    (recover : ∀ v ∈ vertices,
      (parent^[level v]) (terminal v) = v) :
    let H := 1 + repeated.card + terminals.card * d
    padicValNat 2 n ≤ (2 ^ H) ^ (2 ^ H) := by
  let H := 1 + repeated.card + terminals.card * d
  have forest_card : vertices.card ≤ terminals.card * d :=
    card_vertices_le_terminals_mul_depth
      vertices terminals parent terminal level d terminal_mem level_lt recover
  have support : n.primeFactors.card ≤ H := by
    dsimp [H]
    exact support_decomposition.trans
      (Nat.add_le_add_left forest_card (1 + repeated.card))
  exact OMA.BoundedPrimeComponents.valuation_bound H n hn support

/-- The boundary-width form used in the synthesis note.  If the number of
repeated rows plus terminals is at most `K`, then `D = max 1 d` gives the
uniform two-parameter exponent bound with support cap `1 + K*D`.

This theorem does not assert that `K` or `d` is uniformly bounded. -/
theorem padicValNat_two_le_of_boundary_width_and_depth
    (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    {ι : Type*} [DecidableEq ι]
    (repeated vertices terminals : Finset ι)
    (parent terminal : ι → ι) (level : ι → ℕ) (d K : ℕ)
    (support_decomposition :
      n.primeFactors.card ≤ 1 + repeated.card + vertices.card)
    (boundary_width : repeated.card + terminals.card ≤ K)
    (terminal_mem : ∀ v ∈ vertices, terminal v ∈ terminals)
    (level_lt : ∀ v ∈ vertices, level v < d)
    (recover : ∀ v ∈ vertices,
      (parent^[level v]) (terminal v) = v) :
    let D := max 1 d
    let H := 1 + K * D
    padicValNat 2 n ≤ (2 ^ H) ^ (2 ^ H) := by
  let D := max 1 d
  let H := 1 + K * D
  have forest_card : vertices.card ≤ terminals.card * d :=
    card_vertices_le_terminals_mul_depth
      vertices terminals parent terminal level d terminal_mem level_lt recover
  have hDpos : 0 < D := by dsimp [D]; omega
  have hdD : d ≤ D := by exact Nat.le_max_right 1 d
  have repeated_le_scaled : repeated.card ≤ repeated.card * D :=
    Nat.le_mul_of_pos_right repeated.card hDpos
  have terminals_scaled : terminals.card * d ≤ terminals.card * D :=
    Nat.mul_le_mul_left terminals.card hdD
  have boundary_scaled :
      repeated.card + terminals.card * d ≤
        (repeated.card + terminals.card) * D := by
    rw [Nat.add_mul]
    exact Nat.add_le_add repeated_le_scaled terminals_scaled
  have boundary_K :
      (repeated.card + terminals.card) * D ≤ K * D :=
    Nat.mul_le_mul_right D boundary_width
  have support : n.primeFactors.card ≤ H := by
    dsimp [H]
    calc
      n.primeFactors.card ≤ 1 + repeated.card + vertices.card := support_decomposition
      _ ≤ 1 + repeated.card + terminals.card * d :=
        Nat.add_le_add_left forest_card (1 + repeated.card)
      _ ≤ 1 + K * D := by omega
  exact OMA.BoundedPrimeComponents.valuation_bound H n hn support

#print axioms Erdos1052BoundaryDepthCard.card_vertices_le_terminals_mul_depth
#print axioms Erdos1052BoundaryDepthCard.padicValNat_two_le_of_boundary_depth_encoding
#print axioms Erdos1052BoundaryDepthCard.padicValNat_two_le_of_boundary_width_and_depth

end Erdos1052BoundaryDepthCard
