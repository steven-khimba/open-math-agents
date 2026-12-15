import Mathlib.NumberTheory.LucasPrimality
import Mathlib.Tactic

set_option maxRecDepth 100000

namespace Erdos939

namespace LucasCertificate

/-- Binary square-and-multiply in `Nat`, reducing after every multiplication. -/
def modPow (p a : ℕ) : ℕ → ℕ :=
  Nat.binaryRec' (1 % p) fun b _ _ r =>
    if b then (r * r * a) % p else (r * r) % p

private theorem modPow_bit (p a n : ℕ) (b : Bool) (h : n = 0 → b = true) :
    modPow p a (Nat.bit b n) =
      if b then (modPow p a n * modPow p a n * a) % p
      else (modPow p a n * modPow p a n) % p := by
  simpa only [modPow] using
    (Nat.binaryRec'_eq (motive := fun _ => ℕ) b n h
      (zero := 1 % p)
      (bit := fun b _ _ r => if b then (r * r * a) % p else (r * r) % p))

/-- The binary evaluator represents ordinary exponentiation in `ZMod p`. -/
theorem modPow_spec (p a n : ℕ) :
    ((modPow p a n : ℕ) : ZMod p) = (a : ZMod p) ^ n := by
  induction n using Nat.binaryRec' with
  | zero => simp [modPow, ZMod.natCast_mod]
  | bit b n h ih =>
      cases b with
      | false =>
          rw [modPow_bit p a n false h]
          simp only [Bool.false_eq_true, ↓reduceIte, Nat.bit_false_apply,
            ZMod.natCast_mod, Nat.cast_mul, ih]
          rw [← pow_two, ← pow_mul]
          congr 1
          omega
      | true =>
          rw [modPow_bit p a n true h]
          simp only [↓reduceIte, Nat.bit_true_apply, ZMod.natCast_mod,
            Nat.cast_mul, ih, pow_succ]
          congr 1
          rw [← pow_two, ← pow_mul]
          congr 1
          omega

theorem pow_eq_of_modPow_eq {p a n r : ℕ} (h : modPow p a n = r) :
    (a : ZMod p) ^ n = (r : ZMod p) :=
  (modPow_spec p a n).symm.trans (congrArg (fun x : ℕ => (x : ZMod p)) h)

theorem pow_eq_one {p a n : ℕ} (h : modPow p a n = 1) :
    (a : ZMod p) ^ n = 1 := by
  simpa using pow_eq_of_modPow_eq h

theorem pow_ne_one {p a n r : ℕ} (h : modPow p a n = r)
    (hr : r % p ≠ 1 % p) : (a : ZMod p) ^ n ≠ 1 := by
  rw [pow_eq_of_modPow_eq h]
  intro heq
  have heq' : ((r : ℕ) : ZMod p) = ((1 : ℕ) : ZMod p) := by simpa using heq
  exact hr ((ZMod.natCast_eq_natCast_iff' r 1 p).mp heq')

theorem prime_of_factors (p a : ℕ) (qs : List ℕ)
    (hprod : qs.prod = p - 1)
    (hprime : ∀ q ∈ qs, Nat.Prime q)
    (ha : (a : ZMod p) ^ (p - 1) = 1)
    (hneq : ∀ q ∈ qs, (a : ZMod p) ^ ((p - 1) / q) ≠ 1) : Nat.Prime p := by
  apply lucas_primality p (a : ZMod p) ha
  intro q hq hdiv
  apply hneq q
  apply mem_list_primes_of_dvd_prod hq.prime
  · intro r hr
    exact (hprime r hr).prime
  · rw [hprod]
    exact hdiv

end LucasCertificate
private theorem prime_29078814248401 : Nat.Prime 29078814248401 := by
  refine LucasCertificate.prime_of_factors (p := 29078814248401) (a := 26)
    (qs := [2, 2, 2, 2, 3, 5, 5, 7, 17, 1201, 169553]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 29078814248400)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 21900516952647)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 14421480793297)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1570219624840)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 29078814248058)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1201 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 1201) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 14806057737438)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_169553 : (26 : ZMod 29078814248401) ^ ((29078814248401 - 1) / 169553) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 8686313601838)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_17
    · exact hne_1201
    · exact hne_169553

