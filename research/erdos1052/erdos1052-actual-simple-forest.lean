import Erdos1052UnitaryGlobalIdentity
import Erdos1052UnitaryForestBridge
import Mathlib.Algebra.BigOperators.Associated

/-!
This file is checked against the temporary research-module olean built from
`erdos1052-unitary-global-identity.lean`.

That module repeats the upstream definitions of `properUnitaryDivisors` and
`IsUnitaryPerfect` verbatim. Separately,
`check-upstream-global-identity-adapter.sh` checks this unchanged file against
the actual upstream definitions using narrowly compiled upstream modules and a
compatibility module; its axiom audit verifies the selected results.

The result proved here is the first non-abstract part of the proposed forest:
every odd prime occurring simply in a unitary perfect number has total incoming
valuation exactly one across the actual prime-power successor rows.  In
particular it has a unique supplier row, and its valuation in that row is one.
-/

open scoped BigOperators

namespace Erdos1052ActualSimpleForest

/-- A simple odd prime has total supplier valuation one in the actual row
product. -/
theorem simple_odd_prime_total_supplier_valuation
    {n q : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ n.primeFactors.erase 2)
    (hsimple : n.factorization q = 1) :
    ∑ p ∈ n.primeFactors,
        (1 + p ^ n.factorization p).factorization q = 1 := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hq_ne_two : q ≠ 2 := (Finset.mem_erase.mp hq).1
  have hrow_ne : ∀ p ∈ n.primeFactors,
      1 + p ^ n.factorization p ≠ 0 := by
    intro p hp
    omega
  rw [← Nat.factorization_prod_apply hrow_ne]
  rw [Erdos1052.GlobalOddIdentity.prod_eq_two_mul h]
  rw [Nat.factorization_mul (by norm_num) hn0, Finsupp.add_apply, hsimple]
  have htwo : (2 : ℕ).factorization q = 0 := by
    rw [Nat.Prime.factorization Nat.prime_two, Finsupp.single_apply]
    exact if_neg hq_ne_two.symm
  rw [htwo]

/-- Every simple odd prime has exactly one supplier among the actual prime-power
rows.  Its multiplicity in that successor row is exactly one. -/
theorem simple_odd_prime_has_unique_supplier
    {n q : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ n.primeFactors.erase 2)
    (hsimple : n.factorization q = 1) :
    ∃! p : ℕ, p ∈ n.primeFactors ∧
      q ∣ 1 + p ^ n.factorization p ∧
      (1 + p ^ n.factorization p).factorization q = 1 := by
  have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
    (Finset.mem_of_mem_erase hq)
  have htotal := simple_odd_prime_total_supplier_valuation h hq hsimple
  have htotal_le :
      ∑ p ∈ n.primeFactors,
          (1 + p ^ n.factorization p).factorization q ≤ 1 := by
    omega
  have hq_dvd_n : q ∣ n := Nat.dvd_of_mem_primeFactors
    (Finset.mem_of_mem_erase hq)
  have hq_dvd_prod :
      q ∣ ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
    rw [Erdos1052.GlobalOddIdentity.prod_eq_two_mul h]
    exact dvd_mul_of_dvd_right hq_dvd_n 2
  obtain ⟨p, hp, hp_dvd⟩ :=
    (hqPrime.prime.dvd_finsetProd_iff
      (fun p ↦ 1 + p ^ n.factorization p)).mp hq_dvd_prod
  have hp_ne : 1 + p ^ n.factorization p ≠ 0 := by omega
  have hp_val_ne : (1 + p ^ n.factorization p).factorization q ≠ 0 := by
    have := (hqPrime.dvd_iff_one_le_factorization hp_ne).mp hp_dvd
    omega
  have hp_val : (1 + p ^ n.factorization p).factorization q = 1 :=
    ((Finset.sum_le_one_iff.mp htotal_le) p p hp hp hp_val_ne hp_val_ne).2
  refine ⟨p, ⟨hp, hp_dvd, hp_val⟩, ?_⟩
  intro r hr
  have hr_val_ne : (1 + r ^ n.factorization r).factorization q ≠ 0 := by
    rw [hr.2.2]
    norm_num
  exact ((Finset.sum_le_one_iff.mp htotal_le)
    p r hp hr.1 hp_val_ne hr_val_ne).1.symm

