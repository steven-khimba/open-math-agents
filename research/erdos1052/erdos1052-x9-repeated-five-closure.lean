import Erdos1052ActualStoppedClosure

/-!
# Closing the repeated-five side of the threshold-nine complement

This companion file isolates the arithmetic step left after
`x9_repeated_five_remaining_constraints`.  It does not alter the stopped
closure construction.  The first theorem shows that the exact cut multiplier
is forced to be `16`; the finite abundance ceiling is then proved over the
at-most-two remaining rows.
-/

open scoped BigOperators

namespace Erdos1052ActualStoppedClosure

theorem remainingLabelProduct_lt_successorProduct_of_nonempty {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (X : ℕ)
    (hnonempty : (remainingVertices h X).Nonempty) :
    remainingLabelProduct h X < remainingSuccessorProduct h X := by
  rw [remainingLabelProduct, remainingSuccessorProduct]
  apply Finset.prod_lt_prod_of_nonempty
  · intro p hp
    have hpOdd := remainingVertices_subset_oddVertices h X hp
    have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase hpOdd)
    exact pow_pos hpPrime.pos _
  · intro p hp
    simp only [rowSuccessor]
    omega
  · exact hnonempty

/-- The exact cut multiplier lies strictly between the exterior input and
twice that input whenever the remaining complement is nonempty. -/
theorem remaining_cut_multiplier_bounds_of_nonempty {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) (X : ℕ)
    (hnonempty : (remainingVertices h X).Nonempty) :
    remainingInput h X < 2 ^ remainingCost h X * remainingOutput h X ∧
      2 ^ remainingCost h X * remainingOutput h X <
        2 * remainingInput h X := by
  have hlabelPos : 0 < remainingLabelProduct h X := by
    rw [remainingLabelProduct]
    exact Finset.prod_pos fun p hp ↦ by
      have hpOdd := remainingVertices_subset_oddVertices h X hp
      have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase hpOdd)
      exact pow_pos hpPrime.pos _
  have hinputPos : 0 < remainingInput h X := by
    rw [remainingInput]
    exact Finset.prod_pos fun p hp ↦ by
      have hpOdd := remainingVertices_subset_oddVertices h X hp
      have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase hpOdd)
      exact pow_pos hpPrime.pos _
  have hlabelLt :=
    remainingLabelProduct_lt_successorProduct_of_nonempty h X hnonempty
  have habundanceLt := remaining_abundance_lt_two h X
  have hcut := exact_remaining_cut_identity h X
  constructor
  · apply (Nat.mul_lt_mul_right hlabelPos).mp
    calc
      remainingInput h X * remainingLabelProduct h X <
          remainingInput h X * remainingSuccessorProduct h X :=
        (Nat.mul_lt_mul_left hinputPos).mpr hlabelLt
      _ = (2 ^ remainingCost h X * remainingOutput h X) *
          remainingLabelProduct h X := hcut
  · apply (Nat.mul_lt_mul_right hlabelPos).mp
    calc
      (2 ^ remainingCost h X * remainingOutput h X) *
          remainingLabelProduct h X =
          remainingInput h X * remainingSuccessorProduct h X := hcut.symm
      _ < remainingInput h X * (2 * remainingLabelProduct h X) :=
        (Nat.mul_lt_mul_left hinputPos).mpr habundanceLt
      _ = (2 * remainingInput h X) * remainingLabelProduct h X := by
        ac_rfl

