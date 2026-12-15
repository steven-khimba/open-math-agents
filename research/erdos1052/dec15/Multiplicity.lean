import Erdos1052UnitaryGlobalIdentity
import Mathlib.Tactic

/-!
Graph-wide multiplicity consequences of the primitive-sum witness theorem.

The upstream OpenAI result is represented by the precise positive-integer
specialisation `PrimitiveSumWitness`: a primitive sum of three 3-full terms
has order-three witnesses at primes at least five in at least two terms.
Everything after that hypothesis is proved here.  The portable checker
`check-multiplicity-upstream.sh` deliberately resolves the imported unitary
identity module through the compatibility shim over the genuine upstream
`Erdos1052.IsUnitaryPerfect` definition and R1 product theorem.
-/

open scoped BigOperators

namespace Erdos1052Multiplicity

def ThreeFull (N : ℕ) : Prop :=
  ∀ q ∈ N.primeFactors, 3 ≤ N.factorization q

def HasOrderThreeWitness (N : ℕ) : Prop :=
  ∃ q : ℕ, q.Prime ∧ 5 ≤ q ∧ N.factorization q = 3

/-- Positive-integer form of the primitive-sum witness corollary. -/
def PrimitiveSumWitness : Prop :=
  ∀ A B C : ℕ, 0 < A → 0 < B → 0 < C → A.Coprime B → A + B = C →
    ThreeFull A → ThreeFull B → ThreeFull C →
    (HasOrderThreeWitness A ∧ HasOrderThreeWitness B) ∨
    (HasOrderThreeWitness A ∧ HasOrderThreeWitness C) ∨
    (HasOrderThreeWitness B ∧ HasOrderThreeWitness C)

def successor (n p : ℕ) : ℕ := 1 + p ^ n.factorization p

def Supplies (n p q : ℕ) : Prop := q ∣ successor n p

def supplyMultiplicity (n p q : ℕ) : ℕ := (successor n p).factorization q

lemma one_threeFull : ThreeFull 1 := by
  intro q hq
  simp at hq

lemma primePow_threeFull {p e : ℕ} (hp : p.Prime) (he : 3 ≤ e) :
    ThreeFull (p ^ e) := by
  intro q hq
  rw [hp.factorization_pow, Finsupp.single_apply]
  split_ifs with hqp
  · simpa using he
  · have hqprime := Nat.prime_of_mem_primeFactors hq
    have hpos := hqprime.factorization_pos_of_dvd
      (pow_ne_zero _ hp.ne_zero) (Nat.dvd_of_mem_primeFactors hq)
    rw [hp.factorization_pow, Finsupp.single_apply] at hpos
    simp [hqp] at hpos

lemma one_has_no_orderThreeWitness : ¬ HasOrderThreeWitness 1 := by
  rintro ⟨q, hq, hq5, hval⟩
  simp at hval

lemma primePow_has_no_orderThreeWitness {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) :
    ¬ HasOrderThreeWitness (p ^ e) := by
  rintro ⟨q, hq, hq5, hval⟩
  rw [hp.factorization_pow, Finsupp.single_apply] at hval
  split_ifs at hval <;> omega

/-- The primitive witness theorem forces every fourth-or-higher prime-power
successor to have a prime of multiplicity one or two. -/
theorem successor_not_threeFull (H : PrimitiveSumWitness)
    {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) :
    ¬ ThreeFull (1 + p ^ e) := by
  intro hfull
  have hw := H 1 (p ^ e) (1 + p ^ e) (by norm_num)
    (pow_pos hp.pos e) (by positivity) (Nat.coprime_one_left _) rfl
    one_threeFull (primePow_threeFull hp (by omega)) hfull
  have h1 := one_has_no_orderThreeWitness
  have hpw := primePow_has_no_orderThreeWitness hp he
  rcases hw with h | h | h
  · exact h1 h.1
  · exact h1 h.1
  · exact hpw h.1

/-- A non-3-full prime-power successor has a concrete low-multiplicity witness,
including non-return to its source prime.  This is the reusable boundary for
other ways of proving the successor is not 3-full. -/
theorem exists_low_successor_witness_of_not_threeFull
    {p e : ℕ} (hp : p.Prime) (he : 0 < e)
    (hn : ¬ ThreeFull (1 + p ^ e)) :
    ∃ q : ℕ, q.Prime ∧ q ∣ 1 + p ^ e ∧ q ≠ p ∧
      ((1 + p ^ e).factorization q = 1 ∨
       (1 + p ^ e).factorization q = 2) := by
  unfold ThreeFull at hn
  push_neg at hn
  obtain ⟨q, hqmem, hqval⟩ := hn
  obtain ⟨hqprime, hqdvd, hsucc0⟩ := Nat.mem_primeFactors.mp hqmem
  have hpos := (hqprime.dvd_iff_one_le_factorization hsucc0).mp hqdvd
  have hne : q ≠ p := by
    intro h
    subst q
    have : p ∣ 1 := (Nat.dvd_add_iff_left (dvd_pow_self p (by omega))).mpr hqdvd
    exact hp.not_dvd_one this
  refine ⟨q, hqprime, hqdvd, hne, ?_⟩
  omega

