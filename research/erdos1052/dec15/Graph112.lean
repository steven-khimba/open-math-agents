import BealHeight
import WitnessPrimes
import Successor112
import FifthBound
import FifthVerified
import FifthSound
import FifthPrimes
import Multiplicity

/-! Full-successor theorem for all prime bases and exponents ≥ 4, using the
OpenAI height bounds and the checked finite searches. The graph application
uses the actual unitary perfect definition and product identity. -/
namespace Erdos939
open OAI.NumberTheory.Beal
open Erdos1052Multiplicity

theorem successor_not_full {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) :
    ¬ Full 3 (p^e+1) := by
  by_cases h : 7 ≤ e
  · exact noFullSuccessor heightBounds witnessPrimes hp h
  intro hf
  obtain ⟨rfl, hr⟩ := Fifth.smallExponent hp he (by omega) hf
  obtain ⟨q,hq,hl⟩ := Fifth.fifth_low Fifth.verified fifthPrimes hp
    (fifthBound heightBounds hp hf) hr
  exact Fifth.contradict_low (Nat.succ_pos _) hf hq hl

theorem successor_not_three_full {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) :
    ¬ ThreeFull (1+p^e) := by
  rw [add_comm]
  intro hf
  exact successor_not_full hp he fun q hq hd =>
    hf q (hq.mem_primeFactors hd (Nat.succ_ne_zero _))

theorem low_successor {p e : ℕ} (hp : p.Prime) (he : 4 ≤ e) :
    ∃ q : ℕ, q.Prime ∧ q ∣ 1 + p ^ e ∧ q ≠ p ∧
      ((1 + p ^ e).factorization q = 1 ∨ (1 + p ^ e).factorization q = 2) :=
  exists_low_successor_witness_of_not_threeFull hp (by omega) (successor_not_three_full hp he)

theorem layer_transfer {s b d : ℕ} (hs : 0 < s) (fac : s = b*d)
    (hb : Full 3 b) {q : ℕ} (hq : q.Prime)
    (hl : s.factorization q = 1 ∨ s.factorization q = 2) :
    ¬ q ∣ b ∧ q ∣ d ∧ d.factorization q = s.factorization q := by
  have hn : b*d ≠ 0 := fac ▸ hs.ne'
  obtain ⟨hb0,hd0⟩ := mul_ne_zero_iff.mp hn
  have eq : s.factorization q = b.factorization q + d.factorization q := by
    rw [fac, Nat.factorization_mul hb0 hd0, Finsupp.add_apply]
  have hnd : ¬ q ∣ b := by
    intro hd
    have := hb q hq hd
    omega
  rw [Nat.factorization_eq_zero_of_not_dvd hnd, zero_add] at eq
  exact ⟨hnd, (hq.dvd_iff_one_le_factorization hd0).mpr (by omega), eq.symm⟩

theorem residual_demand {n p q : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (hq : q ≠ 2) :
    (∑ r ∈ n.primeFactors.erase p, supplyMultiplicity n r q) + supplyMultiplicity n p q =
      n.factorization q := by
  rw [Finset.sum_erase_add _ _ hp, odd_successor_valuation_conservation h hq]

theorem residual_lower_bound {n p q : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (hq : q ≠ 2) (hl : supplyMultiplicity n p q ≤ 2) :
    n.factorization q - 2 ≤ ∑ r ∈ n.primeFactors.erase p, supplyMultiplicity n r q := by
  have := residual_demand h hp hq
  omega

/-- This covers in particular the alternating quotient of a Mersenne
prime base p with p+1 divisible only by 2 to exponent at least three. -/
theorem low_layer {p e b d : ℕ} (hp : p.Prime) (he : 4 ≤ e)
    (fac : 1+p^e = b*d) (hb : Full 3 b) :
    ∃ q : ℕ, q.Prime ∧ q ≠ p ∧ ¬ q ∣ b ∧ q ∣ d ∧
      d.factorization q = (1+p^e).factorization q ∧
      (d.factorization q = 1 ∨ d.factorization q = 2) := by
  obtain ⟨q,hq,_,hne,hl⟩ := low_successor hp he
  obtain ⟨hn,hd,eq⟩ := layer_transfer (by omega) fac hb hq hl
  exact ⟨q,hq,hne,hn,hd,eq,by rw [eq]; exact hl⟩

theorem graph_row {n p : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (he : 4 ≤ n.factorization p) :
    (supplyMultiplicity n p 2 = 1 ∨ supplyMultiplicity n p 2 = 2) ∨
    ∃ q ∈ n.primeFactors.erase 2, q ≠ p ∧ Supplies n p q ∧
      (supplyMultiplicity n p q = 1 ∨ supplyMultiplicity n p q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors, r ≠ p ∧ Supplies n r q) :=
  source_receiver_dichotomy_of_not_threeFull h hp
    (successor_not_three_full (Nat.prime_of_mem_primeFactors hp) he)

theorem graph_eight {n p : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (hp : p ∈ n.primeFactors) (he : 4 ≤ n.factorization p)
    (h8 : 8 ∣ successor n p) :
    ∃ q ∈ n.primeFactors.erase 2, q ≠ p ∧ Supplies n p q ∧
      (supplyMultiplicity n p q = 1 ∨ supplyMultiplicity n p q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors, r ≠ p ∧ Supplies n r q) := by
  rcases graph_row h hp he with h2 | hodd
  · have hs : successor n p ≠ 0 := by simp [successor]
    have h3 : 3 ≤ (successor n p).factorization 2 :=
      (Nat.prime_two.pow_dvd_iff_le_factorization hs).mp h8
    unfold supplyMultiplicity at h2
    omega
  · exact hodd

theorem graph_binary {n : ℕ} (h : Erdos1052.IsUnitaryPerfect n)
    (he : 4 ≤ n.factorization 2) :
    ∃ q ∈ n.primeFactors, q ≠ 2 ∧ Supplies n 2 q ∧
      (supplyMultiplicity n 2 q = 1 ∨ supplyMultiplicity n 2 q = 2) ∧
      ((n.factorization q = 1 ∨ n.factorization q = 2) ∨
       ∃ r ∈ n.primeFactors.erase 2, Supplies n r q) :=
  binary_row_receiver_dichotomy_of_not_threeFull h (successor_not_three_full Nat.prime_two he)

#print axioms witnessPrimes
#print axioms fifthPrimes
#print axioms low_successor
#print axioms low_layer
#print axioms residual_lower_bound
#print axioms graph_row
#print axioms graph_eight
#print axioms graph_binary
end Erdos939