/-- If a repeated row at base `5` remains outside the stopped closure at
threshold nine, then the exact multiplier on the right of the remaining cut
is forced to be `16`.  This packages both input cases: input `3` is impossible,
while input `9` leaves multiplier `16` whether the cost is three or four. -/
theorem x9_repeated_five_cut_multiplier {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveRepeated : 2 ≤ n.factorization 5)
    (hfiveRemaining : 5 ∈ remainingVertices h 9) :
    2 ^ remainingCost h 9 * remainingOutput h 9 = 16 := by
  have hconstraints := x9_repeated_five_remaining_constraints
    h hthree hfiveRepeated hfiveRemaining
  rcases hconstraints with ⟨_, hcost, hinput⟩
  have hnonempty : (remainingVertices h 9).Nonempty :=
    ⟨5, hfiveRemaining⟩
  have hlabelPos : 0 < remainingLabelProduct h 9 := by
    rw [remainingLabelProduct]
    exact Finset.prod_pos fun p hp ↦ by
      have hpOdd := remainingVertices_subset_oddVertices h 9 hp
      have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase hpOdd)
      exact pow_pos hpPrime.pos _
  have houtputPos : 0 < remainingOutput h 9 := by
    rw [remainingOutput]
    exact Finset.prod_pos fun q hq ↦ by
      have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase (Finset.mem_sdiff.mp hq).1)
      exact pow_pos hqPrime.pos _
  have hlabelLt : remainingLabelProduct h 9 <
      remainingSuccessorProduct h 9 :=
    remainingLabelProduct_lt_successorProduct_of_nonempty h 9 hnonempty
  have habundanceLt := remaining_abundance_lt_two h 9
  have hcut := exact_remaining_cut_identity h 9
  have hinputPos : 0 < remainingInput h 9 := by
    rcases hinput with hinput | hinput <;> omega
  have hlowerScaled :
      remainingInput h 9 * remainingLabelProduct h 9 <
        (2 ^ remainingCost h 9 * remainingOutput h 9) *
          remainingLabelProduct h 9 := by
    calc
      remainingInput h 9 * remainingLabelProduct h 9 <
          remainingInput h 9 * remainingSuccessorProduct h 9 :=
        (Nat.mul_lt_mul_left hinputPos).mpr hlabelLt
      _ = (2 ^ remainingCost h 9 * remainingOutput h 9) *
          remainingLabelProduct h 9 := hcut
  have hlower : remainingInput h 9 <
      2 ^ remainingCost h 9 * remainingOutput h 9 := by
    exact (Nat.mul_lt_mul_right hlabelPos).mp (by
      simpa only [Nat.mul_assoc] using hlowerScaled)
  have hupperScaled :
      (2 ^ remainingCost h 9 * remainingOutput h 9) *
          remainingLabelProduct h 9 <
        (2 * remainingInput h 9) * remainingLabelProduct h 9 := by
    calc
      (2 ^ remainingCost h 9 * remainingOutput h 9) *
          remainingLabelProduct h 9 =
          remainingInput h 9 * remainingSuccessorProduct h 9 := hcut.symm
      _ < remainingInput h 9 *
          (2 * remainingLabelProduct h 9) :=
        (Nat.mul_lt_mul_left hinputPos).mpr habundanceLt
      _ = (2 * remainingInput h 9) *
          remainingLabelProduct h 9 := by ac_rfl
  have hupper : 2 ^ remainingCost h 9 * remainingOutput h 9 <
      2 * remainingInput h 9 := by
    exact (Nat.mul_lt_mul_right hlabelPos).mp hupperScaled
  rcases hinput with hinput | hinput
  · rw [hinput] at hlower hupper
    rcases hcost with hcost | hcost
    · rw [hcost] at hlower hupper
      norm_num at hlower hupper
      omega
    · rw [hcost] at hlower hupper
      norm_num at hlower hupper
      omega
  · rcases hcost with hcost | hcost
    · rw [hinput] at hlower hupper
      rw [hcost] at hlower hupper ⊢
      norm_num at hlower hupper ⊢
      omega
    · rw [hinput] at hlower hupper
      rw [hcost] at hlower hupper ⊢
      norm_num at hlower hupper ⊢
      omega

