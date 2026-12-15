import Target939
import BealHeight
import FullEnumeration
import FastSound
import Verified74

/-!
# Negative answer to the universal question in Erdős 939

The height argument is OpenAI's Lean proof for primitive sums, specifically
the c4_lt field. The independent bounded search uses Lean native_decide.
See the axiom audit at the bottom of the file.
-/
namespace Erdos939
open OAI.NumberTheory.Beal

theorem order_of_full {n : ℕ} (hn : 0 < n) (h : Target.Full 4 n) :
    OAI.NumberTheory.Beal.Full 4 n := by
  intro p hp hd
  exact (hp.pow_dvd_iff_le_factorization hn.ne').mp (h p (hp.mem_primeFactors hd hn.ne'))

theorem divides_of_full {n : ℕ} (hn : 0 < n) (h : Target.Full 4 n) :
    OddPair.FourFull n :=
  fun _ hp hd => h _ (hp.mem_primeFactors hd hn.ne')

theorem no_four_full_sum (a b : ℕ) (ha : 0 < a) (hb : 0 < b) (cop : a.Coprime b)
    (fa : Target.Full 4 a) (fb : Target.Full 4 b) (fc : Target.Full 4 (a+b)) : False := by
  have hc : 0 < a + b := by omega
  have prim : PrimitiveSum a b (a+b) :=
    ⟨ha, hb, hc, cop, Nat.coprime_add_self_right.mpr cop.symm,
      Nat.coprime_self_add_right.mpr cop, Or.inr (Or.inr rfl)⟩
  have bound := heightBounds.c4_lt prim (order_of_full ha fa)
    (order_of_full hb fb) (order_of_full hc fc)
  have cut : a+b < RunData.bound74 := by
    unfold RunData.bound74
    exact lt_of_le_of_lt (le_trans (le_max_right b (a+b)) (le_max_right a _)) bound
  apply FastSound.no_oddPairWitness_of_run FastPairs.verified
  refine OddPair.oddPair_of_fourFull_sum ha hb cop rfl (divides_of_full ha fa)
    (divides_of_full hb fb) (divides_of_full hc fc) cut ?_
  intro n hn hf hlt
  apply FullEnumeration.fourFull_mem_candidates hn _ le_rfl hlt
  intro p hp hd
  exact (hp.pow_dvd_iff_le_factorization hn.ne').mp (hf p hp hd)

theorem four_empty : Target.Sums 4 = ∅ := Target.empty_of_no_sum no_four_full_sum

theorem erdos_939_negative : ¬ Target.Question := Target.refute_of_empty four_empty

#print axioms heightBounds
#print axioms FullEnumeration.fourFull_mem_candidates
#print axioms FastSound.no_oddPairWitness_of_run
#print axioms FastPairs.verified
#print axioms four_empty
#print axioms erdos_939_negative
end Erdos939