/-- OpenAI primitive-witness specialisation of the generic low-successor
boundary. -/
theorem exists_low_successor_witness (H : PrimitiveSumWitness)
    {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) :
    ∃ q : ℕ, q.Prime ∧ q ∣ 1 + p ^ e ∧ q ≠ p ∧
      ((1 + p ^ e).factorization q = 1 ∨
       (1 + p ^ e).factorization q = 2) :=
  exists_low_successor_witness_of_not_threeFull hp (by omega)
    (successor_not_threeFull H hp he)

/-- Exact valuation conservation at every prime, including the extra binary
factor on the right side. -/
theorem successor_valuation_conservation {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    ∑ p ∈ n.primeFactors, supplyMultiplicity n p q =
      (2 : ℕ).factorization q + n.factorization q := by
  have hn0 : n ≠ 0 := h.2.ne'
  have hrow : ∀ p ∈ n.primeFactors, successor n p ≠ 0 := by
    intro p hp
    simp [successor]
  unfold supplyMultiplicity
  rw [← Nat.factorization_prod_apply hrow]
  unfold successor
  rw [Erdos1052.GlobalOddIdentity.prod_eq_two_mul h]
  rw [Nat.factorization_mul (by norm_num) hn0, Finsupp.add_apply]

theorem odd_successor_valuation_conservation {n q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (hq2 : q ≠ 2) :
    ∑ p ∈ n.primeFactors, supplyMultiplicity n p q = n.factorization q := by
  rw [successor_valuation_conservation h]
  have htwo : (2 : ℕ).factorization q = 0 := by
    rw [Nat.Prime.factorization Nat.prime_two, Finsupp.single_apply]
    exact if_neg hq2.symm
  rw [htwo, zero_add]

lemma odd_receiver_mem {n p q : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (hq : q.Prime) (hq2 : q ≠ 2)
    (hs : Supplies n p q) : q ∈ n.primeFactors := by
  have hdivprod : q ∣ ∏ r ∈ n.primeFactors, successor n r :=
    hs.trans (Finset.dvd_prod_of_mem (fun r ↦ successor n r) hp)
  rw [show (∏ r ∈ n.primeFactors, successor n r) = 2 * n by
    simpa [successor, add_comm] using
      Erdos1052.GlobalOddIdentity.prod_eq_two_mul h] at hdivprod
  rcases hq.dvd_mul.mp hdivprod with hq_two | hq_n
  · rcases (Nat.dvd_prime Nat.prime_two).mp hq_two with hq1 | hqeq
    · exact (hq.ne_one hq1).elim
    · exact (hq2 hqeq).elim
  · exact Nat.mem_primeFactors.mpr ⟨hq, hq_n, h.2.ne'⟩

/-- A source of multiplicity at most two cannot be the only source of a
receiver whose exponent is at least three. -/
theorem high_receiver_has_another_source {n p q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (hq : q.Prime) (hq2 : q ≠ 2)
    (hlow : supplyMultiplicity n p q = 1 ∨ supplyMultiplicity n p q = 2)
    (hqhigh : 3 ≤ n.factorization q) :
    ∃ r ∈ n.primeFactors, r ≠ p ∧ Supplies n r q := by
  by_contra hn
  push_neg at hn
  have hzero : ∀ r ∈ n.primeFactors, r ≠ p → supplyMultiplicity n r q = 0 := by
    intro r hr hrp
    apply Nat.factorization_eq_zero_of_not_dvd
    exact hn r hr hrp
  have hsum : ∑ r ∈ n.primeFactors, supplyMultiplicity n r q =
      supplyMultiplicity n p q := by
    exact Finset.sum_eq_single p (fun r hr hrp ↦ hzero r hr hrp)
      (fun hpn ↦ (hpn hp).elim)
  rw [odd_successor_valuation_conservation h hq2] at hsum
  rcases hlow with hlow | hlow <;> omega

/-- If a low-multiplicity edge is isolated, conservation forces its receiver
row to have exponent one or two. -/
theorem isolated_source_forces_low_receiver {n p q : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (hq2 : q ≠ 2)
    (hlow : supplyMultiplicity n p q = 1 ∨ supplyMultiplicity n p q = 2)
    (hisolated : ∀ r ∈ n.primeFactors, r ≠ p → ¬ Supplies n r q) :
    n.factorization q = 1 ∨ n.factorization q = 2 := by
  have hzero : ∀ r ∈ n.primeFactors, r ≠ p → supplyMultiplicity n r q = 0 := by
    intro r hr hrp
    exact Nat.factorization_eq_zero_of_not_dvd (hisolated r hr hrp)
  have hsum : ∑ r ∈ n.primeFactors, supplyMultiplicity n r q =
      supplyMultiplicity n p q :=
    Finset.sum_eq_single p (fun r hr hrp ↦ hzero r hr hrp)
      (fun hpn ↦ (hpn hp).elim)
  rw [odd_successor_valuation_conservation h hq2] at hsum
  rcases hlow with hlow | hlow <;> omega

lemma low_witness_odd_of_eight_dvd {p e q : ℕ}
    (hq : q.Prime) (hdiv : q ∣ 1 + p ^ e)
    (hlow : (1 + p ^ e).factorization q = 1 ∨
      (1 + p ^ e).factorization q = 2)
    (height : 8 ∣ 1 + p ^ e) : q ≠ 2 := by
  intro hq2
  subst q
  have hsucc0 : 1 + p ^ e ≠ 0 := by positivity
  have hthree : 3 ≤ (1 + p ^ e).factorization 2 := by
    apply (Nat.prime_two.pow_dvd_iff_le_factorization hsucc0).mp
    norm_num at height ⊢
    exact height
  rcases hlow with hlow | hlow <;> omega

/-- Binary-row case from the reusable non-3-full boundary: its successor is
odd, so the low-multiplicity witness is always an odd receiver. -/
theorem binary_source_has_odd_witness_of_not_threeFull
    {a : ℕ} (ha : 0 < a) (hn : ¬ ThreeFull (1 + 2 ^ a)) :
    ∃ q : ℕ, q.Prime ∧ q ≠ 2 ∧ q ∣ 1 + 2 ^ a ∧
      ((1 + 2 ^ a).factorization q = 1 ∨
       (1 + 2 ^ a).factorization q = 2) := by
  obtain ⟨q, hq, hd, hqne, hlow⟩ :=
    exists_low_successor_witness_of_not_threeFull Nat.prime_two ha hn
  have hq2 : q ≠ 2 := by
    intro h
    subst q
    have hodd : Odd (1 + 2 ^ a) := by
      rw [add_comm]
      exact (even_iff_two_dvd.mpr (dvd_pow_self 2 (by omega))).add_one
    exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hd)
  exact ⟨q, hq, hq2, hd, hlow⟩

/-- OpenAI primitive-witness specialisation of the binary boundary. -/
theorem binary_source_has_odd_witness (H : PrimitiveSumWitness)
    {a : ℕ} (ha : 4 ≤ a) :
    ∃ q : ℕ, q.Prime ∧ q ≠ 2 ∧ q ∣ 1 + 2 ^ a ∧
      ((1 + 2 ^ a).factorization q = 1 ∨
       (1 + 2 ^ a).factorization q = 2) :=
  binary_source_has_odd_witness_of_not_threeFull (by omega)
    (successor_not_threeFull H Nat.prime_two ha)

/-- An odd source with dyadic successor cost at least three also has an odd
low-multiplicity receiver.  When the dyadic cost is one or two, prime `2`
is the genuine edge case and no odd receiver follows from the witness theorem
alone. -/
theorem high_dyadic_source_has_odd_witness (H : PrimitiveSumWitness)
    {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) (height : 8 ∣ 1 + p ^ e) :
    ∃ q : ℕ, q.Prime ∧ q ≠ 2 ∧ q ∣ 1 + p ^ e ∧ q ≠ p ∧
      ((1 + p ^ e).factorization q = 1 ∨
       (1 + p ^ e).factorization q = 2) := by
  obtain ⟨q, hq, hd, hqp, hlow⟩ := exists_low_successor_witness H hp he
  exact ⟨q, hq, low_witness_odd_of_eight_dvd hq hd hlow height,
    hd, hqp, hlow⟩

/-- Full graph consequence for the actual binary row, assuming only that its
successor is not 3-full. -/
theorem binary_row_receiver_dichotomy_of_not_threeFull
    {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hn : ¬ ThreeFull (1 + 2 ^ n.factorization 2)) :
    ∃ q ∈ n.primeFactors, q ≠ 2 ∧ Supplies n 2 q ∧
      (supplyMultiplicity n 2 q = 1 ∨ supplyMultiplicity n 2 q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors.erase 2, Supplies n r q) := by
  have h2dvd := Erdos1052.GlobalOddIdentity.two_dvd_of_isUnitaryPerfect h
  have h2mem : 2 ∈ n.primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_two, h2dvd, h.2.ne'⟩
  have ha : 0 < n.factorization 2 :=
    Nat.prime_two.factorization_pos_of_dvd h.2.ne' h2dvd
  obtain ⟨q, hq, hq2, hd, hlow⟩ :=
    binary_source_has_odd_witness_of_not_threeFull ha hn
  have hqmem := odd_receiver_mem h h2mem hq hq2 hd
  refine ⟨q, hqmem, hq2, hd, hlow, ?_⟩
  by_cases hqhigh : 3 ≤ n.factorization q
  · right
    obtain ⟨r, hr, hr2, hrs⟩ :=
      high_receiver_has_another_source h h2mem hq hq2 hlow hqhigh
    exact ⟨r, Finset.mem_erase.mpr ⟨hr2, hr⟩, hrs⟩
  · left
    have hqpos : 0 < n.factorization q :=
      hq.factorization_pos_of_dvd h.2.ne'
        (Nat.dvd_of_mem_primeFactors hqmem)
    omega

/-- OpenAI primitive-witness specialisation of the binary graph theorem. -/
theorem binary_row_receiver_dichotomy (H : PrimitiveSumWitness)
    {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (ha : 4 ≤ n.factorization 2) :
    ∃ q ∈ n.primeFactors, q ≠ 2 ∧ Supplies n 2 q ∧
      (supplyMultiplicity n 2 q = 1 ∨ supplyMultiplicity n 2 q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors.erase 2, Supplies n r q) :=
  binary_row_receiver_dichotomy_of_not_threeFull h
    (successor_not_threeFull H Nat.prime_two ha)

/-- Full graph consequence for an arbitrary source whose successor is not
3-full.  Either the low witness is the binary prime (the dyadic-cost-one/two
edge case), or it is an actual odd receiver.  A high odd receiver has a second
source, which may be the binary row. -/
theorem source_receiver_dichotomy_of_not_threeFull
    {n p : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors)
    (hn : ¬ ThreeFull (successor n p)) :
    (supplyMultiplicity n p 2 = 1 ∨ supplyMultiplicity n p 2 = 2) ∨
    ∃ q ∈ n.primeFactors.erase 2, q ≠ p ∧ Supplies n p q ∧
      (supplyMultiplicity n p q = 1 ∨ supplyMultiplicity n p q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors, r ≠ p ∧ Supplies n r q) := by
  have hpprime := Nat.prime_of_mem_primeFactors hp
  have he : 0 < n.factorization p :=
    hpprime.factorization_pos_of_dvd h.2.ne'
      (Nat.dvd_of_mem_primeFactors hp)
  obtain ⟨q, hq, hd, hqp, hlow⟩ :=
    exists_low_successor_witness_of_not_threeFull hpprime he (by
      simpa [successor] using hn)
  by_cases hq2 : q = 2
  · left
    subst q
    exact hlow
  · right
    have hqmem := odd_receiver_mem h hp hq hq2 hd
    refine ⟨q, Finset.mem_erase.mpr ⟨hq2, hqmem⟩, hqp, hd, hlow, ?_⟩
    by_cases hqhigh : 3 ≤ n.factorization q
    · right
      exact high_receiver_has_another_source h hp hq hq2 hlow hqhigh
    · left
      have hqpos : 0 < n.factorization q :=
        hq.factorization_pos_of_dvd h.2.ne'
          (Nat.dvd_of_mem_primeFactors hqmem)
      omega

/-- OpenAI primitive-witness specialisation of the arbitrary-source graph
theorem. -/
theorem source_receiver_dichotomy (H : PrimitiveSumWitness)
    {n p : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (he : 4 ≤ n.factorization p) :
    (supplyMultiplicity n p 2 = 1 ∨ supplyMultiplicity n p 2 = 2) ∨
    ∃ q ∈ n.primeFactors.erase 2, q ≠ p ∧ Supplies n p q ∧
      (supplyMultiplicity n p q = 1 ∨ supplyMultiplicity n p q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors, r ≠ p ∧ Supplies n r q) :=
  source_receiver_dichotomy_of_not_threeFull h hp
    (by simpa [successor] using
      successor_not_threeFull H (Nat.prime_of_mem_primeFactors hp) he)

#print axioms successor_not_threeFull
#print axioms exists_low_successor_witness_of_not_threeFull
#print axioms exists_low_successor_witness
#print axioms successor_valuation_conservation
#print axioms odd_successor_valuation_conservation
#print axioms odd_receiver_mem
#print axioms high_receiver_has_another_source
#print axioms isolated_source_forces_low_receiver
#print axioms binary_source_has_odd_witness_of_not_threeFull
#print axioms binary_source_has_odd_witness
#print axioms high_dyadic_source_has_odd_witness
#print axioms binary_row_receiver_dichotomy_of_not_threeFull
#print axioms binary_row_receiver_dichotomy
#print axioms source_receiver_dichotomy_of_not_threeFull
#print axioms source_receiver_dichotomy

end Erdos1052Multiplicity