/-- The four-row ceiling for a remaining repeated `5`.  Removing the
compulsory rows `3²` and `5^e` leaves at most two rows; each of those has
prime base at least seven. -/
theorem x9_repeated_five_abundance_ceiling {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveRepeated : 2 ≤ n.factorization 5)
    (hfiveRemaining : 5 ∈ remainingVertices h 9) :
    9 * remainingSuccessorProduct h 9 <
      16 * remainingLabelProduct h 9 := by
  classical
  let R := remainingVertices h 9
  let E := (R.erase 3).erase 5
  have hthreeRemaining : 3 ∈ R := by
    exact lowRepeatedVertices_subset_remaining h 9 hthree
  have hfiveR : 5 ∈ R := hfiveRemaining
  have hfiveErase : 5 ∈ R.erase 3 := by
    exact Finset.mem_erase.mpr ⟨by norm_num, hfiveR⟩
  have hRsplit : R = insert 3 (insert 5 E) := by
    calc
      R = insert 3 (R.erase 3) := (Finset.insert_erase hthreeRemaining).symm
      _ = insert 3 (insert 5 E) := by
        rw [show R.erase 3 = insert 5 E from
          (Finset.insert_erase hfiveErase).symm]
  have hthreeNotE : 3 ∉ E := by
    simp [E]
  have hfiveNotE : 5 ∉ E := by
    simp [E]
  have hcardR := (x9_repeated_five_remaining_constraints
    h hthree hfiveRepeated hfiveRemaining).1
  change R.card = 3 ∨ R.card = 4 at hcardR
  have hcardEraseThree : (R.erase 3).card + 1 = R.card := by
    simpa using Finset.card_erase_add_one hthreeRemaining
  have hcardE : E.card + 1 = (R.erase 3).card := by
    simpa [E] using Finset.card_erase_add_one hfiveErase
  have hcardEle : E.card ≤ 2 := by
    rcases hcardR with hcardR | hcardR <;> omega
  have hthreeExp : n.factorization 3 = 2 :=
    (mem_lowRepeatedVertices_nine hthree).2
  have hfiveLabel : 25 ≤ rowLabel n 5 := by
    rw [rowLabel]
    simpa using
      Nat.pow_le_pow_right (by norm_num : 0 < (5 : ℕ)) hfiveRepeated
  have hfiveFactor :
      25 * rowSuccessor n 5 ≤ 26 * rowLabel n 5 := by
    change 25 * (rowLabel n 5 + 1) ≤ 26 * rowLabel n 5
    omega
  have hextraFactor : ∀ p ∈ E,
      7 * rowSuccessor n p ≤ 8 * rowLabel n p := by
    intro p hp
    have hpErase5 : p ∈ R.erase 3 := (Finset.mem_erase.mp hp).2
    have hpR : p ∈ R := (Finset.mem_erase.mp hpErase5).2
    have hpOdd := remainingVertices_subset_oddVertices h 9 hpR
    have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase hpOdd)
    have hpNeThree : p ≠ 3 := (Finset.mem_erase.mp hpErase5).1
    have hpNeFive : p ≠ 5 := (Finset.mem_erase.mp hp).1
    have hpOddNat : Odd p :=
      hpPrime.odd_of_ne_two (Finset.mem_erase.mp hpOdd).1
    have hpTwo : 2 ≤ p := hpPrime.two_le
    have hpGe : 7 ≤ p := by
      obtain ⟨k, hk⟩ := hpOddNat
      omega
    have hpDvdN : p ∣ n := Nat.dvd_of_mem_primeFactors
      (Finset.mem_of_mem_erase hpOdd)
    have hpExp : 1 ≤ n.factorization p :=
      (hpPrime.factorization_pos_of_dvd h.2.ne' hpDvdN)
    have hpLabel : 7 ≤ rowLabel n p := by
      rw [rowLabel]
      exact hpGe.trans (by
        simpa using Nat.pow_le_pow_right hpPrime.pos hpExp)
    change 7 * (rowLabel n p + 1) ≤ 8 * rowLabel n p
    omega
  have hextraProduct :
      49 * (∏ p ∈ E, rowSuccessor n p) ≤
        64 * (∏ p ∈ E, rowLabel n p) := by
    have hcardCases : E.card = 0 ∨ E.card = 1 ∨ E.card = 2 := by omega
    rcases hcardCases with hzero | hone | htwo
    · have hEempty : E = ∅ := Finset.card_eq_zero.mp hzero
      simp [hEempty]
    · obtain ⟨p, hE⟩ := Finset.card_eq_one.mp hone
      have hp : 7 * rowSuccessor n p ≤ 8 * rowLabel n p :=
        hextraFactor p (by simp [hE])
      rw [hE]
      simp only [Finset.prod_singleton] at hp ⊢
      omega
    · obtain ⟨p, q, hpq, hE⟩ := Finset.card_eq_two.mp htwo
      have hp : 7 * rowSuccessor n p ≤ 8 * rowLabel n p :=
        hextraFactor p (by simp [hE])
      have hq : 7 * rowSuccessor n q ≤ 8 * rowLabel n q :=
        hextraFactor q (by simp [hE])
      have hmul := Nat.mul_le_mul hp hq
      have hpNot : p ∉ ({q} : Finset ℕ) := by simpa using hpq
      rw [hE, Finset.prod_insert hpNot, Finset.prod_singleton,
        Finset.prod_insert hpNot, Finset.prod_singleton]
      nlinarith
  have hlabelsEPos : 0 < ∏ p ∈ E, rowLabel n p := by
    exact Finset.prod_pos fun p hp ↦ by
      have hpErase5 : p ∈ R.erase 3 := (Finset.mem_erase.mp hp).2
      have hpR : p ∈ R := (Finset.mem_erase.mp hpErase5).2
      have hpOdd := remainingVertices_subset_oddVertices h 9 hpR
      have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase hpOdd)
      exact pow_pos hpPrime.pos _
  have hcombined := Nat.mul_le_mul hfiveFactor hextraProduct
  let x := rowSuccessor n 5 * (∏ p ∈ E, rowSuccessor n p)
  let y := rowLabel n 5 * (∏ p ∈ E, rowLabel n p)
  have hxy : 1225 * x ≤ 1664 * y := by
    dsimp [x, y]
    nlinarith
  have hyPos : 0 < y := by
    dsimp [y]
    exact mul_pos (lt_of_lt_of_le (by norm_num) hfiveLabel) hlabelsEPos
  have hfinal : 90 * x < 144 * y := by omega
  rw [remainingSuccessorProduct, remainingLabelProduct]
  change 9 * (∏ p ∈ R, rowSuccessor n p) <
    16 * (∏ p ∈ R, rowLabel n p)
  rw [hRsplit]
  have hthreeNotInsert : 3 ∉ insert 5 E := by
    simp [hthreeNotE]
  rw [Finset.prod_insert hthreeNotInsert, Finset.prod_insert hfiveNotE,
    Finset.prod_insert hthreeNotInsert, Finset.prod_insert hfiveNotE]
  rw [show rowSuccessor n 3 = 10 by simp [rowSuccessor, rowLabel, hthreeExp],
    show rowLabel n 3 = 9 by simp [rowLabel, hthreeExp]]
  dsimp [x, y] at hfinal
  nlinarith

