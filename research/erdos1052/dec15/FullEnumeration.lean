import RunData
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Kernel-checked completeness interface for the finite `4`-full search in
Erdos 939.  The executable generator is below the structural decomposition.
-/

namespace Erdos939.FullEnumeration

open scoped BigOperators
open Erdos939.RunData

/-- The fullness predicate used by the OpenAI primitive-sum development. -/
def FourFull (n : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ n → 4 ≤ n.factorization p

private def tailExponent (e : ℕ) : ℕ :=
  e / 4 - if e % 4 = 0 then 0 else 1

private def residueBase (n r : ℕ) : ℕ :=
  n.factorization.prod fun p e => if e % 4 = r then p else 1

private def fourthBase (n : ℕ) : ℕ :=
  n.factorization.prod fun p e => p ^ tailExponent e

private lemma exponent_split {e : ℕ} (he : 4 ≤ e) :
    4 * tailExponent e +
      (if e % 4 = 1 then 5 else 0) +
      (if e % 4 = 2 then 6 else 0) +
      (if e % 4 = 3 then 7 else 0) = e := by
  have hr : e % 4 < 4 := Nat.mod_lt _ (by omega)
  have hd : e % 4 + 4 * (e / 4) = e := by omega
  unfold tailExponent
  by_cases h0 : e % 4 = 0
  · simp [h0] at *
    omega
  by_cases h1 : e % 4 = 1
  · simp [h0, h1] at *
    omega
  by_cases h2 : e % 4 = 2
  · simp [h0, h1, h2] at *
    omega
  have h3 : e % 4 = 3 := by omega
  simp [h0, h1, h2, h3] at *
  omega

/-- Every positive `4`-full integer has the exact four-base form used by
the published full-number search. -/
theorem exists_four_base_form {n : ℕ} (hn : 0 < n) (hf : FourFull n) :
    ∃ b4 b5 b6 b7 : ℕ,
      0 < b4 ∧ 0 < b5 ∧ 0 < b6 ∧ 0 < b7 ∧
      n = b4 ^ 4 * b5 ^ 5 * b6 ^ 6 * b7 ^ 7 := by
  let s := n.factorization.support
  let b4 := fourthBase n
  let b5 := residueBase n 1
  let b6 := residueBase n 2
  let b7 := residueBase n 3
  have hprime : ∀ p ∈ s, p.Prime := by
    intro p hp
    exact Nat.prime_of_mem_primeFactors (by simpa [s] using hp)
  have hexp : ∀ p ∈ s, 4 ≤ n.factorization p := by
    intro p hp
    have pp := hprime p hp
    apply hf p pp
    exact Nat.dvd_of_mem_primeFactors (by simpa [s] using hp)
  have hb4 : 0 < b4 := by
    dsimp [b4, fourthBase]
    simp only [Finsupp.prod]
    apply Nat.pos_of_ne_zero
    rw [Finset.prod_ne_zero_iff]
    intro p hp
    exact pow_ne_zero _ (hprime p (by simpa [s] using hp)).ne_zero
  have hbr (r : ℕ) : 0 < residueBase n r := by
    simp only [residueBase, Finsupp.prod]
    apply Nat.pos_of_ne_zero
    rw [Finset.prod_ne_zero_iff]
    intro p hp
    split
    · exact (hprime p (by simpa [s] using hp)).ne_zero
    · exact one_ne_zero
  refine ⟨b4, b5, b6, b7, hb4, hbr 1, hbr 2, hbr 3, ?_⟩
  rw [← Nat.prod_factorization_pow_eq_self hn.ne']
  dsimp [b4, b5, b6, b7, fourthBase, residueBase]
  simp only [Finsupp.prod]
  conv_rhs =>
    rw [← Finset.prod_pow, ← Finset.prod_pow, ← Finset.prod_pow, ← Finset.prod_pow]
  rw [← Finset.prod_mul_distrib, ← Finset.prod_mul_distrib,
    ← Finset.prod_mul_distrib]
  symm
  apply Finset.prod_congr rfl
  intro p hp
  have he : 4 ≤ n.factorization p := hexp p (by simpa [s] using hp)
  have hs := exponent_split he
  have h5 : (if n.factorization p % 4 = 1 then p else 1) ^ 5 =
      p ^ (if n.factorization p % 4 = 1 then 5 else 0) := by
    split <;> simp
  have h6 : (if n.factorization p % 4 = 2 then p else 1) ^ 6 =
      p ^ (if n.factorization p % 4 = 2 then 6 else 0) := by
    split <;> simp
  have h7 : (if n.factorization p % 4 = 3 then p else 1) ^ 7 =
      p ^ (if n.factorization p % 4 = 3 then 7 else 0) := by
    split <;> simp
  rw [h5, h6, h7, ← pow_mul, ← pow_add, ← pow_add, ← pow_add]
  congr 1
  omega

/-! The executable definitions come from `RunData`, the same module compiled
to native code for the exhaustive run.  The lemmas below establish that those
exact definitions are complete for positive `4`-full integers below `2^74`. -/

private theorem base_lt_fuel74 {e scale N q : ℕ}
    (he : e = 4 ∨ e = 5 ∨ e = 6 ∨ e = 7)
    (hs : 0 < scale) (hq : 0 < q) (hN : N ≤ bound74)
    (hlt : scale * q ^ e < N) : q < baseFuel74 e := by
  have hp : q ^ e < 2 ^ 74 :=
    lt_of_le_of_lt (Nat.le_mul_of_pos_left _ hs) (hlt.trans_le hN)
  rcases he with rfl | rfl | rfl | rfl
  · simp only [baseFuel74]
    by_contra h
    have hh := Nat.pow_le_pow_left (show 2 ^ (19:ℕ) ≤ q by omega) 4
    norm_num [pow_mul] at hp hh
    omega
  · simp only [baseFuel74]
    by_contra h
    have hh := Nat.pow_le_pow_left (show 2 ^ (15:ℕ) ≤ q by omega) 5
    norm_num [pow_mul] at hp hh
    omega
  · simp only [baseFuel74]
    by_contra h
    have hh := Nat.pow_le_pow_left (show 2 ^ (13:ℕ) ≤ q by omega) 6
    norm_num [pow_mul] at hp hh
    omega
  · simp only [baseFuel74]
    by_contra h
    have hh := Nat.pow_le_pow_left (show 2 ^ (11:ℕ) ≤ q by omega) 7
    norm_num [pow_mul] at hp hh
    omega

private theorem mem_addPowers {e scale N fuel b z : ℕ}
    (hs : 0 < scale) (hz : z ∈ addPowers e scale N fuel b) :
    ∃ q, b ≤ q ∧ q < b + fuel ∧ z = scale * q ^ e ∧ z < N := by
  induction fuel generalizing b with
  | zero => simp [addPowers] at hz
  | succ fuel ih =>
      simp only [addPowers] at hz
      split at hz
      · rename_i hlt
        rcases List.mem_cons.mp hz with heq | hz
        · subst z
          exact ⟨b, le_rfl, by omega, rfl, hlt⟩
        · have hrec := ih hz
          obtain ⟨q, hq, hq', rfl, hlt'⟩ := hrec
          exact ⟨q, by omega, by omega, rfl, hlt'⟩
      · contradiction

private theorem mem_addPowers_of {e scale N fuel b q : ℕ}
    (hs : 0 < scale) (hb : b ≤ q) (hq : q < b + fuel)
    (hlt : scale * q ^ e < N) : scale * q ^ e ∈ addPowers e scale N fuel b := by
  induction fuel generalizing b with
  | zero => omega
  | succ fuel ih =>
      rw [addPowers]
      have hbN : scale * b ^ e < N := by
        exact lt_of_le_of_lt (Nat.mul_le_mul_left scale (Nat.pow_le_pow_left hb e)) hlt
      simp only [hbN, ↓reduceIte, List.mem_cons]
      by_cases h : q = b
      · exact Or.inl (by rw [h])
      · exact Or.inr (ih (by omega) (by omega))

theorem mem_powerValues_iff {e scale N z : ℕ} (hs : 0 < scale) :
    z ∈ powerValues e scale N ↔
      ∃ q, 0 < q ∧ q ≤ baseFuel74 e ∧ z = scale * q ^ e ∧ z < N := by
  constructor
  · intro hz
    obtain ⟨q, hq, hq', rfl, hlt⟩ := mem_addPowers hs hz
    exact ⟨q, by omega, by omega, rfl, hlt⟩
  · rintro ⟨q, hq, hqN, rfl, hlt⟩
    exact mem_addPowers_of hs hq (by omega) hlt

theorem mem_fourFullCandidates_of_form {N b4 b5 b6 b7 : ℕ}
    (h4 : 0 < b4) (h5 : 0 < b5) (h6 : 0 < b6) (h7 : 0 < b7)
    (hN : N ≤ bound74)
    (hlt : b4 ^ 4 * b5 ^ 5 * b6 ^ 6 * b7 ^ 7 < N) :
    b4 ^ 4 * b5 ^ 5 * b6 ^ 6 * b7 ^ 7 ∈ fourFullCandidates N := by
  have hNpos : 0 < N := lt_of_lt_of_le (mul_pos (mul_pos (mul_pos
    (pow_pos h4 4) (pow_pos h5 5)) (pow_pos h6 6)) (pow_pos h7 7)) hlt.le
  have h7lt : b7 ^ 7 < N := by
    calc
      b7 ^ 7 ≤ b4 ^ 4 * b5 ^ 5 * b6 ^ 6 * b7 ^ 7 := by
        simpa [mul_assoc] using Nat.le_mul_of_pos_left (b7 ^ 7)
          (mul_pos (mul_pos (pow_pos h4 4) (pow_pos h5 5)) (pow_pos h6 6))
      _ < N := hlt
  have h6lt : b7 ^ 7 * b6 ^ 6 < N := by
    calc
      b7 ^ 7 * b6 ^ 6 ≤ (b7 ^ 7 * b6 ^ 6) * (b4 ^ 4 * b5 ^ 5) :=
        Nat.le_mul_of_pos_right _ (mul_pos (pow_pos h4 4) (pow_pos h5 5))
      _ = b4 ^ 4 * b5 ^ 5 * b6 ^ 6 * b7 ^ 7 := by ring
      _ < N := hlt
  have h5lt : b7 ^ 7 * b6 ^ 6 * b5 ^ 5 < N := by
    calc
      b7 ^ 7 * b6 ^ 6 * b5 ^ 5 ≤
          (b7 ^ 7 * b6 ^ 6 * b5 ^ 5) * b4 ^ 4 :=
        Nat.le_mul_of_pos_right _ (pow_pos h4 4)
      _ = b4 ^ 4 * b5 ^ 5 * b6 ^ 6 * b7 ^ 7 := by ring
      _ < N := hlt
  rw [fourFullCandidates, List.mem_flatMap]
  refine ⟨b7 ^ 7, (mem_powerValues_iff (e:=7) (scale:=1) (N:=N)
    (by norm_num : 0 < (1:ℕ))).2
    ⟨b7, h7, (base_lt_fuel74 (Or.inr (Or.inr (Or.inr rfl)))
      (by norm_num : 0 < (1:ℕ)) h7 hN (by simpa using h7lt)).le,
      by simp, h7lt⟩, ?_⟩
  rw [List.mem_flatMap]
  refine ⟨b7 ^ 7 * b6 ^ 6, (mem_powerValues_iff (e:=6) (scale:=b7^7) (N:=N)
    (pow_pos h7 7)).2
    ⟨b6, h6, (base_lt_fuel74 (Or.inr (Or.inr (Or.inl rfl)))
      (pow_pos h7 7) h6 hN h6lt).le,
      rfl, h6lt⟩, ?_⟩
  rw [List.mem_flatMap]
  refine ⟨b7 ^ 7 * b6 ^ 6 * b5 ^ 5,
    (mem_powerValues_iff (e:=5) (scale:=b7^7*b6^6) (N:=N)
      (mul_pos (pow_pos h7 7) (pow_pos h6 6))).2
      ⟨b5, h5, (base_lt_fuel74 (Or.inr (Or.inl rfl))
        (mul_pos (pow_pos h7 7) (pow_pos h6 6)) h5 hN h5lt).le, rfl, h5lt⟩, ?_⟩
  have hm := (mem_powerValues_iff (e:=4) (scale:=b7^7*b6^6*b5^5) (N:=N)
    (mul_pos (mul_pos (pow_pos h7 7) (pow_pos h6 6)) (pow_pos h5 5))).2
      ⟨b4, h4, (base_lt_fuel74 (Or.inl rfl)
        (mul_pos (mul_pos (pow_pos h7 7) (pow_pos h6 6)) (pow_pos h5 5)) h4 hN (by
          simpa [mul_assoc, mul_left_comm, mul_comm] using hlt)).le, rfl, by
        simpa [mul_assoc, mul_left_comm, mul_comm] using hlt⟩
  simpa [mul_assoc, mul_left_comm, mul_comm] using hm

/-- Completeness interface for a finite exact search. -/
theorem fourFull_mem_candidates {N n : ℕ} (hn : 0 < n)
    (hf : FourFull n) (hN : N ≤ bound74) (hlt : n < N) :
    n ∈ fourFullCandidates N := by
  obtain ⟨b4, b5, b6, b7, h4, h5, h6, h7, rfl⟩ := exists_four_base_form hn hf
  exact mem_fourFullCandidates_of_form h4 h5 h6 h7 hN hlt

#print axioms exists_four_base_form
#print axioms mem_powerValues_iff
#print axioms fourFull_mem_candidates

end Erdos939.FullEnumeration