private theorem prime_10746341 : Nat.Prime 10746341 := by
  refine LucasCertificate.prime_of_factors (p := 10746341) (a := 3)
    (qs := [2, 2, 5, 11, 48847]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 10746341) ^ ((10746341 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 10746340)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (3 : ZMod 10746341) ^ ((10746341 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 6403810)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (3 : ZMod 10746341) ^ ((10746341 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9922798)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_48847 : (3 : ZMod 10746341) ^ ((10746341 - 1) / 48847) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 864871)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_5
    · exact hne_11
    · exact hne_48847

private theorem prime_3421093417510114543 : Nat.Prime 3421093417510114543 := by
  refine LucasCertificate.prime_of_factors (p := 3421093417510114543) (a := 3)
    (qs := [2, 3, 7, 23, 1123, 293459, 10746341]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_10746341
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3421093417510114542)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1809471187469464874)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1557885139193585188)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3421088669948604600)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_1123 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 1123) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3190964525324633857)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_293459 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 293459) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1572588222917641538)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_10746341 : (3 : ZMod 3421093417510114543) ^ ((3421093417510114543 - 1) / 10746341) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1947475107312795512)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_23
    · exact hne_1123
    · exact hne_293459
    · exact hne_10746341

private theorem prime_13564461457 : Nat.Prime 13564461457 := by
  refine LucasCertificate.prime_of_factors (p := 13564461457) (a := 10)
    (qs := [2, 2, 2, 2, 3, 3, 7, 7, 13, 19, 43, 181]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 13564461456)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 659414752)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 13564343808)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12811611698)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_19 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 19) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 7354283309)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_43 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 43) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2048536126)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_181 : (10 : ZMod 13564461457) ^ ((13564461457 - 1) / 181) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1132807281)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_3
    · exact hne_7
    · exact hne_7
    · exact hne_13
    · exact hne_19
    · exact hne_43
    · exact hne_181

private theorem prime_402488219476647465854701 : Nat.Prime 402488219476647465854701 := by
  refine LucasCertificate.prime_of_factors (p := 402488219476647465854701) (a := 6)
    (qs := [2, 2, 3, 5, 5, 7, 29, 113, 911, 4733, 13564461457]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_13564461457
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 402488219476647465854700)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 57349408746627543130911)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 277645886499624542164102)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 25970033723941526042520)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_29 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 29) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 117649)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_113 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 113) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 214417464591983328782157)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_911 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 911) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 29823435858844902666352)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4733 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 4733) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 259740329791202976958983)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13564461457 : (6 : ZMod 402488219476647465854701) ^ ((402488219476647465854701 - 1) / 13564461457) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 41469317517565739231688)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_5
    · exact hne_5
    · exact hne_7
    · exact hne_29
    · exact hne_113
    · exact hne_911
    · exact hne_4733
    · exact hne_13564461457