/-- The corresponding four-row ceiling when the row at `5` is simple. -/
theorem x9_simple_five_abundance_ceiling {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveSimple : n.factorization 5 = 1) :
    9 * remainingSuccessorProduct h 9 <
      16 * remainingLabelProduct h 9 := by
  classical
  let R := remainingVertices h 9
  let E := (R.erase 3).erase 5
  have hthreeRemaining : 3 ∈ R :=
    lowRepeatedVertices_subset_remaining h 9 hthree
  have hfiveR : 5 ∈ R :=
    five_mem_remaining_of_simple_and_three_mem_low_nine
      h hthree hfiveSimple
  have hfiveErase : 5 ∈ R.erase 3 :=
    Finset.mem_erase.mpr ⟨by norm_num, hfiveR⟩
  have hRsplit : R = insert 3 (insert 5 E) := by
    calc
      R = insert 3 (R.erase 3) := (Finset.insert_erase hthreeRemaining).symm
      _ = insert 3 (insert 5 E) := by
        rw [show R.erase 3 = insert 5 E from
          (Finset.insert_erase hfiveErase).symm]
  have hthreeNotE : 3 ∉ E := by simp [E]
  have hfiveNotE : 5 ∉ E := by simp [E]
  have hcardEraseThree : (R.erase 3).card + 1 = R.card := by
    simpa using Finset.card_erase_add_one hthreeRemaining
  have hcardE : E.card + 1 = (R.erase 3).card := by
    simpa [E] using Finset.card_erase_add_one hfiveErase
  have hcardR : R.card ≤ 4 := remainingVertices_nine_card_le_four h
  have hcardEle : E.card ≤ 2 := by omega
  have hthreeExp : n.factorization 3 = 2 :=
    (mem_lowRepeatedVertices_nine hthree).2
  have hfiveFactor :
      5 * rowSuccessor n 5 ≤ 6 * rowLabel n 5 := by
    simp [rowSuccessor, rowLabel, hfiveSimple]
  have hextraFactor : ∀ p ∈ E,
      7 * rowSuccessor n p ≤ 8 * rowLabel n p := by
    intro p hp
    have hpErase5 : p ∈ R.erase 3 := (Finset.mem_erase.mp hp).2
    have hpR : p ∈ R := (Finset.mem_erase.mp hpErase5).2
    have hpOdd := remainingVertices_subset_oddVertices h 9 hpR
    have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
      (Finset.mem_of_mem_erase hpOdd)
    have hpNeThree : p ≠ 3 := (Finset.mem_erase.mp hpErase5).1
    have hpNeFive : p ≠ 5 := (Finset.mem_erase.mp hp).1
    have hpOddNat : Odd p :=
      hpPrime.odd_of_ne_two (Finset.mem_erase.mp hpOdd).1
    have hpGe : 7 ≤ p := by
      obtain ⟨k, hk⟩ := hpOddNat
      have hpTwo : 2 ≤ p := hpPrime.two_le
      omega
    have hpDvdN : p ∣ n := Nat.dvd_of_mem_primeFactors
      (Finset.mem_of_mem_erase hpOdd)
    have hpExp : 1 ≤ n.factorization p :=
      hpPrime.factorization_pos_of_dvd h.2.ne' hpDvdN
    have hpLabel : 7 ≤ rowLabel n p := by
      rw [rowLabel]
      exact hpGe.trans (by
        simpa using Nat.pow_le_pow_right hpPrime.pos hpExp)
    change 7 * (rowLabel n p + 1) ≤ 8 * rowLabel n p
    omega
  have hextraProduct :
      49 * (∏ p ∈ E, rowSuccessor n p) ≤
        64 * (∏ p ∈ E, rowLabel n p) := by
    have hcardCases : E.card = 0 ∨ E.card = 1 ∨ E.card = 2 := by omega
    rcases hcardCases with hzero | hone | htwo
    · have hEempty : E = ∅ := Finset.card_eq_zero.mp hzero
      simp [hEempty]
    · obtain ⟨p, hE⟩ := Finset.card_eq_one.mp hone
      have hp := hextraFactor p (by simp [hE])
      rw [hE]
      simp only [Finset.prod_singleton] at hp ⊢
      omega
    · obtain ⟨p, q, hpq, hE⟩ := Finset.card_eq_two.mp htwo
      have hp := hextraFactor p (by simp [hE])
      have hq := hextraFactor q (by simp [hE])
      have hmul := Nat.mul_le_mul hp hq
      have hpNot : p ∉ ({q} : Finset ℕ) := by simpa using hpq
      rw [hE, Finset.prod_insert hpNot, Finset.prod_singleton,
        Finset.prod_insert hpNot, Finset.prod_singleton]
      nlinarith
  have hlabelsEPos : 0 < ∏ p ∈ E, rowLabel n p := by
    exact Finset.prod_pos fun p hp ↦ by
      have hpErase5 : p ∈ R.erase 3 := (Finset.mem_erase.mp hp).2
      have hpR : p ∈ R := (Finset.mem_erase.mp hpErase5).2
      have hpOdd := remainingVertices_subset_oddVertices h 9 hpR
      have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase hpOdd)
      exact pow_pos hpPrime.pos _
  have hcombined := Nat.mul_le_mul hfiveFactor hextraProduct
  let x := rowSuccessor n 5 * (∏ p ∈ E, rowSuccessor n p)
  let y := rowLabel n 5 * (∏ p ∈ E, rowLabel n p)
  have hxy : 245 * x ≤ 384 * y := by
    dsimp [x, y]
    nlinarith
  have hyPos : 0 < y := by
    dsimp [y]
    exact mul_pos (by simp [rowLabel, hfiveSimple]) hlabelsEPos
  have hfinal : 90 * x < 144 * y := by omega
  rw [remainingSuccessorProduct, remainingLabelProduct]
  change 9 * (∏ p ∈ R, rowSuccessor n p) <
    16 * (∏ p ∈ R, rowLabel n p)
  rw [hRsplit]
  have hthreeNotInsert : 3 ∉ insert 5 E := by simp [hthreeNotE]
  rw [Finset.prod_insert hthreeNotInsert, Finset.prod_insert hfiveNotE,
    Finset.prod_insert hthreeNotInsert, Finset.prod_insert hfiveNotE]
  rw [show rowSuccessor n 3 = 10 by
      simp [rowSuccessor, rowLabel, hthreeExp],
    show rowLabel n 3 = 9 by simp [rowLabel, hthreeExp]]
  dsimp [x, y] at hfinal
  nlinarith

