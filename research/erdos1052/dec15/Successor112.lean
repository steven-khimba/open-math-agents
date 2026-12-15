import OAI.NumberTheory.Beal.Cyclic.RationalBounds

/-! A low-multiplicity successor factor for every prime base and exponent ≥ 7.
The two lists are hints. Their primality and the entire bounded coverage are
verified in Lean. No assumptions about factorisation software are needed. -/
namespace Erdos939
open OAI.NumberTheory.Beal
set_option maxHeartbeats 0

def smallHints : List ℕ :=
  [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89,
  97, 101, 103, 109, 113, 127, 131, 137, 139, 149, 151, 163, 167, 173, 179, 181, 191, 193, 199,
  223, 227, 229, 233, 239, 251, 257, 263, 271, 277, 281, 313, 317, 331, 353, 359, 367, 373, 397, 409,
  433, 439, 443, 449, 463, 487, 563, 569, 571, 587, 593, 613, 617, 619, 641, 659, 673, 677, 683,
  691, 743, 757, 787, 821, 853, 857, 859, 863, 881, 887, 907, 919, 937, 941, 947, 967, 991, 1021,
  1033, 1039, 1217, 1259, 1277, 1279, 1409, 1423, 1483, 1531, 1549, 1553, 1559, 1609, 1621, 1669,
  1699, 1741, 1747, 1861, 1867, 1873, 1879, 1933, 1973, 1979, 1999, 2011, 2029, 2087, 2113, 2131,
  2179, 2203, 2213, 2239, 2309, 2393, 2417, 2423, 2459, 2477, 2551, 2579, 2593, 2719, 2903, 2927,
  2953, 2963, 2971, 3001, 3019, 3049, 3079, 3163, 3167, 3181, 3301, 3331, 3347, 3391, 3469, 3527,
  3583, 3659, 3677, 3943, 3989, 4019, 4049, 4111, 4273, 4441, 4483, 4519, 4723, 4729, 5233, 5581,
  5641, 5743, 5791, 5851, 6151, 6379, 6451, 6571, 6619, 6829, 7159, 7321, 7459, 7591, 7741, 7789,
  7873, 7879, 7933, 7951, 7963, 8161, 9049, 11971, 17863, 20681, 65537, 274177, 351121, 757241, 9809507,
  426963241, 3348976027]

def largeHints : List ℕ :=
  [29078814248401, 3421093417510114543, 402488219476647465854701, 12834296892228605022580847123,
  35610414405974739431643649, 446552337332115313019790343]

def testSuccessor (p e : ℕ) : Bool :=
  let n := p^e + 1
  decide (e < 7) || decide (2^112 ≤ n) ||
    (smallHints ++ largeHints).any fun q => decide (q ∣ n) && !decide (q^3 ∣ n)

theorem checkSmall : smallHints.all (fun q => decide q.Prime) = true := by native_decide

theorem boundedSuccessors :
    (List.range 65536).all (fun p => !decide p.Prime ||
      (List.range 112).all (testSuccessor p)) = true := by native_decide

theorem noFullSuccessor (rb : Cyclic.RationalBounds)
    (large : ∀ q ∈ largeHints, Nat.Prime q) {p e : ℕ} (hp : p.Prime) (he : 7 ≤ e) :
    ¬ Full 3 (p^e+1) := by
  intro hf
  have hpos : 0 < p^e := pow_pos hp.pos _
  have prim : PrimitiveSum (p^e) 1 (p^e+1) :=
    ⟨hpos, by decide, Nat.succ_pos _, Nat.coprime_one_right _, Nat.coprime_one_left _,
      Nat.coprime_self_add_right.mpr (Nat.coprime_one_right _), Or.inr (Or.inr rfl)⟩
  have h1 : Full 3 1 := fun q hq hd => (hq.not_dvd_one hd).elim
  have h := rb.c3_lt prim ((Full.pow hp.pos e).mono he) h1 hf (by omega)
  have cut : p^e+1 < 2^112 := by omega
  have ep : e < 112 := by
    by_contra! hle
    have := (Nat.pow_le_pow_right (by decide : 0 < 2) hle).trans
      (Nat.pow_le_pow_left hp.two_le e)
    omega
  have pp : p < 65536 := by
    by_contra! hle
    have := (Nat.pow_le_pow_left hle 7).trans (Nat.pow_le_pow_right hp.pos he)
    omega
  have row := List.all_eq_true.mp boundedSuccessors p (List.mem_range.mpr pp)
  simp only [hp, decide_true, Bool.not_true, Bool.false_or] at row
  have cell := List.all_eq_true.mp row e (List.mem_range.mpr ep)
  simp only [testSuccessor, decide_eq_true_eq, Bool.or_eq_true, List.any_eq_true,
    Bool.and_eq_true, Bool.not_eq_true', decide_eq_false_iff_not] at cell
  rcases cell with (hl | hu) | ⟨q,hq,hd,hnd⟩
  · omega
  · omega
  have prime : q.Prime := by
    rcases List.mem_append.mp hq with hq | hq
    · exact of_decide_eq_true (List.all_eq_true.mp checkSmall q hq)
    · exact large q hq
  exact hnd ((prime.pow_dvd_iff_le_factorization (Nat.succ_ne_zero _)).mpr (hf q prime hd))

#print axioms noFullSuccessor
end Erdos939