/-- Canonical supplier choice for simple odd primes.  It is set to `2` away
from that domain so that it is a total parent function. -/
noncomputable def simpleSupplier {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (q : ℕ) : ℕ :=
  if hq : q ∈ n.primeFactors.erase 2 ∧ n.factorization q = 1 then
    Classical.choose
      (simple_odd_prime_has_unique_supplier h hq.1 hq.2)
  else 2

theorem simpleSupplier_spec {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ n.primeFactors.erase 2)
    (hsimple : n.factorization q = 1) :
    simpleSupplier h q ∈ n.primeFactors ∧
      q ∣ 1 + (simpleSupplier h q) ^ n.factorization (simpleSupplier h q) ∧
      (1 + (simpleSupplier h q) ^
        n.factorization (simpleSupplier h q)).factorization q = 1 := by
  rw [simpleSupplier, dif_pos ⟨hq, hsimple⟩]
  exact (Classical.choose_spec
    (simple_odd_prime_has_unique_supplier h hq hsimple)).1

/-- The actual odd rows having exponent one. -/
def simpleVertices (n : ℕ) : Finset ℕ :=
  (n.primeFactors.erase 2).filter fun q ↦ n.factorization q = 1

/-- A simple row is a root when its unique supplier does not itself belong to
the simple-row subforest.  This includes supply from the even row and from a
repeated odd row. -/
noncomputable def simpleRoots {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Finset ℕ :=
  (simpleVertices n).filter fun q ↦ simpleSupplier h q ∉ simpleVertices n

theorem simpleRoots_subset_vertices {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    simpleRoots h ⊆ simpleVertices n :=
  Finset.filter_subset _ _

theorem simpleSupplier_mem_vertices_of_nonroot {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ simpleVertices n \ simpleRoots h) :
    simpleSupplier h q ∈ simpleVertices n := by
  have hqv : q ∈ simpleVertices n := (Finset.mem_sdiff.mp hq).1
  have hqnr : q ∉ simpleRoots h := (Finset.mem_sdiff.mp hq).2
  simpa only [simpleRoots, Finset.mem_filter, hqv, true_and, not_not] using hqnr

/-- Parent edges strictly increase the prime base.  Hence the canonical
simple-row parent graph is acyclic (a genuine finite forest, not merely a
functional directed graph). -/
theorem simple_prime_lt_supplier_of_nonroot {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ simpleVertices n \ simpleRoots h) :
    q < simpleSupplier h q := by
  have hq_vertex : q ∈ simpleVertices n := (Finset.mem_sdiff.mp hq).1
  have hq_odd_mem : q ∈ n.primeFactors.erase 2 :=
    (Finset.mem_filter.mp hq_vertex).1
  have hq_simple : n.factorization q = 1 :=
    (Finset.mem_filter.mp hq_vertex).2
  have hp_vertex : simpleSupplier h q ∈ simpleVertices n :=
    simpleSupplier_mem_vertices_of_nonroot h hq
  have hp_odd_mem : simpleSupplier h q ∈ n.primeFactors.erase 2 :=
    (Finset.mem_filter.mp hp_vertex).1
  have hp_simple : n.factorization (simpleSupplier h q) = 1 :=
    (Finset.mem_filter.mp hp_vertex).2
  have hdvd := (simpleSupplier_spec h hq_odd_mem hq_simple).2.1
  rw [hp_simple, pow_one] at hdvd
  have hle : q ≤ 1 + simpleSupplier h q :=
    Nat.le_of_dvd (by omega) hdvd
  have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
    (Finset.mem_of_mem_erase hq_odd_mem)
  have hpPrime : (simpleSupplier h q).Prime := Nat.prime_of_mem_primeFactors
    (Finset.mem_of_mem_erase hp_odd_mem)
  have hqOdd : Odd q :=
    hqPrime.odd_of_ne_two (Finset.mem_erase.mp hq_odd_mem).1
  have hpOdd : Odd (simpleSupplier h q) :=
    hpPrime.odd_of_ne_two (Finset.mem_erase.mp hp_odd_mem).1
  have hne : q ≠ 1 + simpleSupplier h q := by
    intro heq
    have heven : Even q := by
      rw [heq, add_comm]
      exact hpOdd.add_one
    exact (Nat.not_even_iff_odd.mpr hqOdd) heven
  have hne_parent : q ≠ simpleSupplier h q := by
    intro heq
    rw [← heq] at hdvd
    have hone : q ∣ 1 :=
      (Nat.dvd_add_iff_left (dvd_refl q)).mpr hdvd
    exact hqPrime.not_dvd_one hone
  omega

/-- A simple prime is binary-reachable when its unique supplier chain stays
inside the simple odd rows and terminates at the even row `2`.  A chain that
hits a repeated odd source has no constructor and is therefore excluded. -/
inductive BinaryReachable {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) : ℕ → Prop
  | direct {q : ℕ} (hq : q ∈ simpleVertices n)
      (hsupplier : simpleSupplier h q = 2) : BinaryReachable h q
  | step {q : ℕ} (hq : q ∈ simpleVertices n)
      (hparent : BinaryReachable h (simpleSupplier h q)) : BinaryReachable h q

theorem BinaryReachable.mem_simpleVertices {n q : ℕ}
    {h : Erdos1052.IsUnitaryPerfect n} (hq : BinaryReachable h q) :
    q ∈ simpleVertices n := by
  cases hq with
  | direct hmem hsupplier => exact hmem
  | step hmem hparent => exact hmem

theorem BinaryReachable.parent_of_ne_two {n q : ℕ}
    {h : Erdos1052.IsUnitaryPerfect n} (hq : BinaryReachable h q)
    (hne : simpleSupplier h q ≠ 2) :
    BinaryReachable h (simpleSupplier h q) := by
  cases hq with
  | direct hmem hsupplier => exact (hne hsupplier).elim
  | step hmem hparent => exact hparent

theorem BinaryReachable.child {n u v : ℕ}
    {h : Erdos1052.IsUnitaryPerfect n} (hu : BinaryReachable h u)
    (hv : v ∈ simpleVertices n) (hparent : simpleSupplier h v = u) :
    BinaryReachable h v := by
  exact BinaryReachable.step hv (hparent ▸ hu)

/-- The finite set of actual simple odd rows whose supplier chain reaches the
even row without passing through a repeated odd source. -/
noncomputable def binaryVertices {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Finset ℕ := by
  classical
  exact (simpleVertices n).filter (BinaryReachable h)

/-- Roots of the binary-reachable forest are exactly the simple rows supplied
directly by the even row. -/
noncomputable def binaryRoots {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Finset ℕ := by
  classical
  exact (binaryVertices h).filter fun q ↦ simpleSupplier h q = 2

theorem binaryVertices_subset_simpleVertices {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    binaryVertices h ⊆ simpleVertices n := by
  classical
  exact Finset.filter_subset _ _

theorem binaryRoots_subset_vertices {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    binaryRoots h ⊆ binaryVertices h := by
  classical
  exact Finset.filter_subset _ _

/-- Exact arithmetic characterisation of the binary roots: they are precisely
the simple odd prime rows dividing the even row's successor. -/
theorem mem_binaryRoots_iff_simple_and_dvd_even_successor {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    q ∈ binaryRoots h ↔
      q ∈ simpleVertices n ∧ q ∣ 2 ^ padicValNat 2 n + 1 := by
  classical
  constructor
  · intro hqroot
    have hqbinary : q ∈ binaryVertices h :=
      (Finset.mem_filter.mp hqroot).1
    have hsupplier : simpleSupplier h q = 2 :=
      (Finset.mem_filter.mp hqroot).2
    have hqsimple_vertex : q ∈ simpleVertices n :=
      binaryVertices_subset_simpleVertices h hqbinary
    have hqodd : q ∈ n.primeFactors.erase 2 :=
      (Finset.mem_filter.mp hqsimple_vertex).1
    have hqsimple : n.factorization q = 1 :=
      (Finset.mem_filter.mp hqsimple_vertex).2
    have hdvd := (simpleSupplier_spec h hqodd hqsimple).2.1
    rw [hsupplier, Nat.factorization_def n Nat.prime_two] at hdvd
    exact ⟨hqsimple_vertex, by simpa [add_comm] using hdvd⟩
  · rintro ⟨hqsimple_vertex, hdvd_even⟩
    have hqodd : q ∈ n.primeFactors.erase 2 :=
      (Finset.mem_filter.mp hqsimple_vertex).1
    have hqsimple : n.factorization q = 1 :=
      (Finset.mem_filter.mp hqsimple_vertex).2
    have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase hqodd)
    have hn0 : n ≠ 0 := h.2.ne'
    have htwo_dvd : 2 ∣ n :=
      Erdos1052.GlobalOddIdentity.two_dvd_of_isUnitaryPerfect h
    have htwo_mem : 2 ∈ n.primeFactors :=
      Nat.mem_primeFactors.mpr ⟨Nat.prime_two, htwo_dvd, hn0⟩
    have hdvd_row : q ∣ 1 + 2 ^ n.factorization 2 := by
      rw [Nat.factorization_def n Nat.prime_two]
      simpa [add_comm] using hdvd_even
    have hrow_ne : 1 + 2 ^ n.factorization 2 ≠ 0 := by positivity
    have htwo_val_ne : (1 + 2 ^ n.factorization 2).factorization q ≠ 0 := by
      have hpos :=
        (hqPrime.dvd_iff_one_le_factorization hrow_ne).mp hdvd_row
      omega
    have htotal := simple_odd_prime_total_supplier_valuation h hqodd hqsimple
    have htotal_le :
        ∑ p ∈ n.primeFactors,
            (1 + p ^ n.factorization p).factorization q ≤ 1 := by
      omega
    have hsupplier_spec := simpleSupplier_spec h hqodd hqsimple
    have hsupplier_val_ne :
        (1 + (simpleSupplier h q) ^
          n.factorization (simpleSupplier h q)).factorization q ≠ 0 := by
      rw [hsupplier_spec.2.2]
      norm_num
    have hsupplier_two : simpleSupplier h q = 2 :=
      ((Finset.sum_le_one_iff.mp htotal_le)
        (simpleSupplier h q) 2 hsupplier_spec.1 htwo_mem
          hsupplier_val_ne htwo_val_ne).1
    have hreach : BinaryReachable h q :=
      BinaryReachable.direct hqsimple_vertex hsupplier_two
    have hqbinary : q ∈ binaryVertices h :=
      Finset.mem_filter.mpr ⟨hqsimple_vertex, hreach⟩
    exact Finset.mem_filter.mpr ⟨hqbinary, hsupplier_two⟩

theorem binarySupplier_mem_vertices_of_nonroot {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ binaryVertices h \ binaryRoots h) :
    simpleSupplier h q ∈ binaryVertices h := by
  classical
  have hqv : q ∈ binaryVertices h := (Finset.mem_sdiff.mp hq).1
  have hqnr : q ∉ binaryRoots h := (Finset.mem_sdiff.mp hq).2
  have hreach : BinaryReachable h q :=
    (Finset.mem_filter.mp hqv).2
  have hne : simpleSupplier h q ≠ 2 := by
    intro heq
    exact hqnr (Finset.mem_filter.mpr ⟨hqv, heq⟩)
  have hparent_reach := hreach.parent_of_ne_two hne
  exact Finset.mem_filter.mpr
    ⟨hparent_reach.mem_simpleVertices, hparent_reach⟩

theorem binary_prime_lt_supplier_of_nonroot {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hq : q ∈ binaryVertices h \ binaryRoots h) :
    q < simpleSupplier h q := by
  have hq_binary : q ∈ binaryVertices h := (Finset.mem_sdiff.mp hq).1
  have hq_simple : q ∈ simpleVertices n :=
    binaryVertices_subset_simpleVertices h hq_binary
  have hp_binary : simpleSupplier h q ∈ binaryVertices h :=
    binarySupplier_mem_vertices_of_nonroot h hq
  have hp_simple : simpleSupplier h q ∈ simpleVertices n :=
    binaryVertices_subset_simpleVertices h hp_binary
  have hq_not_simple_root : q ∉ simpleRoots h := by
    intro hq_root
    exact (Finset.mem_filter.mp hq_root).2 hp_simple
  exact simple_prime_lt_supplier_of_nonroot h
    (Finset.mem_sdiff.mpr ⟨hq_simple, hq_not_simple_root⟩)

theorem binary_child_mem_vertices {n u v : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hu : u ∈ binaryVertices h) (hv : v ∈ simpleVertices n)
    (hparent : simpleSupplier h v = u) :
    v ∈ binaryVertices h := by
  classical
  have hu_reach : BinaryReachable h u := (Finset.mem_filter.mp hu).2
  exact Finset.mem_filter.mpr
    ⟨hv, hu_reach.child hv hparent⟩

/-- Restricting to the binary-reachable component loses no simple child of a
binary-reachable parent.  This is the child-closure identity needed to reuse
the exact local factorisation. -/
theorem binary_children_eq_simple_children {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hu : u ∈ binaryVertices h) :
    (binaryVertices h \ binaryRoots h).filter
        (fun v ↦ simpleSupplier h v = u) =
      (simpleVertices n \ simpleRoots h).filter
        (fun v ↦ simpleSupplier h v = u) := by
  classical
  have hu_simple : u ∈ simpleVertices n :=
    binaryVertices_subset_simpleVertices h hu
  ext v
  simp only [Finset.mem_filter, Finset.mem_sdiff]
  constructor
  · rintro ⟨⟨hv_binary, hv_not_root⟩, hparent⟩
    have hv_simple : v ∈ simpleVertices n :=
      binaryVertices_subset_simpleVertices h hv_binary
    have hv_not_simple_root : v ∉ simpleRoots h := by
      intro hv_root
      have hsupplier_outside : simpleSupplier h v ∉ simpleVertices n :=
        (Finset.mem_filter.mp hv_root).2
      exact hsupplier_outside (hparent ▸ hu_simple)
    exact ⟨⟨hv_simple, hv_not_simple_root⟩, hparent⟩
  · rintro ⟨⟨hv_simple, hv_not_simple_root⟩, hparent⟩
    have hv_binary : v ∈ binaryVertices h :=
      binary_child_mem_vertices h hu hv_simple hparent
    have hv_not_binary_root : v ∉ binaryRoots h := by
      intro hv_root
      have hsupplier_two : simpleSupplier h v = 2 :=
        (Finset.mem_filter.mp hv_root).2
      rw [hparent] at hsupplier_two
      have hu_odd_mem : u ∈ n.primeFactors.erase 2 :=
        (Finset.mem_filter.mp hu_simple).1
      exact (Finset.mem_erase.mp hu_odd_mem).1 hsupplier_two
    exact ⟨⟨hv_binary, hv_not_binary_root⟩, hparent⟩

/-- The labels of all simple non-root children assigned to an actual row divide
that row's successor.  This is the arithmetic content needed for an exact local
forest factorisation; it is not an abstract parentage assumption. -/
theorem simple_child_product_dvd_successor {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (∏ v ∈ simpleVertices n \ simpleRoots h with simpleSupplier h v = u,
        v ^ n.factorization v) ∣
      1 + u ^ n.factorization u := by
  let children :=
    (simpleVertices n \ simpleRoots h).filter fun v ↦ simpleSupplier h v = u
  have hchildren_vertices : children ⊆ simpleVertices n := by
    intro q hq
    exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hq).1).1
  have hchildren_n : children ⊆ n.primeFactors := by
    intro q hq
    exact Finset.mem_of_mem_erase
      (Finset.mem_filter.mp (hchildren_vertices hq)).1
  have hprod_ne : ∏ v ∈ children, v ^ n.factorization v ≠ 0 :=
    Erdos1052.GlobalOddIdentity.ppart_ne_zero hchildren_n
  have hrow_ne : 1 + u ^ n.factorization u ≠ 0 := by omega
  rw [← Nat.factorization_le_iff_dvd hprod_ne hrow_ne]
  intro q
  rw [Erdos1052.GlobalOddIdentity.factorization_ppart hchildren_n]
  split_ifs with hqchild
  · have hq_nonroot : q ∈ simpleVertices n \ simpleRoots h :=
      (Finset.mem_filter.mp hqchild).1
    have hq_parent : simpleSupplier h q = u :=
      (Finset.mem_filter.mp hqchild).2
    have hq_vertex : q ∈ simpleVertices n :=
      (Finset.mem_sdiff.mp hq_nonroot).1
    have hq_odd : q ∈ n.primeFactors.erase 2 :=
      (Finset.mem_filter.mp hq_vertex).1
    have hq_simple : n.factorization q = 1 :=
      (Finset.mem_filter.mp hq_vertex).2
    have hq_val := (simpleSupplier_spec h hq_odd hq_simple).2.2
    rw [hq_parent] at hq_val
    omega
  · exact Nat.zero_le _

/-- The full dyadic part and all assigned simple children divide the successor
simultaneously.  The disjointness is genuine: every child is an odd prime. -/
theorem two_pow_mul_simple_child_product_dvd_successor {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (2 ^ (1 + u ^ n.factorization u).factorization 2 *
      ∏ v ∈ simpleVertices n \ simpleRoots h with simpleSupplier h v = u,
        v ^ n.factorization v) ∣
      1 + u ^ n.factorization u := by
  let children :=
    (simpleVertices n \ simpleRoots h).filter fun v ↦ simpleSupplier h v = u
  have hchildren_vertices : children ⊆ simpleVertices n := by
    intro q hq
    exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hq).1).1
  have hchildren_n : children ⊆ n.primeFactors := by
    intro q hq
    exact Finset.mem_of_mem_erase
      (Finset.mem_filter.mp (hchildren_vertices hq)).1
  have hprod_ne : ∏ v ∈ children, v ^ n.factorization v ≠ 0 :=
    Erdos1052.GlobalOddIdentity.ppart_ne_zero hchildren_n
  have htwo_ne : 2 ^ (1 + u ^ n.factorization u).factorization 2 ≠ 0 := by
    norm_num
  have hrow_ne : 1 + u ^ n.factorization u ≠ 0 := by omega
  rw [← Nat.factorization_le_iff_dvd (mul_ne_zero htwo_ne hprod_ne) hrow_ne]
  intro q
  rw [Nat.factorization_mul htwo_ne hprod_ne, Finsupp.add_apply,
    Nat.Prime.factorization_pow Nat.prime_two, Finsupp.single_apply,
    Erdos1052.GlobalOddIdentity.factorization_ppart hchildren_n]
  by_cases hq_two : 2 = q
  · subst q
    have htwo_not_child : 2 ∉ children := by
      intro htwo_child
      have htwo_odd_mem : 2 ∈ n.primeFactors.erase 2 :=
        (Finset.mem_filter.mp (hchildren_vertices htwo_child)).1
      exact (Finset.mem_erase.mp htwo_odd_mem).1 rfl
    simp [htwo_not_child]
  · by_cases hqchild : q ∈ children
    · have hq_nonroot : q ∈ simpleVertices n \ simpleRoots h :=
        (Finset.mem_filter.mp hqchild).1
      have hq_parent : simpleSupplier h q = u :=
        (Finset.mem_filter.mp hqchild).2
      have hq_vertex : q ∈ simpleVertices n :=
        (Finset.mem_sdiff.mp hq_nonroot).1
      have hq_odd : q ∈ n.primeFactors.erase 2 :=
        (Finset.mem_filter.mp hq_vertex).1
      have hq_simple : n.factorization q = 1 :=
        (Finset.mem_filter.mp hq_vertex).2
      have hq_val := (simpleSupplier_spec h hq_odd hq_simple).2.2
      rw [hq_parent] at hq_val
      simp [hq_two, hqchild, hq_simple, hq_val]
    · simp [hq_two, hqchild]

/-- Exact dyadic cost of an actual successor row. -/
def simpleCost (n u : ℕ) : ℕ :=
  (1 + u ^ n.factorization u).factorization 2

/-- The remaining cofactor after removing all simple non-root children assigned
to a row and the row's full dyadic part. -/
noncomputable def simpleExternal {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (u : ℕ) : ℕ :=
  (1 + u ^ n.factorization u) /
    (2 ^ simpleCost n u *
      ∏ v ∈ simpleVertices n \ simpleRoots h with simpleSupplier h v = u,
        v ^ n.factorization v)

/-- After removing the exact dyadic cost and the assigned odd simple children,
the remaining external cofactor is odd. -/
theorem simpleExternal_odd {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Odd (simpleExternal h u) := by
  let children :=
    (simpleVertices n \ simpleRoots h).filter fun v ↦ simpleSupplier h v = u
  have hchildren_vertices : children ⊆ simpleVertices n := by
    intro q hq
    exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hq).1).1
  have hchildren_n : children ⊆ n.primeFactors := by
    intro q hq
    exact Finset.mem_of_mem_erase
      (Finset.mem_filter.mp (hchildren_vertices hq)).1
  have htwo_not_child : 2 ∉ children := by
    intro htwo_child
    have htwo_odd_mem : 2 ∈ n.primeFactors.erase 2 :=
      (Finset.mem_filter.mp (hchildren_vertices htwo_child)).1
    exact (Finset.mem_erase.mp htwo_odd_mem).1 rfl
  have hprod_ne : ∏ v ∈ children, v ^ n.factorization v ≠ 0 :=
    Erdos1052.GlobalOddIdentity.ppart_ne_zero hchildren_n
  have htwo_ne : 2 ^ simpleCost n u ≠ 0 := by norm_num
  have hden_ne :
      2 ^ simpleCost n u * ∏ v ∈ children, v ^ n.factorization v ≠ 0 :=
    mul_ne_zero htwo_ne hprod_ne
  have hdvd := two_pow_mul_simple_child_product_dvd_successor (u := u) h
  change (2 ^ simpleCost n u *
    ∏ v ∈ children, v ^ n.factorization v) ∣
      1 + u ^ n.factorization u at hdvd
  have hden_factorization :
      (2 ^ simpleCost n u *
        ∏ v ∈ children, v ^ n.factorization v).factorization 2 =
          simpleCost n u := by
    rw [Nat.factorization_mul htwo_ne hprod_ne, Finsupp.add_apply,
      Nat.Prime.factorization_pow Nat.prime_two, Finsupp.single_apply,
      Erdos1052.GlobalOddIdentity.factorization_ppart hchildren_n]
    simp [htwo_not_child]
  have hexternal_factorization : (simpleExternal h u).factorization 2 = 0 := by
    rw [simpleExternal, Nat.factorization_div hdvd, Finsupp.tsub_apply,
      hden_factorization, simpleCost]
    exact Nat.sub_self _
  have hrow_pos : 0 < 1 + u ^ n.factorization u := by positivity
  have hden_pos :
      0 < 2 ^ simpleCost n u * ∏ v ∈ children, v ^ n.factorization v :=
    Nat.pos_of_ne_zero hden_ne
  have hexternal_ne : simpleExternal h u ≠ 0 := by
    rw [simpleExternal]
    exact (Nat.div_pos (Nat.le_of_dvd hrow_pos hdvd) hden_pos).ne'
  have htwo_not_dvd : ¬2 ∣ simpleExternal h u := by
    intro htwo_dvd
    have hpos :=
      (Nat.prime_two.dvd_iff_one_le_factorization hexternal_ne).mp htwo_dvd
    omega
  rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
  exact htwo_not_dvd

/-- Exact local factorisation for the canonical simple-row forest, with the
actual dyadic valuation of every successor row extracted as its cost. -/
theorem simple_forest_local_factorization {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    u ^ n.factorization u + 1 =
      2 ^ simpleCost n u * simpleExternal h u *
        ∏ v ∈ simpleVertices n \ simpleRoots h with simpleSupplier h v = u,
          v ^ n.factorization v := by
  have hdvd := two_pow_mul_simple_child_product_dvd_successor (u := u) h
  rw [simpleExternal, simpleCost, add_comm]
  symm
  calc
    2 ^ (1 + u ^ n.factorization u).factorization 2 *
          ((1 + u ^ n.factorization u) /
            (2 ^ (1 + u ^ n.factorization u).factorization 2 *
              ∏ v ∈ simpleVertices n \ simpleRoots h with
                simpleSupplier h v = u, v ^ n.factorization v)) *
        ∏ v ∈ simpleVertices n \ simpleRoots h with
          simpleSupplier h v = u, v ^ n.factorization v =
        ((1 + u ^ n.factorization u) /
          (2 ^ (1 + u ^ n.factorization u).factorization 2 *
            ∏ v ∈ simpleVertices n \ simpleRoots h with
              simpleSupplier h v = u, v ^ n.factorization v)) *
          (2 ^ (1 + u ^ n.factorization u).factorization 2 *
            ∏ v ∈ simpleVertices n \ simpleRoots h with
              simpleSupplier h v = u, v ^ n.factorization v) := by ac_rfl
    _ = 1 + u ^ n.factorization u := Nat.div_mul_cancel hdvd

/-- Every odd prime occurring in a simple row's external cofactor is a repeated
prime of `n`.  The statement deliberately assumes `q ≠ 2`; dyadic removal is
encoded in `simpleCost`, while this lemma identifies the remaining odd prime
support needed for the repeated-source analysis. -/
theorem odd_prime_dvd_simpleExternal_is_repeated {n u q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hu : u ∈ simpleVertices n)
    (hqPrime : q.Prime) (hq_ne_two : q ≠ 2)
    (hqext : q ∣ simpleExternal h u) :
    q ∈ n.primeFactors.erase 2 ∧ 2 ≤ n.factorization q := by
  let children :=
    (simpleVertices n \ simpleRoots h).filter fun v ↦ simpleSupplier h v = u
  have hlocal := simple_forest_local_factorization (u := u) h
  change u ^ n.factorization u + 1 =
    2 ^ simpleCost n u * simpleExternal h u *
      ∏ v ∈ children, v ^ n.factorization v at hlocal
  have hext_row : simpleExternal h u ∣ 1 + u ^ n.factorization u := by
    refine ⟨2 ^ simpleCost n u * ∏ v ∈ children, v ^ n.factorization v, ?_⟩
    calc
      1 + u ^ n.factorization u = u ^ n.factorization u + 1 := by ac_rfl
      _ = 2 ^ simpleCost n u * simpleExternal h u *
          ∏ v ∈ children, v ^ n.factorization v := hlocal
      _ = simpleExternal h u *
          (2 ^ simpleCost n u * ∏ v ∈ children, v ^ n.factorization v) := by
            ac_rfl
  have hq_row : q ∣ 1 + u ^ n.factorization u := hqext.trans hext_row
  have hu_odd : u ∈ n.primeFactors.erase 2 := (Finset.mem_filter.mp hu).1
  have hu_primeFactors : u ∈ n.primeFactors := Finset.mem_of_mem_erase hu_odd
  have hrow_prod :
      1 + u ^ n.factorization u ∣
        ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) :=
    Finset.dvd_prod_of_mem (fun p ↦ 1 + p ^ n.factorization p)
      hu_primeFactors
  have hq_two_mul_n : q ∣ 2 * n := by
    rw [← Erdos1052.GlobalOddIdentity.prod_eq_two_mul h]
    exact hq_row.trans hrow_prod
  have hq_dvd_n : q ∣ n := by
    rcases hqPrime.dvd_mul.mp hq_two_mul_n with hq_two | hqn
    · have : q = 2 :=
        (Nat.prime_dvd_prime_iff_eq hqPrime Nat.prime_two).mp hq_two
      exact (hq_ne_two this).elim
    · exact hqn
  have hn0 : n ≠ 0 := h.2.ne'
  have hq_mem : q ∈ n.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨hqPrime, hq_dvd_n, hn0⟩
  have hq_odd_mem : q ∈ n.primeFactors.erase 2 :=
    Finset.mem_erase.mpr ⟨hq_ne_two, hq_mem⟩
  refine ⟨hq_odd_mem, ?_⟩
  have hq_factor_pos : 1 ≤ n.factorization q := by
    exact (hqPrime.dvd_iff_one_le_factorization hn0).mp hq_dvd_n
  by_contra hnot_repeated
  have hqsimple : n.factorization q = 1 := by omega
  have hq_simple_vertex : q ∈ simpleVertices n :=
    Finset.mem_filter.mpr ⟨hq_odd_mem, hqsimple⟩
  have hrow_ne : 1 + u ^ n.factorization u ≠ 0 := by positivity
  have hq_row_val_ne :
      (1 + u ^ n.factorization u).factorization q ≠ 0 := by
    have hpos := (hqPrime.dvd_iff_one_le_factorization hrow_ne).mp hq_row
    omega
  have htotal := simple_odd_prime_total_supplier_valuation h hq_odd_mem hqsimple
  have htotal_le :
      ∑ p ∈ n.primeFactors,
          (1 + p ^ n.factorization p).factorization q ≤ 1 := by
    omega
  have hq_row_val :
      (1 + u ^ n.factorization u).factorization q = 1 :=
    ((Finset.sum_le_one_iff.mp htotal_le)
      u u hu_primeFactors hu_primeFactors hq_row_val_ne hq_row_val_ne).2
  have hsupplier_spec := simpleSupplier_spec h hq_odd_mem hqsimple
  have hsupplier_val_ne :
      (1 + (simpleSupplier h q) ^
        n.factorization (simpleSupplier h q)).factorization q ≠ 0 := by
    rw [hsupplier_spec.2.2]
    norm_num
  have hsupplier_u : simpleSupplier h q = u :=
    ((Finset.sum_le_one_iff.mp htotal_le)
      (simpleSupplier h q) u hsupplier_spec.1 hu_primeFactors
        hsupplier_val_ne hq_row_val_ne).1
  have hq_not_root : q ∉ simpleRoots h := by
    intro hqroot
    exact (Finset.mem_filter.mp hqroot).2 (hsupplier_u ▸ hu)
  have hq_child : q ∈ children :=
    Finset.mem_filter.mpr
      ⟨Finset.mem_sdiff.mpr ⟨hq_simple_vertex, hq_not_root⟩, hsupplier_u⟩
  have hq_dvd_children : q ∣ ∏ v ∈ children, v ^ n.factorization v := by
    have hlabel_dvd : q ^ n.factorization q ∣
        ∏ v ∈ children, v ^ n.factorization v :=
      Finset.dvd_prod_of_mem (fun v ↦ v ^ n.factorization v) hq_child
    simpa [hqsimple] using hlabel_dvd
  have hq_sq_dvd_external_children :
      q ^ 2 ∣ simpleExternal h u *
        (∏ v ∈ children, v ^ n.factorization v) := by
    simpa [pow_two] using Nat.mul_dvd_mul hqext hq_dvd_children
  have hexternal_children_dvd_row :
      simpleExternal h u * (∏ v ∈ children, v ^ n.factorization v) ∣
        1 + u ^ n.factorization u := by
    refine ⟨2 ^ simpleCost n u, ?_⟩
    calc
      1 + u ^ n.factorization u = u ^ n.factorization u + 1 := by ac_rfl
      _ = 2 ^ simpleCost n u * simpleExternal h u *
          ∏ v ∈ children, v ^ n.factorization v := hlocal
      _ = (simpleExternal h u *
          ∏ v ∈ children, v ^ n.factorization v) *
            2 ^ simpleCost n u := by ac_rfl
  have hq_sq_dvd_row : q ^ 2 ∣ 1 + u ^ n.factorization u :=
    hq_sq_dvd_external_children.trans hexternal_children_dvd_row
  have htwo_le_val :
      2 ≤ (1 + u ^ n.factorization u).factorization q :=
    (hqPrime.pow_dvd_iff_le_factorization hrow_ne).mp hq_sq_dvd_row
  omega

/-- With oddness established, every prime divisor of an external cofactor is
an odd repeated prime base of `n`. -/
theorem prime_dvd_simpleExternal_is_repeated {n u q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hu : u ∈ simpleVertices n)
    (hqPrime : q.Prime) (hqext : q ∣ simpleExternal h u) :
    q ∈ n.primeFactors.erase 2 ∧ 2 ≤ n.factorization q := by
  have hq_ne_two : q ≠ 2 := by
    intro heq
    subst q
    exact (simpleExternal_odd h).not_two_dvd_nat hqext
  exact odd_prime_dvd_simpleExternal_is_repeated
    h hu hqPrime hq_ne_two hqext

/-- Finset support form of `prime_dvd_simpleExternal_is_repeated`. -/
theorem simpleExternal_primeFactors_subset_repeated {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hu : u ∈ simpleVertices n) :
    (simpleExternal h u).primeFactors ⊆
      (n.primeFactors.erase 2).filter fun q ↦ 2 ≤ n.factorization q := by
  intro q hq
  have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors hq
  have hq_dvd : q ∣ simpleExternal h u := Nat.dvd_of_mem_primeFactors hq
  have hsupport := prime_dvd_simpleExternal_is_repeated h hu hqPrime hq_dvd
  exact Finset.mem_filter.mpr hsupport

/-- Exact local factorisation restricted to the binary-reachable component.
Child closure makes its child product identical to the full simple-forest
child product for every binary-reachable parent. -/
theorem binary_forest_local_factorization {n u : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hu : u ∈ binaryVertices h) :
    u ^ n.factorization u + 1 =
      2 ^ simpleCost n u * simpleExternal h u *
        ∏ v ∈ binaryVertices h \ binaryRoots h with simpleSupplier h v = u,
          v ^ n.factorization v := by
  rw [binary_children_eq_simple_children h hu]
  exact simple_forest_local_factorization h

/-- Receiver cut on the genuinely binary-reachable component.  Compared with
the full simple forest, every root is now supplied directly by `2`; chains
that encounter a repeated odd source are absent. -/
theorem receiver_power_cut_of_binary_reachable_forest
    {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (q T : ℕ)
    (hselected_dvd : q ^ T ∣
      ∏ u ∈ binaryVertices h, simpleExternal h u) :
    2 ^ (∑ u ∈ binaryVertices h, simpleCost n u) * q ^ T <
      2 * ∏ r ∈ binaryRoots h, r ^ n.factorization r := by
  apply Erdos1052UnitaryForestBridge.receiver_power_cut_of_unitary_perfect
    h (binaryVertices h) (binaryRoots h) (simpleSupplier h)
    (simpleCost n) (simpleExternal h) q T
  · intro u hu
    exact (Finset.mem_filter.mp
      (binaryVertices_subset_simpleVertices h hu)).1
  · exact binaryRoots_subset_vertices h
  · intro v hv
    exact binarySupplier_mem_vertices_of_nonroot h hv
  · intro u hu
    exact binary_forest_local_factorization h hu
  · exact hselected_dvd

/-- The even row's odd successor, i.e. the binary seed. -/
def binarySeed (n : ℕ) : ℕ := 2 ^ padicValNat 2 n + 1

theorem binarySeed_odd {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) :
    Odd (binarySeed n) := by
  have hn0 : n ≠ 0 := h.2.ne'
  have htwo_dvd : 2 ∣ n :=
    Erdos1052.GlobalOddIdentity.two_dvd_of_isUnitaryPerfect h
  have hval_pos : 1 ≤ padicValNat 2 n := by
    rw [← Nat.factorization_def n Nat.prime_two]
    exact (Nat.prime_two.dvd_iff_one_le_factorization hn0).mp htwo_dvd
  have hpow_even : Even (2 ^ padicValNat 2 n) :=
    even_iff_two_dvd.mpr (dvd_pow_self 2 (by omega))
  exact hpow_even.add_one

/-- Product of the simple prime-power labels supplied directly by the binary
seed. -/
noncomputable def binaryRootProduct {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : ℕ :=
  ∏ r ∈ binaryRoots h, r ^ n.factorization r

theorem binaryRootProduct_dvd_binarySeed {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    binaryRootProduct h ∣ binarySeed n := by
  have hroots_n : binaryRoots h ⊆ n.primeFactors := by
    intro q hq
    exact Finset.mem_of_mem_erase
      (Finset.mem_filter.mp
        (binaryVertices_subset_simpleVertices h
          (binaryRoots_subset_vertices h hq))).1
  have hprod_ne : binaryRootProduct h ≠ 0 := by
    rw [binaryRootProduct]
    exact Erdos1052.GlobalOddIdentity.ppart_ne_zero hroots_n
  have hseed_ne : binarySeed n ≠ 0 := by
    rw [binarySeed]
    positivity
  rw [← Nat.factorization_le_iff_dvd hprod_ne hseed_ne]
  intro q
  rw [binaryRootProduct,
    Erdos1052.GlobalOddIdentity.factorization_ppart hroots_n]
  split_ifs with hqroot
  · have hroot_characterisation :=
      (mem_binaryRoots_iff_simple_and_dvd_even_successor h).mp hqroot
    have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors (hroots_n hqroot)
    have hq_factor : n.factorization q = 1 :=
      (Finset.mem_filter.mp hroot_characterisation.1).2
    have hq_dvd_seed : q ∣ binarySeed n := by
      simpa only [binarySeed] using hroot_characterisation.2
    have hseed_factor_pos :=
      (hqPrime.dvd_iff_one_le_factorization hseed_ne).mp hq_dvd_seed
    omega
  · exact Nat.zero_le _

/-- Direct transfer `D₀` left in the binary seed after all simple root labels
are removed.  It is distinct from `D₁` by source, not necessarily coprime to
it. -/
noncomputable def directSeedTransfer {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : ℕ :=
  binarySeed n / binaryRootProduct h

/-- Exact seed quotient identity.  The repeated-prime support of `D₀` is
established below. -/
theorem binary_seed_product_decomposition {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    binarySeed n = binaryRootProduct h * directSeedTransfer h := by
  have hdvd := binaryRootProduct_dvd_binarySeed h
  rw [directSeedTransfer]
  calc
    binarySeed n = (binarySeed n / binaryRootProduct h) *
        binaryRootProduct h := (Nat.div_mul_cancel hdvd).symm
    _ = binaryRootProduct h * (binarySeed n / binaryRootProduct h) := by
      ac_rfl

theorem directSeedTransfer_odd {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Odd (directSeedTransfer h) := by
  have hD0_dvd_seed : directSeedTransfer h ∣ binarySeed n := by
    refine ⟨binaryRootProduct h, ?_⟩
    rw [binary_seed_product_decomposition h]
    ac_rfl
  have htwo_not_dvd : ¬2 ∣ directSeedTransfer h := by
    intro htwo
    exact (binarySeed_odd h).not_two_dvd_nat (htwo.trans hD0_dvd_seed)
  rw [← Nat.not_even_iff_odd, even_iff_two_dvd]
  exact htwo_not_dvd

/-- Every prime divisor of the direct seed transfer `D₀` is an odd repeated
prime base of `n`. -/
theorem prime_dvd_directSeedTransfer_is_repeated {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hqPrime : q.Prime)
    (hqD0 : q ∣ directSeedTransfer h) :
    q ∈ n.primeFactors.erase 2 ∧ 2 ≤ n.factorization q := by
  have hq_ne_two : q ≠ 2 := by
    intro heq
    subst q
    exact (directSeedTransfer_odd h).not_two_dvd_nat hqD0
  have hD0_dvd_seed : directSeedTransfer h ∣ binarySeed n := by
    refine ⟨binaryRootProduct h, ?_⟩
    rw [binary_seed_product_decomposition h]
    ac_rfl
  have hq_seed : q ∣ binarySeed n := hqD0.trans hD0_dvd_seed
  have hn0 : n ≠ 0 := h.2.ne'
  have htwo_dvd : 2 ∣ n :=
    Erdos1052.GlobalOddIdentity.two_dvd_of_isUnitaryPerfect h
  have htwo_mem : 2 ∈ n.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_two, htwo_dvd, hn0⟩
  have hseed_eq : binarySeed n = 1 + 2 ^ n.factorization 2 := by
    rw [binarySeed, Nat.factorization_def n Nat.prime_two]
    ac_rfl
  have hseed_dvd_product : binarySeed n ∣
      ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
    rw [hseed_eq]
    exact Finset.dvd_prod_of_mem (fun p ↦ 1 + p ^ n.factorization p)
      htwo_mem
  have hq_two_mul_n : q ∣ 2 * n := by
    rw [← Erdos1052.GlobalOddIdentity.prod_eq_two_mul h]
    exact hq_seed.trans hseed_dvd_product
  have hq_dvd_n : q ∣ n := by
    rcases hqPrime.dvd_mul.mp hq_two_mul_n with hq_two | hqn
    · have : q = 2 :=
        (Nat.prime_dvd_prime_iff_eq hqPrime Nat.prime_two).mp hq_two
      exact (hq_ne_two this).elim
    · exact hqn
  have hq_mem : q ∈ n.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨hqPrime, hq_dvd_n, hn0⟩
  have hq_odd_mem : q ∈ n.primeFactors.erase 2 :=
    Finset.mem_erase.mpr ⟨hq_ne_two, hq_mem⟩
  refine ⟨hq_odd_mem, ?_⟩
  have hq_factor_pos : 1 ≤ n.factorization q :=
    (hqPrime.dvd_iff_one_le_factorization hn0).mp hq_dvd_n
  by_contra hnot_repeated
  have hqsimple : n.factorization q = 1 := by omega
  have hq_simple_vertex : q ∈ simpleVertices n :=
    Finset.mem_filter.mpr ⟨hq_odd_mem, hqsimple⟩
  have hq_root : q ∈ binaryRoots h :=
    (mem_binaryRoots_iff_simple_and_dvd_even_successor h).mpr
      ⟨hq_simple_vertex, by simpa only [binarySeed] using hq_seed⟩
  have hq_dvd_root_product : q ∣ binaryRootProduct h := by
    rw [binaryRootProduct]
    have hlabel_dvd : q ^ n.factorization q ∣
        ∏ r ∈ binaryRoots h, r ^ n.factorization r :=
      Finset.dvd_prod_of_mem (fun r ↦ r ^ n.factorization r) hq_root
    simpa [hqsimple] using hlabel_dvd
  have hq_sq_dvd_seed : q ^ 2 ∣ binarySeed n := by
    have hq_sq_dvd_product : q ^ 2 ∣
        binaryRootProduct h * directSeedTransfer h := by
      simpa [pow_two] using Nat.mul_dvd_mul hq_dvd_root_product hqD0
    rwa [← binary_seed_product_decomposition h] at hq_sq_dvd_product
  have hseed_ne : binarySeed n ≠ 0 := by
    intro hz
    have hodd := binarySeed_odd h
    rw [hz] at hodd
    exact Nat.not_odd_zero hodd
  have hseed_factor_two : 2 ≤ (binarySeed n).factorization q :=
    (hqPrime.pow_dvd_iff_le_factorization hseed_ne).mp hq_sq_dvd_seed
  rw [hseed_eq] at hseed_factor_two
  have htotal := simple_odd_prime_total_supplier_valuation h hq_odd_mem hqsimple
  have hseed_factor_le_total :
      (1 + 2 ^ n.factorization 2).factorization q ≤
        ∑ p ∈ n.primeFactors,
          (1 + p ^ n.factorization p).factorization q :=
    Finset.single_le_sum
      (f := fun p ↦ (1 + p ^ n.factorization p).factorization q)
      (fun _ _ ↦ Nat.zero_le _) htwo_mem
  omega

/-- Finset support form for the direct transfer `D₀`. -/
theorem directSeedTransfer_primeFactors_subset_repeated {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (directSeedTransfer h).primeFactors ⊆
      (n.primeFactors.erase 2).filter fun q ↦ 2 ≤ n.factorization q := by
  intro q hq
  have hsupport := prime_dvd_directSeedTransfer_is_repeated h
    (Nat.prime_of_mem_primeFactors hq) (Nat.dvd_of_mem_primeFactors hq)
  exact Finset.mem_filter.mpr hsupport

/-- Actual indirect residual transfer `D₁` carried by the binary-reachable
simple forest.  This product contains the external outputs of the simple rows
only.  It deliberately excludes the direct repeated-prime part `D₀` of the
binary seed `2 ^ padicValNat 2 n + 1`; the two transfers must remain distinct
in any subsequent global balance.  This is a distinction by source in the
ledger, not a coprimality assertion: the same repeated prime may divide both
`D₀` and `D₁`. -/
noncomputable def binaryTransfer {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : ℕ :=
  ∏ u ∈ binaryVertices h, simpleExternal h u

/-- Odd prime-power rows not belonging to the binary-reachable simple
component. -/
noncomputable def residualVertices {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : Finset ℕ :=
  n.primeFactors.erase 2 \ binaryVertices h

/-- Exact telescoping identity for the actual binary-reachable simple forest.
The indirect transfer `D₁ = binaryTransfer h` appears with no divisibility or
analytic hypotheses. -/
theorem binary_forest_product_identity {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (∏ r ∈ binaryRoots h, r ^ n.factorization r) *
        (∏ u ∈ binaryVertices h, (u ^ n.factorization u + 1)) =
      2 ^ (∑ u ∈ binaryVertices h, simpleCost n u) *
        binaryTransfer h *
          ∏ u ∈ binaryVertices h, u ^ n.factorization u := by
  simpa only [binaryTransfer] using
    Erdos1052ForestTelescoping.forest_product_telescopes
      (binaryVertices h) (binaryRoots h) (simpleSupplier h)
      (fun u ↦ u ^ n.factorization u) (simpleCost n) (simpleExternal h)
      (binaryRoots_subset_vertices h)
      (by
        intro v hv
        exact binarySupplier_mem_vertices_of_nonroot h hv)
      (by
        intro u hu
        exact binary_forest_local_factorization h hu)

/-- Exact log-free residual balance after removing the binary-reachable simple
forest from the global odd-row identity.  `D₀` and `D₁` remain separate
ledger factors; no coprimality between them is used. -/
theorem exact_residual_product_balance {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    2 ^ (∑ u ∈ binaryVertices h, simpleCost n u) *
          directSeedTransfer h * binaryTransfer h *
        (∏ p ∈ residualVertices h, (p ^ n.factorization p + 1)) =
      2 ^ (padicValNat 2 n + 1) *
        ∏ p ∈ residualVertices h, p ^ n.factorization p := by
  have hBsubset : binaryVertices h ⊆ n.primeFactors.erase 2 := by
    intro p hp
    exact (Finset.mem_filter.mp
      (binaryVertices_subset_simpleVertices h hp)).1
  have hsuccsplit :
      (∏ p ∈ residualVertices h, (p ^ n.factorization p + 1)) *
          (∏ u ∈ binaryVertices h, (u ^ n.factorization u + 1)) =
        ∏ p ∈ n.primeFactors.erase 2,
          (p ^ n.factorization p + 1) := by
    simpa only [residualVertices] using
      (Finset.prod_sdiff hBsubset
        (f := fun p ↦ p ^ n.factorization p + 1))
  have hlabelsplit :
      (∏ p ∈ residualVertices h, p ^ n.factorization p) *
          (∏ u ∈ binaryVertices h, u ^ n.factorization u) =
        ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p := by
    simpa only [residualVertices] using
      (Finset.prod_sdiff hBsubset
        (f := fun p ↦ p ^ n.factorization p))
  have hglobal :=
    Erdos1052.GlobalOddIdentity.global_odd_row_product_identity h
  change binarySeed n *
      (∏ p ∈ n.primeFactors.erase 2,
        (p ^ n.factorization p + 1)) =
    2 ^ (padicValNat 2 n + 1) *
      ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p at hglobal
  have hseed := binary_seed_product_decomposition h
  have hforest := binary_forest_product_identity h
  let BL := ∏ u ∈ binaryVertices h, u ^ n.factorization u
  let BS := ∏ u ∈ binaryVertices h, (u ^ n.factorization u + 1)
  let RL := ∏ p ∈ residualVertices h, p ^ n.factorization p
  let RS := ∏ p ∈ residualVertices h, (p ^ n.factorization p + 1)
  let RP := binaryRootProduct h
  let D0 := directSeedTransfer h
  let D1 := binaryTransfer h
  let C := ∑ u ∈ binaryVertices h, simpleCost n u
  change RS * BS =
    ∏ p ∈ n.primeFactors.erase 2,
      (p ^ n.factorization p + 1) at hsuccsplit
  change RL * BL =
    ∏ p ∈ n.primeFactors.erase 2, p ^ n.factorization p at hlabelsplit
  change binarySeed n = RP * D0 at hseed
  change RP * BS = 2 ^ C * D1 * BL at hforest
  have hcore : (2 ^ C * D0 * D1 * BL) * RS =
      (2 ^ (padicValNat 2 n + 1) * BL) * RL := by
    calc
      (2 ^ C * D0 * D1 * BL) * RS =
          D0 * (2 ^ C * D1 * BL) * RS := by ac_rfl
      _ = D0 * (RP * BS) * RS := by rw [← hforest]
      _ = (RP * D0) * (RS * BS) := by ac_rfl
      _ = binarySeed n * (RS * BS) := by rw [hseed]
      _ = binarySeed n *
          (∏ p ∈ n.primeFactors.erase 2,
            (p ^ n.factorization p + 1)) := by rw [hsuccsplit]
      _ = 2 ^ (padicValNat 2 n + 1) *
          ∏ p ∈ n.primeFactors.erase 2,
            p ^ n.factorization p := hglobal
      _ = 2 ^ (padicValNat 2 n + 1) * (RL * BL) := by
        rw [hlabelsplit]
      _ = (2 ^ (padicValNat 2 n + 1) * BL) * RL := by ac_rfl
  have hBL_ne : BL ≠ 0 := by
    exact Erdos1052.GlobalOddIdentity.ppart_ne_zero
      (fun p hp ↦ Finset.mem_of_mem_erase (hBsubset hp))
  apply Nat.eq_of_mul_eq_mul_left (Nat.pos_of_ne_zero hBL_ne)
  calc
    BL * (2 ^ C * D0 * D1 * RS) = (2 ^ C * D0 * D1 * BL) * RS := by
      ac_rfl
    _ = (2 ^ (padicValNat 2 n + 1) * BL) * RL := hcore
    _ = BL * (2 ^ (padicValNat 2 n + 1) * RL) := by ac_rfl

theorem binaryTransfer_ne_zero {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) : binaryTransfer h ≠ 0 := by
  rw [binaryTransfer]
  exact Finset.prod_ne_zero_iff.mpr fun u hu ↦ by
    intro hz
    have hodd := simpleExternal_odd (u := u) h
    rw [hz] at hodd
    exact Nat.not_odd_zero hodd

theorem binaryTransfer_factorization_two_eq_zero {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (binaryTransfer h).factorization 2 = 0 := by
  rw [binaryTransfer, Nat.factorization_prod_apply]
  · apply Finset.sum_eq_zero
    intro u hu
    exact Nat.factorization_eq_zero_of_not_dvd
      (simpleExternal_odd (u := u) h).not_two_dvd_nat
  · intro u hu hz
    have hodd := simpleExternal_odd (u := u) h
    rw [hz] at hodd
    exact Nat.not_odd_zero hodd

/-- Exact dyadic conservation after removing the binary-reachable simple
forest.  The binary costs plus the residual successor valuations exhaust the
global budget `padicValNat 2 n + 1`. -/
theorem exact_residual_dyadic_conservation {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    (∑ u ∈ binaryVertices h, simpleCost n u) +
        (∑ p ∈ residualVertices h,
          (p ^ n.factorization p + 1).factorization 2) =
      padicValNat 2 n + 1 := by
  let C := ∑ u ∈ binaryVertices h, simpleCost n u
  let RS := ∏ p ∈ residualVertices h, (p ^ n.factorization p + 1)
  let RL := ∏ p ∈ residualVertices h, p ^ n.factorization p
  let D0 := directSeedTransfer h
  let D1 := binaryTransfer h
  have hD0_ne : D0 ≠ 0 := by
    intro hz
    have hodd := directSeedTransfer_odd h
    change Odd D0 at hodd
    rw [hz] at hodd
    exact Nat.not_odd_zero hodd
  have hD1_ne : D1 ≠ 0 := binaryTransfer_ne_zero h
  have hD0_fac : D0.factorization 2 = 0 :=
    Nat.factorization_eq_zero_of_not_dvd
      (directSeedTransfer_odd h).not_two_dvd_nat
  have hD1_fac : D1.factorization 2 = 0 :=
    binaryTransfer_factorization_two_eq_zero h
  have hres_subset : residualVertices h ⊆ n.primeFactors.erase 2 :=
    Finset.sdiff_subset
  have hsucc_ne : ∀ p ∈ residualVertices h,
      p ^ n.factorization p + 1 ≠ 0 := by
    intro p hp
    positivity
  have hlabel_ne : ∀ p ∈ residualVertices h,
      p ^ n.factorization p ≠ 0 := by
    intro p hp
    have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase (hres_subset hp))
    exact pow_ne_zero _ hpPrime.ne_zero
  have hRS_ne : RS ≠ 0 := Finset.prod_ne_zero_iff.mpr hsucc_ne
  have hRL_ne : RL ≠ 0 := Finset.prod_ne_zero_iff.mpr hlabel_ne
  have hRS_fac : RS.factorization 2 =
      ∑ p ∈ residualVertices h,
        (p ^ n.factorization p + 1).factorization 2 :=
    Nat.factorization_prod_apply hsucc_ne
  have hRL_fac : RL.factorization 2 = 0 := by
    rw [Nat.factorization_prod_apply hlabel_ne]
    apply Finset.sum_eq_zero
    intro p hp
    have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase (hres_subset hp))
    have hp_ne_two : p ≠ 2 := (Finset.mem_erase.mp (hres_subset hp)).1
    exact Nat.factorization_eq_zero_of_not_dvd
      ((hpPrime.odd_of_ne_two hp_ne_two).pow
        (n := n.factorization p)).not_two_dvd_nat
  have hbalance := exact_residual_product_balance h
  change 2 ^ C * D0 * D1 * RS =
    2 ^ (padicValNat 2 n + 1) * RL at hbalance
  have hfac := congrArg (fun m : ℕ ↦ m.factorization 2) hbalance
  have hpowC_ne : 2 ^ C ≠ 0 := by norm_num
  have hpowA_ne : 2 ^ (padicValNat 2 n + 1) ≠ 0 := by norm_num
  have hpowC_fac : (2 ^ C).factorization 2 = C :=
    Nat.factorization_pow_self Nat.prime_two
  have hpowA_fac : (2 ^ (padicValNat 2 n + 1)).factorization 2 =
      padicValNat 2 n + 1 :=
    Nat.factorization_pow_self Nat.prime_two
  rw [Nat.factorization_mul
        (mul_ne_zero (mul_ne_zero hpowC_ne hD0_ne) hD1_ne) hRS_ne,
      Nat.factorization_mul (mul_ne_zero hpowC_ne hD0_ne) hD1_ne,
      Nat.factorization_mul hpowC_ne hD0_ne,
      Nat.factorization_mul hpowA_ne hRL_ne,
      Finsupp.add_apply, Finsupp.add_apply, Finsupp.add_apply,
      Finsupp.add_apply,
      hpowC_fac, hpowA_fac, hD0_fac, hD1_fac, hRS_fac, hRL_fac] at hfac
  simpa only [C, add_zero, zero_add] using hfac

/-- Exact exponent of a prime in the actual binary transfer. -/
noncomputable def binaryTransferExponent {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (q : ℕ) : ℕ :=
  (binaryTransfer h).factorization q

theorem prime_pow_binaryTransferExponent_dvd {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hqPrime : q.Prime) :
    q ^ binaryTransferExponent h q ∣ binaryTransfer h := by
  exact (hqPrime.pow_dvd_iff_le_factorization
    (binaryTransfer_ne_zero h)).mpr le_rfl

/-- Automatic receiver cut at the exact exponent carried by the actual binary
transfer.  The former selected-divisibility hypothesis is discharged by prime
factorisation. -/
theorem receiver_power_cut_of_binary_transfer
    {n q : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (hqPrime : q.Prime) :
    2 ^ (∑ u ∈ binaryVertices h, simpleCost n u) *
        q ^ binaryTransferExponent h q <
      2 * ∏ r ∈ binaryRoots h, r ^ n.factorization r := by
  apply receiver_power_cut_of_binary_reachable_forest
    h q (binaryTransferExponent h q)
  simpa only [binaryTransfer] using
    prime_pow_binaryTransferExponent_dvd h hqPrime

/-- End-to-end use of the unitary-perfect bridge for the canonical actual
simple-row forest.  Unique parentage, acyclicity, parent membership, the full
dyadic costs, and local factorisation are now proved rather than assumed.  The
remaining input is the selected receiver divisibility through the external
cofactors. -/
theorem receiver_power_cut_of_actual_simple_forest
    {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n) (q T : ℕ)
    (hselected_dvd : q ^ T ∣
      ∏ u ∈ simpleVertices n, simpleExternal h u) :
    2 ^ (∑ u ∈ simpleVertices n, simpleCost n u) * q ^ T <
      2 * ∏ r ∈ simpleRoots h, r ^ n.factorization r := by
  apply Erdos1052UnitaryForestBridge.receiver_power_cut_of_unitary_perfect
    h (simpleVertices n) (simpleRoots h) (simpleSupplier h)
    (simpleCost n) (simpleExternal h) q T
  · intro u hu
    exact (Finset.mem_filter.mp hu).1
  · exact simpleRoots_subset_vertices h
  · intro v hv
    exact simpleSupplier_mem_vertices_of_nonroot h hv
  · intro u hu
    exact simple_forest_local_factorization h
  · exact hselected_dvd

end Erdos1052ActualSimpleForest

#print axioms Erdos1052ActualSimpleForest.simple_odd_prime_total_supplier_valuation
#print axioms Erdos1052ActualSimpleForest.simple_odd_prime_has_unique_supplier
#print axioms Erdos1052ActualSimpleForest.simpleSupplier_mem_vertices_of_nonroot
#print axioms Erdos1052ActualSimpleForest.simple_prime_lt_supplier_of_nonroot
#print axioms Erdos1052ActualSimpleForest.mem_binaryRoots_iff_simple_and_dvd_even_successor
#print axioms Erdos1052ActualSimpleForest.binarySupplier_mem_vertices_of_nonroot
#print axioms Erdos1052ActualSimpleForest.binary_prime_lt_supplier_of_nonroot
#print axioms Erdos1052ActualSimpleForest.binary_child_mem_vertices
#print axioms Erdos1052ActualSimpleForest.binary_children_eq_simple_children
#print axioms Erdos1052ActualSimpleForest.simple_child_product_dvd_successor
#print axioms Erdos1052ActualSimpleForest.two_pow_mul_simple_child_product_dvd_successor
#print axioms Erdos1052ActualSimpleForest.simpleExternal_odd
#print axioms Erdos1052ActualSimpleForest.simple_forest_local_factorization
#print axioms Erdos1052ActualSimpleForest.odd_prime_dvd_simpleExternal_is_repeated
#print axioms Erdos1052ActualSimpleForest.prime_dvd_simpleExternal_is_repeated
#print axioms Erdos1052ActualSimpleForest.simpleExternal_primeFactors_subset_repeated
#print axioms Erdos1052ActualSimpleForest.binary_forest_local_factorization
#print axioms Erdos1052ActualSimpleForest.receiver_power_cut_of_binary_reachable_forest
#print axioms Erdos1052ActualSimpleForest.binarySeed_odd
#print axioms Erdos1052ActualSimpleForest.binaryRootProduct_dvd_binarySeed
#print axioms Erdos1052ActualSimpleForest.binary_seed_product_decomposition
#print axioms Erdos1052ActualSimpleForest.directSeedTransfer_odd
#print axioms Erdos1052ActualSimpleForest.prime_dvd_directSeedTransfer_is_repeated
#print axioms Erdos1052ActualSimpleForest.directSeedTransfer_primeFactors_subset_repeated
#print axioms Erdos1052ActualSimpleForest.binary_forest_product_identity
#print axioms Erdos1052ActualSimpleForest.exact_residual_product_balance
#print axioms Erdos1052ActualSimpleForest.binaryTransfer_ne_zero
#print axioms Erdos1052ActualSimpleForest.binaryTransfer_factorization_two_eq_zero
#print axioms Erdos1052ActualSimpleForest.exact_residual_dyadic_conservation
#print axioms Erdos1052ActualSimpleForest.prime_pow_binaryTransferExponent_dvd
#print axioms Erdos1052ActualSimpleForest.receiver_power_cut_of_binary_transfer
#print axioms Erdos1052ActualSimpleForest.receiver_power_cut_of_actual_simple_forest