/-- The two independently bounded sides of the exact cut are incompatible:
a repeated row at base `5` cannot remain outside the stopped closure at
threshold nine. -/
theorem x9_repeated_five_not_remaining {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveRepeated : 2 ≤ n.factorization 5) :
    5 ∉ remainingVertices h 9 := by
  intro hfiveRemaining
  have hmult := x9_repeated_five_cut_multiplier
    h hthree hfiveRepeated hfiveRemaining
  have hceiling := x9_repeated_five_abundance_ceiling
    h hthree hfiveRepeated hfiveRemaining
  have hinput := (x9_repeated_five_remaining_constraints
    h hthree hfiveRepeated hfiveRemaining).2.2
  have hcut := exact_remaining_cut_identity h 9
  rw [hmult] at hcut
  rcases hinput with hinput | hinput
  · rw [hinput] at hcut
    have habundance := remaining_abundance_lt_two h 9
    have hscaled :
        3 * remainingSuccessorProduct h 9 <
          3 * (2 * remainingLabelProduct h 9) :=
      (Nat.mul_lt_mul_left (by norm_num : 0 < (3 : ℕ))).mpr habundance
    rw [hcut] at hscaled
    omega
  · rw [hinput] at hcut
    exact (ne_of_lt hceiling) hcut

/-- In the repeated-five phase the remaining complement is exactly the
singleton row `3²`; the repeated row at `5` belongs to the stopped closure. -/
theorem x9_repeated_five_remaining_eq_singleton {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveRepeated : 2 ≤ n.factorization 5) :
    remainingVertices h 9 = {3} ∧ 5 ∈ stoppedVertices h 9 := by
  classical
  have hthreeRemaining : 3 ∈ remainingVertices h 9 :=
    lowRepeatedVertices_subset_remaining h 9 hthree
  have hthreeExp : n.factorization 3 = 2 :=
    (mem_lowRepeatedVertices_nine hthree).2
  have hfiveNotRemaining : 5 ∉ remainingVertices h 9 :=
    x9_repeated_five_not_remaining h hthree hfiveRepeated
  have hfiveStopped : 5 ∈ stoppedVertices h 9 := by
    rcases x9_five_phase_dichotomy h hthree with hsimple | hrepeated
    · omega
    · rcases hrepeated.2 with hstopped | hremaining
      · exact hstopped
      · exact (hfiveNotRemaining hremaining).elim
  have hfiveExterior : 5 ∈ remainingExteriorVertices h 9 := by
    have hfiveOdd := five_mem_oddVertices_of_three_mem_low_nine h hthree
    exact Finset.mem_sdiff.mpr ⟨hfiveOdd, hfiveNotRemaining⟩
  have hfiveDvdSuccessors : 5 ∣ remainingSuccessorProduct h 9 := by
    rw [remainingSuccessorProduct]
    exact (show 5 ∣ rowSuccessor n 3 by
      simp [rowSuccessor, rowLabel, hthreeExp]).trans
        (Finset.dvd_prod_of_mem (f := fun p ↦ rowSuccessor n p)
          hthreeRemaining)
  have hsuccessorsNe : remainingSuccessorProduct h 9 ≠ 0 :=
    remainingSuccessorProduct_ne_zero h 9
  have hfiveFacPos : 0 <
      (remainingSuccessorProduct h 9).factorization 5 :=
    (Nat.prime_five.dvd_iff_one_le_factorization hsuccessorsNe).mp
      hfiveDvdSuccessors
  have hfiveDvdOutput : 5 ∣ remainingOutput h 9 := by
    rw [remainingOutput]
    exact (dvd_pow_self 5 (ne_of_gt hfiveFacPos)).trans
      (Finset.dvd_prod_of_mem
        (f := fun q ↦ q ^ (remainingSuccessorProduct h 9).factorization q)
        hfiveExterior)
  have houtputPos : 0 < remainingOutput h 9 := by
    rw [remainingOutput]
    exact Finset.prod_pos fun q hq ↦ by
      have hqPrime : q.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase (Finset.mem_sdiff.mp hq).1)
      exact pow_pos hqPrime.pos _
  have hnonempty : (remainingVertices h 9).Nonempty :=
    ⟨3, hthreeRemaining⟩
  have hbounds := remaining_cut_multiplier_bounds_of_nonempty h 9 hnonempty
  have hinputLe : remainingInput h 9 ≤ 9 :=
    Nat.le_of_dvd (by norm_num) (remainingInput_nine_dvd_nine h)
  have hcostPos : 1 ≤ remainingCost h 9 := by
    have hcardPos : 1 ≤ (remainingVertices h 9).card := by
      simpa using Finset.card_pos.mpr hnonempty
    exact hcardPos.trans (remainingVertices_card_le_remainingCost h 9)
  have hcostLe : remainingCost h 9 ≤ 1 := by
    by_contra hnot
    have hcostTwo : 2 ≤ remainingCost h 9 := by omega
    have hpow : 4 ≤ 2 ^ remainingCost h 9 := by
      simpa using Nat.pow_le_pow_right (by norm_num : 0 < (2 : ℕ)) hcostTwo
    have htwenty : 20 ≤
        2 ^ remainingCost h 9 * remainingOutput h 9 := by
      nlinarith [Nat.le_of_dvd houtputPos hfiveDvdOutput]
    omega
  have hcost : remainingCost h 9 = 1 := by omega
  have hcardLe : (remainingVertices h 9).card ≤ 1 := by
    exact (remainingVertices_card_le_remainingCost h 9).trans_eq hcost
  have hremaining : remainingVertices h 9 = {3} := by
    have hcardEq : (remainingVertices h 9).card = 1 := by
      have hcardPos := Finset.card_pos.mpr hnonempty
      omega
    obtain ⟨p, hp⟩ := Finset.card_eq_one.mp hcardEq
    have hpThree : p = 3 := by
      have : 3 ∈ ({p} : Finset ℕ) := by simpa only [← hp] using hthreeRemaining
      exact (Finset.mem_singleton.mp this).symm
    simpa only [hpThree] using hp
  exact ⟨hremaining, hfiveStopped⟩