private theorem prime_5643970091 : Nat.Prime 5643970091 := by
  refine LucasCertificate.prime_of_factors (p := 5643970091) (a := 6)
    (qs := [2, 5, 11, 47, 59, 18503]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (6 : ZMod 5643970091) ^ ((5643970091 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5643970090)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (6 : ZMod 5643970091) ^ ((5643970091 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 270422060)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (6 : ZMod 5643970091) ^ ((5643970091 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2443605299)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_47 : (6 : ZMod 5643970091) ^ ((5643970091 - 1) / 47) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 251072804)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_59 : (6 : ZMod 5643970091) ^ ((5643970091 - 1) / 59) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5643483841)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_18503 : (6 : ZMod 5643970091) ^ ((5643970091 - 1) / 18503) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1151691559)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_11
    · exact hne_47
    · exact hne_59
    · exact hne_18503

private theorem prime_5408467 : Nat.Prime 5408467 := by
  refine LucasCertificate.prime_of_factors (p := 5408467) (a := 2)
    (qs := [2, 3, 7, 131, 983]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 5408467) ^ ((5408467 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5408466)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (2 : ZMod 5408467) ^ ((5408467 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5278170)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (2 : ZMod 5408467) ^ ((5408467 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 3381975)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_131 : (2 : ZMod 5408467) ^ ((5408467 - 1) / 131) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1331070)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_983 : (2 : ZMod 5408467) ^ ((5408467 - 1) / 983) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 187947)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_131
    · exact hne_983

private theorem prime_15954977651 : Nat.Prime 15954977651 := by
  refine LucasCertificate.prime_of_factors (p := 15954977651) (a := 6)
    (qs := [2, 5, 5, 59, 5408467]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_5408467
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (6 : ZMod 15954977651) ^ ((15954977651 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 15954977650)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (6 : ZMod 15954977651) ^ ((15954977651 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 270840023)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_59 : (6 : ZMod 15954977651) ^ ((15954977651 - 1) / 59) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5706712224)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5408467 : (6 : ZMod 15954977651) ^ ((15954977651 - 1) / 5408467) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 13241194392)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_5
    · exact hne_5
    · exact hne_59
    · exact hne_5408467

private theorem prime_12834296892228605022580847123 : Nat.Prime 12834296892228605022580847123 := by
  refine LucasCertificate.prime_of_factors (p := 12834296892228605022580847123) (a := 2)
    (qs := [2, 11, 17, 19, 31, 647, 5643970091, 15954977651]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_5643970091
    · exact prime_15954977651
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 12834296892228605022580847122)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_11 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 11) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 418609)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_17 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 17) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9730142005130531525787047548)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_19 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 19) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 9199086948799871077300016230)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_31 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 31) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4202972702080637412781931134)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_647 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 647) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5480165550146055734292060367)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5643970091 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 5643970091) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 2907895197078619342750017674)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_15954977651 : (2 : ZMod 12834296892228605022580847123) ^ ((12834296892228605022580847123 - 1) / 15954977651) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 5294869499965804074922214921)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_11
    · exact hne_17
    · exact hne_19
    · exact hne_31
    · exact hne_647
    · exact hne_5643970091
    · exact hne_15954977651

private theorem prime_76312877 : Nat.Prime 76312877 := by
  refine LucasCertificate.prime_of_factors (p := 76312877) (a := 2)
    (qs := [2, 2, 229, 83311]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (2 : ZMod 76312877) ^ ((76312877 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 76312876)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_229 : (2 : ZMod 76312877) ^ ((76312877 - 1) / 229) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 53465422)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_83311 : (2 : ZMod 76312877) ^ ((76312877 - 1) / 83311) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 22079644)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_229
    · exact hne_83311

private theorem prime_4523827348561 : Nat.Prime 4523827348561 := by
  refine LucasCertificate.prime_of_factors (p := 4523827348561) (a := 17)
    (qs := [2, 2, 2, 2, 3, 5, 13, 19, 76312877]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_76312877
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (17 : ZMod 4523827348561) ^ ((4523827348561 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4523827348560)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (17 : ZMod 4523827348561) ^ ((4523827348561 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1861715046924)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_5 : (17 : ZMod 4523827348561) ^ ((4523827348561 - 1) / 5) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 1748242079342)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (17 : ZMod 4523827348561) ^ ((4523827348561 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 328169065327)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_19 : (17 : ZMod 4523827348561) ^ ((4523827348561 - 1) / 19) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 265058206027)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_76312877 : (17 : ZMod 4523827348561) ^ ((4523827348561 - 1) / 76312877) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 4216320497100)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_5
    · exact hne_13
    · exact hne_19
    · exact hne_76312877

private theorem prime_473140072358295326207 : Nat.Prime 473140072358295326207 := by
  refine LucasCertificate.prime_of_factors (p := 473140072358295326207) (a := 5)
    (qs := [2, 773, 67651, 4523827348561]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · exact prime_4523827348561
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (5 : ZMod 473140072358295326207) ^ ((473140072358295326207 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 473140072358295326206)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_773 : (5 : ZMod 473140072358295326207) ^ ((473140072358295326207 - 1) / 773) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 167369819559952425031)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_67651 : (5 : ZMod 473140072358295326207) ^ ((473140072358295326207 - 1) / 67651) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 350070917563622309122)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_4523827348561 : (5 : ZMod 473140072358295326207) ^ ((473140072358295326207 - 1) / 4523827348561) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 326843821397438400280)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_773
    · exact hne_67651
    · exact hne_4523827348561

