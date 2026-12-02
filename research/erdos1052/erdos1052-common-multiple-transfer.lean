import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic
import OMAReductions.R_Erdos1052_erdos_1052_R1

/-! Lower bounds on the binary transfer of a unitary perfect number from partial supply data. -/

namespace Erdos1052.CommonMultipleTransfer

open scoped BigOperators
open OMA.R_Erdos1052_erdos_1052_R1 (card_odd_primeFactors_le prod_eq_two_mul)

/-- A common odd multiple of several exponents supplies their seed lcm. -/
theorem seed_lcm_dvd (exponents : Finset ℕ) (c : ℕ)
    (common : ∀ a ∈ exponents, ∃ m : ℕ, Odd m ∧ c = a * m) :
    exponents.lcm (fun a => (2 : ℕ) ^ a + 1) ∣ 2 ^ c + 1 := by
  apply Finset.lcm_dvd
  intro a ha
  obtain ⟨m, hm, rfl⟩ := common a ha
  simpa only [one_pow, pow_mul] using hm.nat_add_dvd_pow_add_pow (2 ^ a) 1

/-- The finite-product comparison when only the rows in `active` still supply copies. -/
theorem projection_identity {α : Type*} [DecidableEq α]
    (active omitted : Finset α) (input : ℚ) (row successor : α → ℚ)
    (disjoint : Disjoint active omitted)
    (row_pos : ∀ p ∈ active ∪ omitted, 0 < row p)
    (successor_pos : ∀ p ∈ omitted, 0 < successor p) :
    (input * (∏ p ∈ active ∪ omitted, successor p) /
        (∏ p ∈ active ∪ omitted, row p)) * (∏ p ∈ omitted, row p / successor p) =
      input * (∏ p ∈ active, successor p) / (∏ p ∈ active, row p) := by
  have active_pos : 0 < ∏ p ∈ active, row p :=
    Finset.prod_pos fun p hp => row_pos p (Finset.mem_union_left _ hp)
  have omitted_pos : 0 < ∏ p ∈ omitted, row p :=
    Finset.prod_pos fun p hp => row_pos p (Finset.mem_union_right _ hp)
  have output_pos : 0 < ∏ p ∈ omitted, successor p :=
    Finset.prod_pos successor_pos
  rw [Finset.prod_union disjoint, Finset.prod_union disjoint, Finset.prod_div_distrib]
  field_simp [active_pos.ne', omitted_pos.ne', output_pos.ne']

/-- Each omitted odd row contributes a factor of at least `3 / 2` when its
recorded odd output divides its successor. This theorem uses the size consequence
of that divisibility, `successor p ≤ (row p + 1) / 2`. -/
theorem projection_lower_bound {α : Type*} [DecidableEq α]
    (active omitted : Finset α) (input : ℚ) (row successor : α → ℚ)
    (disjoint : Disjoint active omitted) (input_nonneg : 0 ≤ input)
    (row_ge : ∀ p ∈ active ∪ omitted, 3 ≤ row p)
    (successor_pos : ∀ p ∈ active ∪ omitted, 0 < successor p)
    (successor_le : ∀ p ∈ omitted, successor p ≤ (row p + 1) / 2) :
    (input * (∏ p ∈ active ∪ omitted, successor p) /
        (∏ p ∈ active ∪ omitted, row p)) * (3 / 2 : ℚ) ^ omitted.card ≤
      input * (∏ p ∈ active, successor p) / (∏ p ∈ active, row p) := by
  have row_pos p hp : 0 < row p := lt_of_lt_of_le (by norm_num) (row_ge p hp)
  rw [← projection_identity active omitted input row successor disjoint row_pos
    (fun p hp => successor_pos p (Finset.mem_union_right _ hp))]
  apply mul_le_mul_of_nonneg_left
  · rw [← Finset.prod_const]
    exact Finset.prod_le_prod (fun _ _ => by norm_num) fun p hp => by
      apply (le_div_iff₀ (successor_pos p (Finset.mem_union_right _ hp))).2
      linarith [successor_le p hp, row_ge p (Finset.mem_union_right _ hp)]
  · exact div_nonneg (mul_nonneg input_nonneg (Finset.prod_pos successor_pos).le)
      (Finset.prod_pos row_pos).le

/-- Simple rows reached by following supplies from a chosen divisor of the binary seed. -/
inductive Reached (n seed : ℕ) (vertices : Finset ℕ) : ℕ → Prop where
  | root {p} : p ∈ vertices → n.factorization p = 1 → p ∣ seed → Reached n seed vertices p
  | child {p q} : Reached n seed vertices p → q ∈ vertices → n.factorization q = 1 →
      q ∣ 1 + p → Reached n seed vertices q

private theorem Reached.mem_and_simple {n seed p : ℕ} {vertices : Finset ℕ}
    (h : Reached n seed vertices p) : p ∈ vertices ∧ n.factorization p = 1 := by
  cases h with
  | root hp hsimple _ => exact ⟨hp, hsimple⟩
  | child _ hp hsimple _ => exact ⟨hp, hsimple⟩

noncomputable def selectedRows (n seed : ℕ) (vertices : Finset ℕ) : Finset ℕ := by
  classical exact vertices.filter (Reached n seed vertices)

@[simp] theorem mem_selectedRows {n seed p : ℕ} {vertices : Finset ℕ} :
    p ∈ selectedRows n seed vertices ↔ Reached n seed vertices p := by
  classical
  simp only [selectedRows, Finset.mem_filter]
  exact ⟨And.right, fun h => ⟨h.mem_and_simple.1, h⟩⟩

private noncomputable def selectedSupply (n seed : ℕ) (vertices : Finset ℕ) : ℕ :=
  seed * ∏ p ∈ selectedRows n seed vertices, (1 + p)

private theorem selectedSupply_ne_zero {n seed : ℕ} {vertices : Finset ℕ} (h : seed ≠ 0) :
    selectedSupply n seed vertices ≠ 0 := by
  exact mul_ne_zero h (Finset.prod_ne_zero_iff.mpr fun p _ => by omega)

private theorem reached_dvd_supply {n seed p : ℕ} {vertices : Finset ℕ}
    (h : Reached n seed vertices p) : p ∣ selectedSupply n seed vertices := by
  cases h with
  | root _ _ hp => exact dvd_mul_of_dvd_left hp _
  | child hparent _ _ hp =>
      exact dvd_mul_of_dvd_right (hp.trans (Finset.dvd_prod_of_mem _
        (mem_selectedRows.mpr hparent))) _

private theorem reached_of_dvd_supply {n seed p : ℕ} {vertices : Finset ℕ}
    (hp : p.Prime) (hpv : p ∈ vertices) (hs : n.factorization p = 1)
    (h : p ∣ selectedSupply n seed vertices) : Reached n seed vertices p := by
  rcases hp.dvd_mul.mp h with h | h
  · exact .root hpv hs h
  · obtain ⟨q, hq, hdiv⟩ := (Prime.dvd_finsetProd_iff hp.prime _).mp h
    exact .child (mem_selectedRows.mp hq) hpv hs hdiv

private theorem selectedSupply_dvd {n seed : ℕ} {vertices : Finset ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (h2 : 2 ∈ n.primeFactors)
    (hseed : seed ∣ 1 + 2 ^ n.factorization 2)
    (hvertices : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2) :
    selectedSupply n seed vertices ∣ 2 * n := by
  classical
  let successor := fun p : ℕ => 1 + p ^ n.factorization p
  have hsub : selectedRows n seed vertices ⊆ n.primeFactors.erase 2 := by
    intro p hp
    obtain ⟨hpv, hs⟩ := (mem_selectedRows.mp hp).mem_and_simple
    obtain ⟨hprime, hne⟩ := hvertices p hpv
    apply Finset.mem_erase.mpr
    exact ⟨hne, Nat.mem_primeFactors.mpr
      ⟨hprime, (hprime.dvd_iff_one_le_factorization hn.2.ne').mpr (by omega), hn.2.ne'⟩⟩
  have hrows : (∏ p ∈ selectedRows n seed vertices, (1 + p)) =
      ∏ p ∈ selectedRows n seed vertices, successor p := by
    apply Finset.prod_congr rfl
    intro p hp
    simp [successor, (mem_selectedRows.mp hp).mem_and_simple.2]
  change seed * _ ∣ 2 * n
  rw [hrows, ← prod_eq_two_mul hn, ← Finset.mul_prod_erase n.primeFactors successor h2]
  exact mul_dvd_mul hseed (Finset.prod_dvd_prod_of_subset _ _ _ hsub)

private theorem supply_factorization_le {n seed p : ℕ} {vertices : Finset ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (h2 : 2 ∈ n.primeFactors)
    (hseed : seed ∣ 1 + 2 ^ n.factorization 2)
    (hvertices : ∀ q ∈ vertices, q.Prime ∧ q ≠ 2) (hp : p ∈ vertices) :
    (selectedSupply n seed vertices).factorization p ≤ n.factorization p := by
  have hz : seed ≠ 0 := by intro hz; simp [hz] at hseed
  have hle := (Nat.factorization_le_iff_dvd (selectedSupply_ne_zero hz)
      (Nat.mul_ne_zero (by decide : 2 ≠ 0) hn.2.ne')).2
      (selectedSupply_dvd hn h2 hseed hvertices) p
  simpa [Nat.factorization_mul (by decide : 2 ≠ 0) hn.2.ne',
    Nat.prime_two.factorization, (hvertices p hp).2] using hle

def primePart (vertices : Finset ℕ) (value : ℕ) : ℕ :=
  ∏ p ∈ vertices, p ^ value.factorization p

private theorem primePart_pos {vertices : Finset ℕ} {value : ℕ}
    (hvertices : ∀ p ∈ vertices, p.Prime) : 0 < primePart vertices value :=
  Finset.prod_pos fun p hp => pow_pos (hvertices p hp).pos _

private theorem primePart_mul (vertices : Finset ℕ) {x y : ℕ} (hx : x ≠ 0) (hy : y ≠ 0) :
    primePart vertices (x * y) = primePart vertices x * primePart vertices y := by
  simp only [primePart, Nat.factorization_mul hx hy, Finsupp.add_apply, pow_add,
    Finset.prod_mul_distrib]

private theorem primePart_prod {α : Type*} (vertices : Finset ℕ) (rows : Finset α) (f : α → ℕ)
    (hf : ∀ p ∈ rows, f p ≠ 0) :
    primePart vertices (∏ p ∈ rows, f p) = ∏ p ∈ rows, primePart vertices (f p) := by
  classical
  induction rows using Finset.induction_on with
  | empty => simp [primePart]
  | @insert p rows hpin hIH =>
      rw [Finset.prod_insert hpin, Finset.prod_insert hpin,
        primePart_mul vertices (hf p (Finset.mem_insert_self _ _))
          (Finset.prod_ne_zero_iff.mpr fun q hq => hf q (Finset.mem_insert_of_mem hq)),
        hIH fun q hq => hf q (Finset.mem_insert_of_mem hq)]

private theorem primePart_dvd (vertices : Finset ℕ) {value : ℕ} (h : value ≠ 0) :
    primePart vertices value ∣ value := by
  have heq : (∏ p ∈ vertices ∩ value.primeFactors, p ^ value.factorization p) =
      primePart vertices value := by
    apply Finset.prod_subset Finset.inter_subset_left
    intro p hp hpn
    have hpf : p ∉ value.primeFactors := fun hmem => hpn (Finset.mem_inter.mpr ⟨hp, hmem⟩)
    have hf := Finsupp.notMem_support_iff.mp (Nat.support_factorization value ▸ hpf)
    simp [hf]
  rw [← heq]
  exact (Finset.prod_dvd_prod_of_subset _ _ (fun p => p ^ value.factorization p)
    Finset.inter_subset_right).trans (dvd_of_eq (Nat.prod_primeFactors_pow_factorization h).symm)

/-- The selected transfer counts repeated-prime copies and discards the simple rows. -/
noncomputable def selectedTransfer (n seed : ℕ) (vertices : Finset ℕ) : ℕ :=
  primePart (vertices.filter fun p => 2 ≤ n.factorization p) (selectedSupply n seed vertices)

private theorem seed_ne_zero {n seed : ℕ} (hseed : seed ∣ 1 + 2 ^ n.factorization 2) : seed ≠ 0 := by
  intro hz
  simp [hz] at hseed

private theorem selectedSupply_part_eq {n seed : ℕ} {vertices : Finset ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (h2 : 2 ∈ n.primeFactors)
    (hseed : seed ∣ 1 + 2 ^ n.factorization 2)
    (hvertices : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2) :
    primePart vertices (selectedSupply n seed vertices) =
      (∏ p ∈ selectedRows n seed vertices, p) * selectedTransfer n seed vertices := by
  classical
  let active := selectedRows n seed vertices
  let supply := selectedSupply n seed vertices
  have hsub : active ⊆ vertices := fun _ hp => (mem_selectedRows.mp hp).mem_and_simple.1
  have hzero := selectedSupply_ne_zero (n := n) (vertices := vertices) (seed_ne_zero hseed)
  have hactive : ∀ p ∈ active, supply.factorization p = 1 := by
    intro p hp
    have hr := mem_selectedRows.mp hp
    have hl := supply_factorization_le hn h2 hseed hvertices (hsub hp)
    have hpos := (hvertices p (hsub hp)).1.factorization_pos_of_dvd hzero (reached_dvd_supply hr)
    have hsimple := hr.mem_and_simple.2
    change (selectedSupply n seed vertices).factorization p = 1
    omega
  have hrest : (∏ p ∈ vertices \ active, p ^ supply.factorization p) =
      selectedTransfer n seed vertices := by
    change (∏ p ∈ vertices \ active, p ^ supply.factorization p) =
      ∏ p ∈ vertices.filter (fun p => 2 ≤ n.factorization p), p ^ supply.factorization p
    have hrep : vertices.filter (fun p => 2 ≤ n.factorization p) ⊆ vertices \ active := by
      intro p hp
      obtain ⟨hpv, hrep⟩ := Finset.mem_filter.mp hp
      exact Finset.mem_sdiff.mpr ⟨hpv, fun ha => by
        have := (mem_selectedRows.mp ha).mem_and_simple.2
        omega⟩
    symm
    apply Finset.prod_subset hrep
    intro p hp hpn
    obtain ⟨hpv, hpa⟩ := Finset.mem_sdiff.mp hp
    have hl := supply_factorization_le hn h2 hseed hvertices hpv
    have hs : ¬2 ≤ n.factorization p := fun h => hpn (Finset.mem_filter.mpr ⟨hpv, h⟩)
    have hnot : supply.factorization p = 0 := by
      change (selectedSupply n seed vertices).factorization p = 0
      by_contra hne
      have hsimple : n.factorization p = 1 := by omega
      have hdiv := ((hvertices p hpv).1.dvd_iff_one_le_factorization hzero).mpr (by omega)
      exact hpa (mem_selectedRows.mpr (reached_of_dvd_supply (hvertices p hpv).1 hpv hsimple hdiv))
    simp [hnot]
  change (∏ p ∈ vertices, p ^ supply.factorization p) = _
  rw [← Finset.prod_sdiff hsub, hrest, mul_comm]
  exact congrArg (· * selectedTransfer n seed vertices)
    (Finset.prod_congr rfl fun p hp => by simp [hactive p hp])

/-- Full binary transfer uses the entire binary seed and all reachable simple odd rows. -/
noncomputable def binaryTransfer (n : ℕ) : ℕ :=
  selectedTransfer n (1 + 2 ^ n.factorization 2) (n.primeFactors.erase 2)

private theorem mem_oddRows {n p : ℕ} (hn : n ≠ 0) (hp : p.Prime) (hp2 : p ≠ 2)
    (hfactor : 1 ≤ n.factorization p) : p ∈ n.primeFactors.erase 2 :=
  Finset.mem_erase.mpr ⟨hp2, Nat.mem_primeFactors.mpr
    ⟨hp, (hp.dvd_iff_one_le_factorization hn).mpr hfactor, hn⟩⟩

theorem selectedTransfer_dvd_binaryTransfer {n seed : ℕ} {vertices : Finset ℕ} (hn : n ≠ 0)
    (hseed : seed ∣ 1 + 2 ^ n.factorization 2)
    (hvertices : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2) :
    selectedTransfer n seed vertices ∣ binaryTransfer n := by
  classical
  let fullSeed := 1 + 2 ^ n.factorization 2
  let fullVertices := n.primeFactors.erase 2
  have hreach {p} (hp : Reached n seed vertices p) : Reached n fullSeed fullVertices p := by
    induction hp with
    | root hp hsimple hs =>
        obtain ⟨hprime, hne⟩ := hvertices _ hp
        exact .root (mem_oddRows hn hprime hne (by omega)) hsimple (hs.trans hseed)
    | child _ hq hsimple hs ih =>
        obtain ⟨hprime, hne⟩ := hvertices _ hq
        exact .child ih (mem_oddRows hn hprime hne (by omega)) hsimple hs
  have hsub : selectedRows n seed vertices ⊆ selectedRows n fullSeed fullVertices :=
    fun _ hp => mem_selectedRows.mpr (hreach (mem_selectedRows.mp hp))
  have hsupply : selectedSupply n seed vertices ∣ selectedSupply n fullSeed fullVertices :=
    mul_dvd_mul hseed (Finset.prod_dvd_prod_of_subset _ _ _ hsub)
  have hle := (Nat.factorization_le_iff_dvd (selectedSupply_ne_zero (seed_ne_zero hseed))
    (selectedSupply_ne_zero (by simp [fullSeed]))).mpr hsupply
  have hrep : vertices.filter (fun p => 2 ≤ n.factorization p) ⊆
      fullVertices.filter (fun p => 2 ≤ n.factorization p) := by
    intro p hp
    obtain ⟨hpv, hfactor⟩ := Finset.mem_filter.mp hp
    obtain ⟨hprime, hne⟩ := hvertices p hpv
    exact Finset.mem_filter.mpr ⟨mem_oddRows hn hprime hne (by omega), hfactor⟩
  change (∏ p ∈ vertices.filter (fun p => 2 ≤ n.factorization p),
      p ^ (selectedSupply n seed vertices).factorization p) ∣
    ∏ p ∈ fullVertices.filter (fun p => 2 ≤ n.factorization p),
      p ^ (selectedSupply n fullSeed fullVertices).factorization p
  exact (Finset.prod_dvd_prod_of_dvd _ _ fun p _ => Nat.pow_dvd_pow p (hle p)).trans
    (Finset.prod_dvd_prod_of_subset _ _ _ hrep)

private theorem primePart_successor_half {vertices : Finset ℕ} {p : ℕ}
    (hp : p.Prime) (hp2 : p ≠ 2)
    (hvertices : ∀ q ∈ vertices, q.Prime ∧ q ≠ 2) :
    (primePart vertices (1 + p) : ℚ) ≤ ((p : ℚ) + 1) / 2 := by
  have hodd : ¬2 ∣ primePart vertices (1 + p) := by
    intro h
    obtain ⟨q, hq, hdiv⟩ := (Prime.dvd_finsetProd_iff Nat.prime_two.prime _).mp h
    exact (hvertices q hq).2 ((Nat.prime_dvd_prime_iff_eq Nat.prime_two (hvertices q hq).1).mp
      (Nat.prime_two.dvd_of_dvd_pow hdiv)).symm
  have htwo : 2 ∣ 1 + p := by
    simpa [add_comm] using even_iff_two_dvd.mp (hp.odd_of_ne_two hp2).add_one
  have hpart := primePart_dvd vertices (show 1 + p ≠ 0 by omega)
  have hmul := (Nat.prime_two.coprime_iff_not_dvd.mpr hodd).mul_dvd_of_dvd_of_dvd htwo hpart
  have hle := Nat.le_of_dvd (by omega : 0 < 1 + p) hmul
  have hcast : 2 * (primePart vertices (1 + p) : ℚ) ≤ 1 + (p : ℚ) := by exact_mod_cast hle
  linarith

private theorem binary_row_mem {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    2 ∈ n.primeFactors := by
  by_contra h2
  have hndvd : ¬2 ∣ n := fun h => h2 (Nat.mem_primeFactors.mpr ⟨Nat.prime_two, h, hn.2.ne'⟩)
  have hfilter : n.primeFactors.filter (fun p => p ≠ 2) = n.primeFactors :=
    Finset.filter_true_of_mem fun p hp h => h2 (h ▸ hp)
  have hcard := card_odd_primeFactors_le hn
  rw [hfilter, padicValNat.eq_zero_of_not_dvd hndvd, zero_add] at hcard
  have hn1 : n = 1 := by
    by_cases hempty : n.primeFactors = ∅
    · simpa [hempty] using Nat.prod_primeFactors_pow_factorization hn.2.ne'
    · have hpos := Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hempty)
      obtain ⟨p, hp⟩ := Finset.card_eq_one.mp (by omega : n.primeFactors.card = 1)
      have hpow : n = p ^ n.factorization p := by
        simpa [hp] using Nat.prod_primeFactors_pow_factorization hn.2.ne'
      have hs := prod_eq_two_mul hn
      rw [hp, Finset.prod_singleton, ← hpow] at hs
      omega
  have hsum := hn.1
  simp [hn1, Erdos1052.properUnitaryDivisors] at hsum

/-- All simple odd rows downstream of the binary seed. -/
noncomputable def binaryRows (n : ℕ) : Finset ℕ :=
  selectedRows n (1 + 2 ^ n.factorization 2) (n.primeFactors.erase 2)

/-- The valuation of two contributed by the simple rows downstream of the seed. -/
noncomputable def binaryCost (n : ℕ) : ℕ :=
  ∑ p ∈ binaryRows n, (1 + p).factorization 2

private theorem binaryRows_simple {n p : ℕ} (hp : p ∈ binaryRows n) :
    p ∈ n.primeFactors.erase 2 ∧ n.factorization p = 1 :=
  (mem_selectedRows.mp hp).mem_and_simple

private theorem binarySupply_factorization_two {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    (selectedSupply n (1 + 2 ^ n.factorization 2) (n.primeFactors.erase 2)).factorization 2 =
      binaryCost n := by
  have ha := Nat.prime_two.factorization_pos_of_dvd hn.2.ne'
    (Nat.dvd_of_mem_primeFactors (binary_row_mem hn))
  have hseed : (1 + 2 ^ n.factorization 2).factorization 2 = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    simpa only [add_comm] using ((by decide : Even (2 : ℕ)).pow_of_ne_zero ha.ne').add_one.not_two_dvd_nat
  unfold selectedSupply binaryCost binaryRows
  rw [Nat.factorization_mul (by simp) (Finset.prod_ne_zero_iff.mpr fun p _ => by omega),
    Finsupp.add_apply, hseed, zero_add, Nat.factorization_prod_apply fun p _ => by omega]

/-- Cancelling all simple receiving primes gives the exact binary cost–transfer product. -/
theorem binary_transfer_product {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    (2 ^ binaryCost n * binaryTransfer n) * (∏ p ∈ binaryRows n, p) =
      (1 + 2 ^ n.factorization 2) * (∏ p ∈ binaryRows n, (1 + p)) := by
  let seed := 1 + 2 ^ n.factorization 2
  let vertices := n.primeFactors.erase 2
  let supply := selectedSupply n seed vertices
  have hpv : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2 := fun _ h =>
    ⟨Nat.prime_of_mem_primeFactors (Finset.mem_erase.mp h).2, (Finset.mem_erase.mp h).1⟩
  have h2 := binary_row_mem hn
  have hnSupply : supply ∣ 2 * n := selectedSupply_dvd hn h2 dvd_rfl hpv
  have hs0 : supply ≠ 0 := selectedSupply_ne_zero (show seed ≠ 0 by simp [seed])
  have hsub : supply.primeFactors ⊆ n.primeFactors := by
    intro p hp
    have hprime := Nat.prime_of_mem_primeFactors hp
    rcases hprime.dvd_mul.mp ((Nat.dvd_of_mem_primeFactors hp).trans hnSupply) with h | h
    · have hp2 := (Nat.prime_dvd_prime_iff_eq hprime Nat.prime_two).mp h
      simpa only [hp2] using h2
    · exact Nat.mem_primeFactors.mpr ⟨hprime, h, hn.2.ne'⟩
  have hQ : supply = 2 ^ supply.factorization 2 * primePart vertices supply := by
    calc
      supply = ∏ p ∈ supply.primeFactors, p ^ supply.factorization p :=
        Nat.prod_primeFactors_pow_factorization hs0
      _ = ∏ p ∈ n.primeFactors, p ^ supply.factorization p := by
        apply Finset.prod_subset hsub
        intro p _ hp
        have hf := Finsupp.notMem_support_iff.mp (Nat.support_factorization supply ▸ hp)
        simp [hf]
      _ = 2 ^ supply.factorization 2 * primePart vertices supply :=
        (Finset.mul_prod_erase n.primeFactors _ h2).symm
  have hsplit : primePart vertices supply =
      (∏ p ∈ binaryRows n, p) * binaryTransfer n :=
    selectedSupply_part_eq hn h2 dvd_rfl hpv
  have hcost : supply.factorization 2 = binaryCost n := binarySupply_factorization_two hn
  change _ = supply
  rw [hQ, hcost, hsplit]
  ac_rfl

theorem binaryCost_le {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    binaryCost n ≤ n.factorization 2 + 1 := by
  let seed := 1 + 2 ^ n.factorization 2
  let vertices := n.primeFactors.erase 2
  have hpv : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2 := fun _ h =>
    ⟨Nat.prime_of_mem_primeFactors (Finset.mem_erase.mp h).2, (Finset.mem_erase.mp h).1⟩
  have hdvd := selectedSupply_dvd (seed := seed) hn (binary_row_mem hn) dvd_rfl hpv
  have hs0 := selectedSupply_ne_zero (n := n) (vertices := vertices) (show seed ≠ 0 by simp [seed])
  have hle := (Nat.factorization_le_iff_dvd hs0 (Nat.mul_ne_zero (by decide) hn.2.ne')).2 hdvd 2
  rw [binarySupply_factorization_two hn, Nat.factorization_mul (by decide : 2 ≠ 0) hn.2.ne',
    Finsupp.add_apply, Nat.prime_two.factorization, Finsupp.single_eq_same, add_comm] at hle
  exact hle

/-- The binary cost and transfer place their product between consecutive powers of two.
The upper endpoint is strict whenever there is a repeated odd row. -/
theorem binary_transfer_window {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    let a := n.factorization 2
    let mass := 2 ^ binaryCost n * binaryTransfer n
    2 ^ a < mass ∧ mass ≤ 2 ^ (a + 1) ∧
      ((∃ p ∈ n.primeFactors, p ≠ 2 ∧ 2 ≤ n.factorization p) → mass < 2 ^ (a + 1)) := by
  classical
  let a := n.factorization 2
  let mass := 2 ^ binaryCost n * binaryTransfer n
  let active := binaryRows n
  let group := insert 2 active
  let rest := n.primeFactors \ group
  let denominator := ∏ p ∈ active, p
  let row := fun p : ℕ => p ^ n.factorization p
  let other := ∏ p ∈ rest, row p
  let otherSuccessors := ∏ p ∈ rest, (1 + row p)
  have h2 := binary_row_mem hn
  have hno2 : 2 ∉ active := fun h => (Finset.mem_erase.mp (binaryRows_simple h).1).1 rfl
  have hsub : group ⊆ n.primeFactors := by
    intro p hp
    rcases Finset.mem_insert.mp hp with rfl | hp
    · exact h2
    · exact (Finset.mem_erase.mp (binaryRows_simple hp).1).2
  have hpos : ∀ p ∈ n.primeFactors, 0 < p := fun _ h => (Nat.prime_of_mem_primeFactors h).pos
  have hden : 0 < denominator := Finset.prod_pos fun p hp => hpos p (hsub (Finset.mem_insert_of_mem hp))
  have hother : 0 < other := Finset.prod_pos fun p hp =>
    pow_pos (hpos p (Finset.mem_sdiff.mp hp).1) _
  have hrows : (∏ p ∈ active, row p) = denominator := by
    exact Finset.prod_congr rfl fun p hp => by simp [row, (binaryRows_simple hp).2]
  have hsuccessors : (∏ p ∈ active, (1 + row p)) = ∏ p ∈ active, (1 + p) := by
    exact Finset.prod_congr rfl fun p hp => by simp [row, (binaryRows_simple hp).2]
  have hpow : n = other * (2 ^ a * denominator) := by
    calc
      n = ∏ p ∈ n.primeFactors, row p := Nat.prod_primeFactors_pow_factorization hn.2.ne'
      _ = other * ∏ p ∈ group, row p := (Finset.prod_sdiff hsub).symm
      _ = _ := by
        change other * (∏ p ∈ insert 2 active, row p) = _
        rw [Finset.prod_insert hno2, hrows]
  have hsuccessorProd : 2 * n = otherSuccessors * (mass * denominator) := by
    calc
      2 * n = ∏ p ∈ n.primeFactors, (1 + row p) := (prod_eq_two_mul hn).symm
      _ = otherSuccessors * ∏ p ∈ group, (1 + row p) := (Finset.prod_sdiff hsub).symm
      _ = _ := by
        change otherSuccessors * (∏ p ∈ insert 2 active, (1 + row p)) = _
        rw [Finset.prod_insert hno2, hsuccessors]
        exact congrArg (otherSuccessors * ·) (binary_transfer_product hn).symm
  have hbalance : otherSuccessors * (mass * denominator) = other * (2 ^ (a + 1) * denominator) := by
    rw [← hsuccessorProd, hpow, pow_succ]
    ac_rfl
  have hmassPos : 0 < mass := by
    have hposTransfer : 0 < binaryTransfer n :=
      primePart_pos fun _ hp => Nat.prime_of_mem_primeFactors
        ((Finset.mem_erase.mp (Finset.mem_filter.mp hp).1).2)
    exact Nat.mul_pos (by positivity) hposTransfer
  have hlo : 2 ^ a < mass := by
    apply (mul_lt_mul_iff_of_pos_right hden).mp
    calc
      2 ^ a * denominator < (1 + 2 ^ a) * denominator :=
        (mul_lt_mul_iff_of_pos_right hden).mpr (by omega)
      _ ≤ (1 + 2 ^ a) * ∏ p ∈ active, (1 + p) :=
        Nat.mul_le_mul_left _ (Finset.prod_le_prod' fun p _ => by omega)
      _ = mass * denominator := (binary_transfer_product hn).symm
  have hle : other ≤ otherSuccessors := Finset.prod_le_prod' fun p _ => by omega
  have hup : mass ≤ 2 ^ (a + 1) := by
    have h := (Nat.mul_le_mul_right (mass * denominator) hle).trans_eq hbalance
    exact (mul_le_mul_iff_of_pos_right hden).mp ((mul_le_mul_iff_of_pos_left hother).mp h)
  refine ⟨hlo, hup, fun hrep => ?_⟩
  have hrest : rest.Nonempty := by
    obtain ⟨p, hpn, hp2, hpRep⟩ := hrep
    refine ⟨p, Finset.mem_sdiff.mpr ⟨hpn, ?_⟩⟩
    intro hh
    rcases Finset.mem_insert.mp hh with h | h
    · exact hp2 h
    · have := (binaryRows_simple h).2
      omega
  have hlt : other < otherSuccessors := Finset.prod_lt_prod_of_nonempty
    (fun p hp => pow_pos (hpos p (Finset.mem_sdiff.mp hp).1) _) (fun p _ => by omega) hrest
  have h := ((mul_lt_mul_iff_of_pos_right (Nat.mul_pos hmassPos hden)).mpr hlt).trans_eq hbalance
  exact (mul_lt_mul_iff_of_pos_right hden).mp ((mul_lt_mul_iff_of_pos_left hother).mp h)

/-- The binary cost and the ceiling binary logarithm of transfer add to the total dyadic budget. -/
theorem binaryCost_add_clog_transfer {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    binaryCost n + Nat.clog 2 (binaryTransfer n) = n.factorization 2 + 1 := by
  let C := binaryCost n
  let D := binaryTransfer n
  let a := n.factorization 2
  obtain ⟨hl, hu, _⟩ := binary_transfer_window hn
  change 2 ^ a < 2 ^ C * D at hl
  change 2 ^ C * D ≤ 2 ^ (a + 1) at hu
  have hC : C ≤ a + 1 := binaryCost_le hn
  have hupper : Nat.clog 2 D ≤ a + 1 - C := by
    have hsplit : 2 ^ C * 2 ^ (a + 1 - C) = 2 ^ (a + 1) := by
      rw [← pow_add, show C + (a + 1 - C) = a + 1 by omega]
    rw [← hsplit] at hu
    exact Nat.clog_le_of_le_pow ((mul_le_mul_iff_of_pos_left (pow_pos (by decide : 0 < (2 : ℕ)) C)).mp hu)
  have hlower : a + 1 - C ≤ Nat.clog 2 D := by
    by_cases hCa : C ≤ a
    · have hsplit : 2 ^ C * 2 ^ (a - C) = 2 ^ a := by
        rw [← pow_add, show C + (a - C) = a by omega]
      rw [← hsplit] at hl
      have hlt : 2 ^ (a - C) < D :=
        (mul_lt_mul_iff_of_pos_left (pow_pos (by decide : 0 < (2 : ℕ)) C)).mp hl
      have := (Nat.lt_clog_iff_pow_lt (by decide : 1 < (2 : ℕ))).mpr hlt
      omega
    · omega
  change C + Nat.clog 2 D = a + 1
  omega

/-- Binary transfer is trivial exactly when the odd part is squarefree. -/
theorem binaryTransfer_eq_one_iff {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    binaryTransfer n = 1 ↔ ∀ p ∈ n.primeFactors, p ≠ 2 → n.factorization p ≤ 1 := by
  constructor
  · intro hD p hp hp2
    by_contra hle
    have hc := binaryCost_add_clog_transfer hn
    rw [hD, Nat.clog_one_right, add_zero] at hc
    have hs := (binary_transfer_window hn).2.2 ⟨p, hp, hp2, by omega⟩
    rw [hD, mul_one, hc] at hs
    exact lt_irrefl _ hs
  · intro h
    have hempty : ((n.primeFactors.erase 2).filter (fun p => 2 ≤ n.factorization p)) = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro p hp
      obtain ⟨hpv, hrep⟩ := Finset.mem_filter.mp hp
      obtain ⟨hp2, hpn⟩ := Finset.mem_erase.mp hpv
      have := h p hpn hp2
      omega
    simp [binaryTransfer, selectedTransfer, primePart, hempty]

/-- The full binary transfer is at most the initial seed. -/
theorem binaryTransfer_le_seed {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n) :
    binaryTransfer n ≤ 1 + 2 ^ n.factorization 2 := by
  by_cases hc : binaryCost n = 0
  · have hempty : binaryRows n = ∅ := by
      by_contra hne
      obtain ⟨p, hp⟩ := Finset.nonempty_iff_ne_empty.mpr hne
      obtain ⟨hp2, hpn⟩ := Finset.mem_erase.mp (binaryRows_simple hp).1
      have hpo := (Nat.prime_of_mem_primeFactors hpn).odd_of_ne_two hp2
      have hval := Nat.prime_two.factorization_pos_of_dvd (by omega : 1 + p ≠ 0)
        (even_iff_two_dvd.mp hpo.one_add)
      have hle : (1 + p).factorization 2 ≤ binaryCost n :=
        Finset.single_le_sum (fun q _ => Nat.zero_le ((1 + q).factorization 2)) hp
      omega
    have hp := binary_transfer_product hn
    simp [hc, hempty] at hp
    exact hp.le
  · have hpow : 2 ≤ (2 : ℕ) ^ binaryCost n := by
      simpa only [pow_one] using Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ))
        (show 1 ≤ binaryCost n by omega)
    have hu := (binary_transfer_window hn).2.1
    have hcompare : 2 * binaryTransfer n ≤ 2 * 2 ^ n.factorization 2 := by
      calc
        2 * binaryTransfer n ≤ 2 ^ binaryCost n * binaryTransfer n :=
          Nat.mul_le_mul_right _ hpow
        _ ≤ 2 ^ (n.factorization 2 + 1) := hu
        _ = 2 * 2 ^ n.factorization 2 := by rw [pow_succ, mul_comm]
    have hs := (mul_le_mul_iff_of_pos_left (by decide : (0 : ℕ) < 2)).mp hcompare
    omega

/-- Integer spacing at an aligned cut. `input` is its binary input, `outside` is its
other input and omitted internal transfer, and `spill` is binary transfer outside the cut. -/
theorem perfect_power_input_gap {n L m K input outside spill : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n) (hm : 0 < m) (ha : n.factorization 2 = m * L)
    (hspill : 0 < spill) (hout : 0 < outside) (hK : Odd K)
    (hD : binaryTransfer n = input * spill) (hcut : input * outside = K ^ L) :
    (2 ^ m) ^ L < (2 ^ binaryCost n * spill) * (2 ^ m - 1) ^ L ∨
      (2 ^ m + 1) ^ L ≤ (1 + 2 ^ n.factorization 2) * outside := by
  let M := (2 : ℕ) ^ m
  have hEven : Even M := (by decide : Even (2 : ℕ)).pow_of_ne_zero hm.ne'
  have hNe : K ≠ M := fun h => hK.not_two_dvd_nat (even_iff_two_dvd.mp (h.symm ▸ hEven))
  by_cases hl : K < M
  · have hinput : input ≤ (M - 1) ^ L := by
      calc
        input = input * 1 := (mul_one _).symm
        _ ≤ input * outside := Nat.mul_le_mul_left input (show 1 ≤ outside from hout)
        _ = K ^ L := hcut
        _ ≤ (M - 1) ^ L := Nat.pow_le_pow_left (by omega) _
    exact Or.inl (calc
      M ^ L = 2 ^ n.factorization 2 := by rw [ha, pow_mul]
      _ < 2 ^ binaryCost n * binaryTransfer n := (binary_transfer_window hn).1
      _ = (2 ^ binaryCost n * spill) * input := by rw [hD]; ac_rfl
      _ ≤ (2 ^ binaryCost n * spill) * (M - 1) ^ L := Nat.mul_le_mul_left _ hinput)
  · have hinput : input ≤ 1 + 2 ^ n.factorization 2 := by
      calc
        input = input * 1 := (mul_one _).symm
        _ ≤ input * spill := Nat.mul_le_mul_left input (show 1 ≤ spill from hspill)
        _ = binaryTransfer n := hD.symm
        _ ≤ 1 + 2 ^ n.factorization 2 := binaryTransfer_le_seed hn
    exact Or.inr (calc
      (M + 1) ^ L ≤ K ^ L := Nat.pow_le_pow_left (by omega) _
      _ = input * outside := hcut.symm
      _ ≤ (1 + 2 ^ n.factorization 2) * outside := Nat.mul_le_mul_right _ hinput)

/-- Any set of certified odd vertices gives a lower bound for full binary transfer,
including a penalty for the rows that cannot be reached as simple rows. -/
theorem binaryTransfer_ge_projection {n seed : ℕ} {vertices : Finset ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n)
    (hseed : seed ∣ 1 + 2 ^ n.factorization 2)
    (hvertices : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2) :
    ((primePart vertices seed : ℚ) * (∏ p ∈ vertices, (primePart vertices (1 + p) : ℚ)) /
        (∏ p ∈ vertices, (p : ℚ))) *
        (3 / 2 : ℚ) ^ (vertices \ selectedRows n seed vertices).card ≤ (binaryTransfer n : ℚ) := by
  classical
  let active := selectedRows n seed vertices
  let omitted := vertices \ active
  have h2 := binary_row_mem hn
  have hsub : active ⊆ vertices := fun _ h => (mem_selectedRows.mp h).mem_and_simple.1
  have hV : active ∪ omitted = vertices := Finset.union_sdiff_of_subset hsub
  have hdis : Disjoint active omitted := Finset.disjoint_left.mpr fun _ hp ho =>
    (Finset.mem_sdiff.mp ho).2 hp
  have hrows : ∀ p ∈ active ∪ omitted, (3 : ℚ) ≤ p := by
    intro p hp
    obtain ⟨hprime, hne⟩ := hvertices p (hV ▸ hp)
    exact_mod_cast (show 3 ≤ p by have := hprime.two_le; omega)
  have hsuc : ∀ p ∈ active ∪ omitted, (0 : ℚ) < primePart vertices (1 + p) := by
    intro p _
    exact_mod_cast primePart_pos (value := 1 + p) fun q hq => (hvertices q hq).1
  have hhalf : ∀ p ∈ omitted, (primePart vertices (1 + p) : ℚ) ≤ ((p : ℚ) + 1) / 2 := by
    intro p hp
    obtain ⟨hprime, hne⟩ := hvertices p (Finset.mem_sdiff.mp hp).1
    exact primePart_successor_half hprime hne hvertices
  have hbound := projection_lower_bound active omitted (primePart vertices seed : ℚ)
      (fun p => (p : ℚ)) (fun p => (primePart vertices (1 + p) : ℚ))
      hdis (Nat.cast_nonneg _) hrows hsuc hhalf
  rw [hV] at hbound
  have hs : primePart vertices (selectedSupply n seed vertices) =
      primePart vertices seed * ∏ p ∈ active, primePart vertices (1 + p) := by
    unfold selectedSupply
    rw [primePart_mul vertices (seed_ne_zero hseed) (Finset.prod_ne_zero_iff.mpr fun p _ => by omega),
      primePart_prod vertices _ _ fun p _ => by omega]
  have hprod : (primePart vertices seed : ℚ) * (∏ p ∈ active, (primePart vertices (1 + p) : ℚ)) =
      (∏ p ∈ active, (p : ℚ)) * (selectedTransfer n seed vertices : ℚ) := by
    have hcast := congrArg (fun x : ℕ => (x : ℚ))
      (hs.symm.trans (selectedSupply_part_eq hn h2 hseed hvertices))
    push_cast at hcast
    exact hcast
  have hpos : (0 : ℚ) < ∏ p ∈ active, (p : ℚ) := by
    apply Finset.prod_pos
    intro p hp
    exact_mod_cast (hvertices p (hsub hp)).1.pos
  rw [hprod, mul_div_cancel_left₀ _ hpos.ne'] at hbound
  have hfullPos : 0 < binaryTransfer n :=
    primePart_pos fun _ hp => Nat.prime_of_mem_primeFactors
      ((Finset.mem_erase.mp (Finset.mem_filter.mp hp).1).2)
  exact hbound.trans (by
    exact_mod_cast Nat.le_of_dvd hfullPos (selectedTransfer_dvd_binaryTransfer hn.2.ne' hseed hvertices))

/-- The projection bound applied to the least common multiple of a finite collection of seeds. -/
theorem binaryTransfer_ge_commonMultiple {n : ℕ} {exponents vertices : Finset ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n)
    (hcommon : ∀ a ∈ exponents, ∃ m : ℕ, Odd m ∧ n.factorization 2 = a * m)
    (hvertices : ∀ p ∈ vertices, p.Prime ∧ p ≠ 2) :
    let seed := exponents.lcm (fun a => (2 : ℕ) ^ a + 1)
    ((primePart vertices seed : ℚ) * (∏ p ∈ vertices, (primePart vertices (1 + p) : ℚ)) /
        (∏ p ∈ vertices, (p : ℚ))) *
        (3 / 2 : ℚ) ^ (vertices \ selectedRows n seed vertices).card ≤ (binaryTransfer n : ℚ) := by
  exact binaryTransfer_ge_projection hn
    (by simpa only [add_comm] using seed_lcm_dvd exponents (n.factorization 2) hcommon) hvertices

private theorem pow_dvd_selectedTransfer {n seed p k : ℕ} {vertices : Finset ℕ}
    (hpv : p ∈ vertices) (hrep : 2 ≤ n.factorization p)
    (hk : k ≤ (selectedSupply n seed vertices).factorization p) :
    p ^ k ∣ selectedTransfer n seed vertices :=
  (Nat.pow_dvd_pow p hk).trans (Finset.dvd_prod_of_mem _ (Finset.mem_filter.mpr ⟨hpv, hrep⟩))

/-- When two odd seed primes collide, a repeated parent contributes to transfer directly.
If the parent is simple, the child receives a copy from both the seed and the parent. -/
theorem seed_collision_dvd_binaryTransfer {n p q : ℕ} (hn : Erdos1052.IsUnitaryPerfect n)
    (hp : p.Prime) (hq : q.Prime) (hp2 : p ≠ 2) (hq2 : q ≠ 2)
    (hpSeed : p ∣ 1 + 2 ^ n.factorization 2) (hqSeed : q ∣ 1 + 2 ^ n.factorization 2)
    (hchild : q ∣ 1 + p) : p ∣ binaryTransfer n ∨ q ^ 2 ∣ binaryTransfer n := by
  let seed := 1 + 2 ^ n.factorization 2
  let vertices : Finset ℕ := {p, q}
  have hvertices : ∀ r ∈ vertices, r.Prime ∧ r ≠ 2 := by
    intro r hr
    simp [vertices] at hr
    rcases hr with rfl | rfl
    · exact ⟨hp, hp2⟩
    · exact ⟨hq, hq2⟩
  have hpv : p ∈ vertices := by simp [vertices]
  have hqv : q ∈ vertices := by simp [vertices]
  have hdvd : selectedTransfer n seed vertices ∣ binaryTransfer n :=
    selectedTransfer_dvd_binaryTransfer hn.2.ne' dvd_rfl hvertices
  have hle (r : ℕ) (hr : r ∈ vertices) :=
    supply_factorization_le (seed := seed) hn (binary_row_mem hn) dvd_rfl hvertices hr
  have hzero : selectedSupply n seed vertices ≠ 0 := selectedSupply_ne_zero (by simp [seed])
  have hpQ : p ∣ selectedSupply n seed vertices := dvd_mul_of_dvd_left hpSeed _
  have hpval := hp.factorization_pos_of_dvd hzero hpQ
  by_cases hpRep : 2 ≤ n.factorization p
  · exact Or.inl (by simpa only [pow_one] using
      (pow_dvd_selectedTransfer hpv hpRep (show 1 ≤ _ from hpval)).trans hdvd)
  · have hs : n.factorization p = 1 := by have := hle p hpv; omega
    have hr : Reached n seed vertices p := .root hpv hs hpSeed
    have hqQ : q ^ 2 ∣ selectedSupply n seed vertices := by
      rw [pow_two]
      exact mul_dvd_mul hqSeed (hchild.trans (Finset.dvd_prod_of_mem _ (mem_selectedRows.mpr hr)))
    have hqval := (hq.pow_dvd_iff_le_factorization hzero).mp hqQ
    exact Or.inr ((pow_dvd_selectedTransfer hqv (hqval.trans (hle q hqv)) hqval).trans hdvd)

end Erdos1052.CommonMultipleTransfer

#print axioms Erdos1052.CommonMultipleTransfer.seed_lcm_dvd
#print axioms Erdos1052.CommonMultipleTransfer.projection_identity
#print axioms Erdos1052.CommonMultipleTransfer.projection_lower_bound
#print axioms Erdos1052.CommonMultipleTransfer.binaryTransfer_ge_projection
#print axioms Erdos1052.CommonMultipleTransfer.binaryTransfer_ge_commonMultiple
#print axioms Erdos1052.CommonMultipleTransfer.seed_collision_dvd_binaryTransfer
#print axioms Erdos1052.CommonMultipleTransfer.binary_transfer_product
#print axioms Erdos1052.CommonMultipleTransfer.binaryCost_le
#print axioms Erdos1052.CommonMultipleTransfer.binary_transfer_window
#print axioms Erdos1052.CommonMultipleTransfer.binaryCost_add_clog_transfer
#print axioms Erdos1052.CommonMultipleTransfer.binaryTransfer_eq_one_iff
#print axioms Erdos1052.CommonMultipleTransfer.binaryTransfer_le_seed
#print axioms Erdos1052.CommonMultipleTransfer.perfect_power_input_gap