/-- In the simple-five phase, any nontrivial exterior output would contain a
prime at least seven.  The threshold-nine cut has too little room for that
once the compulsory rows `3²` and `5` spend two dyadic units. -/
theorem x9_simple_five_output_eq_one {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveSimple : n.factorization 5 = 1) :
    remainingOutput h 9 = 1 := by
  classical
  have hthreeRemaining : 3 ∈ remainingVertices h 9 :=
    lowRepeatedVertices_subset_remaining h 9 hthree
  have hfiveRemaining : 5 ∈ remainingVertices h 9 :=
    five_mem_remaining_of_simple_and_three_mem_low_nine
      h hthree hfiveSimple
  have hnonempty : (remainingVertices h 9).Nonempty :=
    ⟨3, hthreeRemaining⟩
  have hbounds := remaining_cut_multiplier_bounds_of_nonempty h 9 hnonempty
  have hinputLe : remainingInput h 9 ≤ 9 :=
    Nat.le_of_dvd (by norm_num) (remainingInput_nine_dvd_nine h)
  have hpairSubset : ({3, 5} : Finset ℕ) ⊆ remainingVertices h 9 := by
    intro p hp
    simp only [Finset.mem_insert, Finset.mem_singleton] at hp
    rcases hp with rfl | rfl
    · exact hthreeRemaining
    · exact hfiveRemaining
  have hcardTwo : 2 ≤ (remainingVertices h 9).card := by
    have := Finset.card_le_card hpairSubset
    norm_num at this ⊢
    exact this
  have hcostTwo : 2 ≤ remainingCost h 9 :=
    hcardTwo.trans (remainingVertices_card_le_remainingCost h 9)
  by_contra houtputNe
  obtain ⟨q, hqPrime, hqDvdOutput⟩ :=
    Nat.exists_prime_and_dvd houtputNe
  have houtputPos : 0 < remainingOutput h 9 := by
    rw [remainingOutput]
    exact Finset.prod_pos fun p hp ↦ by
      have hpPrime : p.Prime := Nat.prime_of_mem_primeFactors
        (Finset.mem_of_mem_erase (Finset.mem_sdiff.mp hp).1)
      exact pow_pos hpPrime.pos _
  have hqFacPos : 0 < (remainingOutput h 9).factorization q :=
    (hqPrime.dvd_iff_one_le_factorization (ne_of_gt houtputPos)).mp
      hqDvdOutput
  have hExteriorSubset : remainingExteriorVertices h 9 ⊆ n.primeFactors := by
    intro p hp
    exact Finset.mem_of_mem_erase (Finset.mem_sdiff.mp hp).1
  have hqExterior : q ∈ remainingExteriorVertices h 9 := by
    by_contra hnot
    rw [remainingOutput,
      factorization_prime_power_product hExteriorSubset] at hqFacPos
    simp [hnot] at hqFacPos
  have hqSuccessorPos : 0 <
      (remainingSuccessorProduct h 9).factorization q := by
    rw [remainingOutput,
      factorization_prime_power_product hExteriorSubset] at hqFacPos
    simpa [hqExterior] using hqFacPos
  have hqRepeated :=
    remaining_exterior_valuation_positive_implies_repeated
      h 9 hqExterior hqSuccessorPos
  have hqNeTwo : q ≠ 2 :=
    (Finset.mem_erase.mp (Finset.mem_sdiff.mp hqExterior).1).1
  have hqNeThree : q ≠ 3 := by
    intro hq
    subst q
    exact (Finset.mem_sdiff.mp hqExterior).2 hthreeRemaining
  have hqNeFive : q ≠ 5 := by
    intro hq
    subst q
    exact (Finset.mem_sdiff.mp hqExterior).2 hfiveRemaining
  have hqGe : 7 ≤ q := by
    have hqTwo := hqPrime.two_le
    have hqOdd := hqPrime.odd_of_ne_two hqNeTwo
    obtain ⟨k, hk⟩ := hqOdd
    omega
  have hqLeOutput : q ≤ remainingOutput h 9 :=
    Nat.le_of_dvd houtputPos hqDvdOutput
  have hpow : 4 ≤ 2 ^ remainingCost h 9 := by
    simpa using Nat.pow_le_pow_right (by norm_num : 0 < (2 : ℕ)) hcostTwo
  have htwentyEight : 28 ≤
      2 ^ remainingCost h 9 * remainingOutput h 9 := by
    nlinarith
  omega