private theorem prime_35610414405974739431643649 : Nat.Prime 35610414405974739431643649 := by
  refine LucasCertificate.prime_of_factors (p := 35610414405974739431643649) (a := 31)
    (qs := [2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 7, 7, 473140072358295326207]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · exact prime_473140072358295326207
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (31 : ZMod 35610414405974739431643649) ^ ((35610414405974739431643649 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 35610414405974739431643648)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (31 : ZMod 35610414405974739431643649) ^ ((35610414405974739431643649 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 24328705526889755481257551)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (31 : ZMod 35610414405974739431643649) ^ ((35610414405974739431643649 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 629357569)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_473140072358295326207 : (31 : ZMod 35610414405974739431643649) ^ ((35610414405974739431643649 - 1) / 473140072358295326207) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 23849580919185462489683068)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_7
    · exact hne_473140072358295326207

private theorem prime_446552337332115313019790343 : Nat.Prime 446552337332115313019790343 := by
  refine LucasCertificate.prime_of_factors (p := 446552337332115313019790343) (a := 3)
    (qs := [2, 3, 7, 13, 23, 31, 61, 307, 601, 27361, 27647, 134731]) ?_ ?_ ?_ ?_
  · norm_num
  · intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
    · norm_num
  · apply LucasCertificate.pow_eq_one
    norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
  ·
    have hne_2 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 2) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 446552337332115313019790342)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_3 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 3) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 407201970212909558549922436)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_7 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 7) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 16151927418241230984186)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_13 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 13) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 57490986915648233832896532)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_23 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 23) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 192089051610362482861707108)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_31 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 31) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 360722702334033556606757623)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_61 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 61) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 44585515090824931505523798)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_307 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 307) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 424485019412472053846728397)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_601 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 601) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 437724918998155733827836550)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_27361 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 27361) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 178852209588969293084231861)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_27647 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 27647) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 233334696122555397882011116)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    have hne_134731 : (3 : ZMod 446552337332115313019790343) ^ ((446552337332115313019790343 - 1) / 134731) ≠ 1 := by
      apply LucasCertificate.pow_ne_one (r := 267193610982331105142813852)
      · norm_num [LucasCertificate.modPow, Nat.binaryRec', Nat.binaryRec]
      · norm_num
    intro q hq
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hq
    rcases hq with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact hne_2
    · exact hne_3
    · exact hne_7
    · exact hne_13
    · exact hne_23
    · exact hne_31
    · exact hne_61
    · exact hne_307
    · exact hne_601
    · exact hne_27361
    · exact hne_27647
    · exact hne_134731

theorem witnessPrimes : ∀ p ∈ ([29078814248401, 3421093417510114543, 402488219476647465854701, 12834296892228605022580847123, 35610414405974739431643649, 446552337332115313019790343] : List ℕ), Nat.Prime p := by
  intro p hp
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl
  · exact prime_29078814248401
  · exact prime_3421093417510114543
  · exact prime_402488219476647465854701
  · exact prime_12834296892228605022580847123
  · exact prime_35610414405974739431643649
  · exact prime_446552337332115313019790343

end Erdos939