/-- In the simple-five phase the remaining complement is exactly the terminal
pair `{3²,5}`. -/
theorem x9_simple_five_remaining_eq_pair {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n)
    (hthree : 3 ∈ lowRepeatedVertices n 9)
    (hfiveSimple : n.factorization 5 = 1) :
    remainingVertices h 9 = {3, 5} := by
  classical
  have hthreeRemaining : 3 ∈ remainingVertices h 9 :=
    lowRepeatedVertices_subset_remaining h 9 hthree
  have hfiveRemaining : 5 ∈ remainingVertices h 9 :=
    five_mem_remaining_of_simple_and_three_mem_low_nine
      h hthree hfiveSimple
  have hnonempty : (remainingVertices h 9).Nonempty :=
    ⟨3, hthreeRemaining⟩
  have houtput := x9_simple_five_output_eq_one h hthree hfiveSimple
  have hbounds := remaining_cut_multiplier_bounds_of_nonempty h 9 hnonempty
  have hinput := remainingInput_nine_eq_three_or_nine_of_nonempty h hnonempty
  have hceiling := x9_simple_five_abundance_ceiling h hthree hfiveSimple
  have hcut := exact_remaining_cut_identity h 9
  rw [houtput, mul_one] at hbounds hcut
  have hcost : remainingCost h 9 = 2 := by
    rcases hinput with hinput | hinput
    · rw [hinput] at hbounds
      have : remainingCost h 9 = 2 := by
        have hle := remainingCost_nine_le_four h
        interval_cases hcostVal : remainingCost h 9 <;>
          norm_num [hcostVal] at hbounds <;> omega
      exact this
    · rw [hinput] at hbounds hcut
      have hcostFour : remainingCost h 9 = 4 := by
        have hle := remainingCost_nine_le_four h
        interval_cases hcostVal : remainingCost h 9 <;>
          norm_num [hcostVal] at hbounds <;> omega
      rw [hcostFour] at hcut
      norm_num at hcut
      exact False.elim ((ne_of_lt hceiling) hcut)
  have hcardLe : (remainingVertices h 9).card ≤ 2 :=
    (remainingVertices_card_le_remainingCost h 9).trans_eq hcost
  have hpairSubset : ({3, 5} : Finset ℕ) ⊆ remainingVertices h 9 := by
    intro p hp
    simp only [Finset.mem_insert, Finset.mem_singleton] at hp
    rcases hp with rfl | rfl
    · exact hthreeRemaining
    · exact hfiveRemaining
  exact (Finset.eq_of_subset_of_card_le hpairSubset (by
    norm_num
    exact hcardLe)).symm

/-- Full threshold-nine classification of the remaining complement, including
the exact cut data in both nonempty phases. -/
theorem x9_remaining_complement_classification {n : ℕ}
    (h : Erdos1052.IsUnitaryPerfect n) :
    remainingVertices h 9 = ∅ ∨
      (n.factorization 3 = 2 ∧ n.factorization 5 = 1 ∧
        remainingVertices h 9 = {3, 5} ∧
        remainingInput h 9 = 3 ∧ remainingCost h 9 = 2 ∧
        remainingOutput h 9 = 1) ∨
      (n.factorization 3 = 2 ∧ 2 ≤ n.factorization 5 ∧
        5 ∈ stoppedVertices h 9 ∧ remainingVertices h 9 = {3} ∧
        remainingInput h 9 = 9 ∧ remainingCost h 9 = 1 ∧
        remainingOutput h 9 = 5) := by
  classical
  rcases x9_remaining_empty_or_contains_three_squared h with
      hempty | ⟨hthreeRemaining, hthreeExp⟩
  · exact Or.inl hempty
  · have hthreeOdd := remainingVertices_subset_oddVertices h 9 hthreeRemaining
    have hthreeLow : 3 ∈ lowRepeatedVertices n 9 := by
      apply Finset.mem_filter.mpr
      constructor
      · exact Finset.mem_filter.mpr ⟨hthreeOdd, by omega⟩
      · simp [rowLabel, hthreeExp]
    rcases x9_five_phase_dichotomy h hthreeLow with
        ⟨hfiveSimple, _⟩ | ⟨hfiveRepeated, _⟩
    · right
      left
      have hremaining :=
        x9_simple_five_remaining_eq_pair h hthreeLow hfiveSimple
      have hcut :=
        x9_simple_five_pair_cut_data h hremaining hthreeExp hfiveSimple
      exact ⟨hthreeExp, hfiveSimple, hremaining, hcut⟩
    · right
      right
      have hphase :=
        x9_repeated_five_remaining_eq_singleton h hthreeLow hfiveRepeated
      have hcut :=
        x9_repeated_five_singleton_cut_data h hphase.1 hthreeExp
      exact ⟨hthreeExp, hfiveRepeated, hphase.2, hphase.1, hcut⟩

end Erdos1052ActualStoppedClosure

#print axioms Erdos1052ActualStoppedClosure.remainingLabelProduct_lt_successorProduct_of_nonempty
#print axioms Erdos1052ActualStoppedClosure.remaining_cut_multiplier_bounds_of_nonempty
#print axioms Erdos1052ActualStoppedClosure.x9_repeated_five_cut_multiplier
#print axioms Erdos1052ActualStoppedClosure.x9_repeated_five_abundance_ceiling
#print axioms Erdos1052ActualStoppedClosure.x9_simple_five_abundance_ceiling
#print axioms Erdos1052ActualStoppedClosure.x9_repeated_five_not_remaining
#print axioms Erdos1052ActualStoppedClosure.x9_repeated_five_remaining_eq_singleton
#print axioms Erdos1052ActualStoppedClosure.x9_simple_five_output_eq_one
#print axioms Erdos1052ActualStoppedClosure.x9_simple_five_remaining_eq_pair
#print axioms Erdos1052ActualStoppedClosure.x9_remaining_complement_classification
