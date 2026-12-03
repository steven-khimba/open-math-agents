import ClassifySound
import Balance

set_option maxRecDepth 100000
set_option maxHeartbeats 0

open scoped BigOperators
open UnitaryBalance

namespace FermatObstructions

def primeCertificates : List (Nat × Nat × List (Nat × Nat)) :=
  [(2424833, 3, [(2, 16), (37, 1)]),
   (82488781, 2, [(2, 2), (3, 5), (5, 1), (11, 1), (1543, 1)]),
   (45177623, 5, [(2, 1), (7, 1), (47, 1), (68659, 1)]),
   (1084262953, 5, [(2, 3), (3, 1), (45177623, 1)]),
   (1143290228161321, 26, [(2, 3), (3, 2), (5, 1), (29, 1), (101, 1), (1084262953, 1)]),
   (72174509311, 3, [(2, 1), (3, 1), (5, 1), (11299, 1), (212923, 1)]),
   (514601075709020317, 5, [(2, 2), (3, 1), (594163, 1), (72174509311, 1)]),
   (43226490359557706629, 6, [(2, 2), (3, 1), (7, 1), (514601075709020317, 1)]),
   (7455602825647884208337395736200454918783366342657, 3, [(2, 11), (19, 1), (47, 1), (82488781, 1), (1143290228161321, 1), (43226490359557706629, 1)]),
   (5387983, 3, [(2, 1), (3, 1), (19, 1), (151, 1), (313, 1)]),
   (840525349, 6, [(2, 2), (3, 1), (13, 1), (5387983, 1)]),
   (7487189, 2, [(2, 2), (271, 1), (6907, 1)]),
   (17430175993, 10, [(2, 3), (3, 1), (97, 1), (7487189, 1)]),
   (20786739844323997, 2, [(2, 2), (3, 2), (157, 1), (211, 1), (17430175993, 1)]),
   (7397205338652138126604651761133609, 13, [(2, 3), (3, 1), (23, 1), (47, 1), (16319, 1), (840525349, 1), (20786739844323997, 1)]),
   (27997070381171, 2, [(2, 1), (5, 1), (11, 1), (17, 1), (59, 1), (317, 1), (800497, 1)]),
   (167982422287027, 2, [(2, 1), (3, 1), (27997070381171, 1)]),
   (6920129, 3, [(2, 6), (108127, 1)]),
   (143329711849, 19, [(2, 3), (3, 1), (863, 1), (6920129, 1)]),
   (9959563, 2, [(2, 1), (3, 2), (553309, 1)]),
   (2937316727, 5, [(2, 1), (2833, 1), (518411, 1)]),
   (761145015334071629, 2, [(2, 2), (13, 1), (1439, 1), (3463, 1), (2937316727, 1)]),
   (5613799, 15, [(2, 1), (3, 1), (179, 1), (5227, 1)]),
   (643620696810643, 2, [(2, 1), (3, 2), (127, 1), (50153, 1), (5613799, 1)]),
   (8717008205877092841673, 10, [(2, 3), (3, 2), (188107, 1), (643620696810643, 1)]),
   (116928085873074369829035993834596371340386703423373313, 5, [(2, 16), (3, 3), (9959563, 1), (761145015334071629, 1), (8717008205877092841673, 1)]),
   (4945231, 3, [(2, 1), (3, 2), (5, 1), (23, 1), (2389, 1)]),
   (284489248969, 11, [(2, 3), (3, 2), (17, 1), (47, 1), (4945231, 1)]),
   (37552580863909, 6, [(2, 2), (3, 1), (11, 1), (284489248969, 1)]),
   (77508526903108177, 5, [(2, 4), (3, 1), (43, 1), (37552580863909, 1)]),
   (38754263451554089, 19, [(2, 3), (3, 1), (43, 1), (37552580863909, 1)]),
   (13695667, 3, [(2, 1), (3, 1), (193, 1), (11827, 1)]),
   (2976733, 13, [(2, 2), (3, 2), (11, 1), (7517, 1)]),
   (5209282751, 7, [(2, 1), (5, 3), (7, 1), (2976733, 1)]),
   (78068824171447136188657471, 3, [(2, 1), (3, 1), (5, 1), (13, 1), (109, 1), (25741, 1), (13695667, 1), (5209282751, 1)]),
   (68244480929, 3, [(2, 5), (13, 1), (103, 1), (643, 1), (2477, 1)]),
   (9661881871, 11, [(2, 1), (3, 2), (5, 1), (127, 1), (845309, 1)]),
   (1715533, 11, [(2, 2), (3, 1), (7, 1), (13, 1), (1571, 1)]),
   (603867617, 3, [(2, 5), (11, 1), (1715533, 1)])]

theorem primeCertificates_ok : Classify.prattOk [] primeCertificates = true := by decide +kernel

theorem certifiedPrime {p : ℕ} (h : p ∈ primeCertificates.map Prod.fst) : p.Prime := by
  obtain ⟨row, hrow, rfl⟩ := List.mem_map.1 h
  exact Classify.prattOk_sound primeCertificates [] primeCertificates_ok (by simp) row hrow

theorem inheritedSeedFactor {d m r : ℕ} (hm : Odd m) (hr : r ∣ 2 ^ (2 ^ d) + 1) :
    r ∣ 2 ^ (2 ^ d * m) + 1 := by
  rw [pow_mul]
  exact hr.trans (by simpa only [one_pow] using
    hm.nat_add_dvd_pow_add_pow (2 ^ (2 ^ d) : ℕ) 1)

theorem collision9at5 {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (havoid : ∀ p ∈ [5, 1259, 2424833, 7397205338652138126604651761133609, 7455602825647884208337395736200454918783366342657], p ≠ q)
    (h : (2 ^ (2 ^ 9 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 9 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  have mem2424833 : 2424833 ∈ S :=
    seedPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 2424833 (by decide)) hS h
      (inheritedSeedFactor (d := 9) hm (by decide +kernel))
  have mem1259 : 1259 ∈ S :=
    ordinaryPrimeIsForced hq (by norm_num) (by decide) (havoid 1259 (by decide)) hS h
      mem2424833 (by decide +kernel)
  have mem7455602825647884208337395736200454918783366342657 : 7455602825647884208337395736200454918783366342657 ∈ S :=
    seedPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 7455602825647884208337395736200454918783366342657 (by decide)) hS h
      (inheritedSeedFactor (d := 9) hm (by decide +kernel))
  have mem7397205338652138126604651761133609 : 7397205338652138126604651761133609 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 7397205338652138126604651761133609 (by decide)) hS h
      mem7455602825647884208337395736200454918783366342657 (by decide +kernel)
  have contradiction := ordinaryPrimeSupplierUnique hq (by norm_num : Nat.Prime 5)
    (by decide) (havoid 5 (by decide)) hS h mem1259 mem7397205338652138126604651761133609
    (by decide +kernel) (by decide +kernel)
  exact (by decide : (1259 : ℕ) ≠ 7397205338652138126604651761133609) contradiction

theorem collision9at13 {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (havoid : ∀ p ∈ [13, 932983, 143329711849, 167982422287027, 7397205338652138126604651761133609, 7455602825647884208337395736200454918783366342657], p ≠ q)
    (h : (2 ^ (2 ^ 9 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 9 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  have mem7455602825647884208337395736200454918783366342657 : 7455602825647884208337395736200454918783366342657 ∈ S :=
    seedPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 7455602825647884208337395736200454918783366342657 (by decide)) hS h
      (inheritedSeedFactor (d := 9) hm (by decide +kernel))
  have mem167982422287027 : 167982422287027 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 167982422287027 (by decide)) hS h
      mem7455602825647884208337395736200454918783366342657 (by decide +kernel)
  have mem143329711849 : 143329711849 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 143329711849 (by decide)) hS h
      mem167982422287027 (by decide +kernel)
  have mem7397205338652138126604651761133609 : 7397205338652138126604651761133609 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 7397205338652138126604651761133609 (by decide)) hS h
      mem7455602825647884208337395736200454918783366342657 (by decide +kernel)
  have mem932983 : 932983 ∈ S :=
    ordinaryPrimeIsForced hq (by norm_num) (by decide) (havoid 932983 (by decide)) hS h
      mem7397205338652138126604651761133609 (by decide +kernel)
  have contradiction := ordinaryPrimeSupplierUnique hq (by norm_num : Nat.Prime 13)
    (by decide) (havoid 13 (by decide)) hS h mem143329711849 mem932983
    (by decide +kernel) (by decide +kernel)
  exact (by decide : (143329711849 : ℕ) ≠ 932983) contradiction

theorem collision14at5 {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (havoid : ∀ p ∈ [5, 68244480929, 38754263451554089, 77508526903108177, 78068824171447136188657471, 116928085873074369829035993834596371340386703423373313], p ≠ q)
    (h : (2 ^ (2 ^ 14 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 14 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  have mem116928085873074369829035993834596371340386703423373313 : 116928085873074369829035993834596371340386703423373313 ∈ S :=
    seedPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 116928085873074369829035993834596371340386703423373313 (by decide)) hS h
      (inheritedSeedFactor (d := 14) hm (by decide +kernel))
  have mem77508526903108177 : 77508526903108177 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 77508526903108177 (by decide)) hS h
      mem116928085873074369829035993834596371340386703423373313 (by decide +kernel)
  have mem38754263451554089 : 38754263451554089 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 38754263451554089 (by decide)) hS h
      mem77508526903108177 (by decide +kernel)
  have mem78068824171447136188657471 : 78068824171447136188657471 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 78068824171447136188657471 (by decide)) hS h
      mem116928085873074369829035993834596371340386703423373313 (by decide +kernel)
  have mem68244480929 : 68244480929 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 68244480929 (by decide)) hS h
      mem78068824171447136188657471 (by decide +kernel)
  have contradiction := ordinaryPrimeSupplierUnique hq (by norm_num : Nat.Prime 5)
    (by decide) (havoid 5 (by decide)) hS h mem38754263451554089 mem68244480929
    (by decide +kernel) (by decide +kernel)
  exact (by decide : (38754263451554089 : ℕ) ≠ 68244480929) contradiction

theorem collision14at11 {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (havoid : ∀ p ∈ [11, 2551, 603867617, 9661881871, 38754263451554089, 77508526903108177, 116928085873074369829035993834596371340386703423373313], p ≠ q)
    (h : (2 ^ (2 ^ 14 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 14 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  have mem116928085873074369829035993834596371340386703423373313 : 116928085873074369829035993834596371340386703423373313 ∈ S :=
    seedPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 116928085873074369829035993834596371340386703423373313 (by decide)) hS h
      (inheritedSeedFactor (d := 14) hm (by decide +kernel))
  have mem77508526903108177 : 77508526903108177 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 77508526903108177 (by decide)) hS h
      mem116928085873074369829035993834596371340386703423373313 (by decide +kernel)
  have mem38754263451554089 : 38754263451554089 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 38754263451554089 (by decide)) hS h
      mem77508526903108177 (by decide +kernel)
  have mem9661881871 : 9661881871 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 9661881871 (by decide)) hS h
      mem116928085873074369829035993834596371340386703423373313 (by decide +kernel)
  have mem603867617 : 603867617 ∈ S :=
    ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide) (havoid 603867617 (by decide)) hS h
      mem9661881871 (by decide +kernel)
  have mem2551 : 2551 ∈ S :=
    ordinaryPrimeIsForced hq (by norm_num) (by decide) (havoid 2551 (by decide)) hS h
      mem603867617 (by decide +kernel)
  have contradiction := ordinaryPrimeSupplierUnique hq (by norm_num : Nat.Prime 11)
    (by decide) (havoid 11 (by decide)) hS h mem38754263451554089 mem2551
    (by decide +kernel) (by decide +kernel)
  exact (by decide : (38754263451554089 : ℕ) ≠ 2551) contradiction

theorem no_balance_v2_9 {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hbound : q ≤ 1259) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ (2 ^ 9 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 9 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  by_cases hqEx : q = 5 ∨ q = 1259
  · apply collision9at13 hq hm hS _ h
    intro p hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    omega
  · apply collision9at5 hq hm hS _ h
    intro p hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    omega

theorem no_balance_v2_9_all_cores {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ (2 ^ 9 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 9 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  by_cases hqEx : q = 3 ∨ q = 2424833
  · rcases hqEx with rfl | rfl
    · exact no_balance_v2_9 hq (by decide) hm hS h
    · apply collision9at13 hq hm hS _ h
      intro p hp
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
      omega
  · have hq3 : (3 : ℕ) ≠ q := by omega
    have hqRoot : (2424833 : ℕ) ≠ q := by omega
    have hRootPrime : Nat.Prime 2424833 := certifiedPrime (by decide +kernel)
    have hRoot : 2424833 ∈ S :=
      seedPrimeIsForced hq hRootPrime (by decide) hqRoot hS h
        (inheritedSeedFactor (d := 9) hm (by decide +kernel))
    have hSquare : (3 : ℕ) ^ 2 ∣ 2424833 + 1 := by decide
    have hVal : 2 ≤ (2424833 + 1 : ℕ).factorization 3 :=
      (Nat.prime_three.pow_dvd_iff_le_factorization (by decide)).mp hSquare
    have hSum : (2424833 + 1 : ℕ).factorization 3 ≤
        ∑ p ∈ S, (p + 1).factorization 3 :=
      Finset.single_le_sum (f := fun p => (p + 1).factorization 3)
        (fun _ _ => Nat.zero_le _) hRoot
    have hBudget := localPrimeBudget hq (by decide : (3 : ℕ) ≠ 2) hq3 hS h
    split_ifs at hBudget <;> omega

theorem no_balance_v2_14 {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hbound : q ≤ 1259) (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ (2 ^ 14 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 14 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  by_cases hqEx : q = 5
  · apply collision14at11 hq hm hS _ h
    intro p hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    omega
  · apply collision14at5 hq hm hS _ h
    intro p hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    omega

theorem no_balance_v2_14_except_one_core {q m e : ℕ} {S : Finset ℕ}
    (hq : q.Prime)
    (hqRoot : q ≠ 116928085873074369829035993834596371340386703423373313)
    (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ (2 ^ 14 * m) + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 14 * m + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  by_cases hqEx : q = 5 ∨ q = 38754263451554089 ∨ q = 68244480929 ∨
      q = 77508526903108177 ∨ q = 78068824171447136188657471
  · have hRootPrime : Nat.Prime 116928085873074369829035993834596371340386703423373313 :=
      certifiedPrime (by decide +kernel)
    have hRoot : 116928085873074369829035993834596371340386703423373313 ∈ S :=
      seedPrimeIsForced hq hRootPrime (by decide) (Ne.symm hqRoot) hS h
        (inheritedSeedFactor (d := 14) hm (by decide +kernel))
    have hFirst : 9661881871 ∈ S :=
      ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide)
        (by omega) hS h hRoot (by decide +kernel)
    have hSecond : 603867617 ∈ S :=
      ordinaryPrimeIsForced hq (certifiedPrime (by decide +kernel)) (by decide)
        (by omega) hS h hFirst (by decide +kernel)
    have hSquare : (3 : ℕ) ^ 2 ∣ 603867617 + 1 := by decide
    have hVal : 2 ≤ (603867617 + 1 : ℕ).factorization 3 :=
      (Nat.prime_three.pow_dvd_iff_le_factorization (by decide)).mp hSquare
    have hSum : (603867617 + 1 : ℕ).factorization 3 ≤
        ∑ p ∈ S, (p + 1).factorization 3 :=
      Finset.single_le_sum (f := fun p => (p + 1).factorization 3)
        (fun _ _ => Nat.zero_le _) hSecond
    have hBudget := localPrimeBudget hq (by decide : (3 : ℕ) ≠ 2) (by omega : (3 : ℕ) ≠ q) hS h
    split_ifs at hBudget <;> omega
  · apply collision14at5 hq hm hS _ h
    intro p hp
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    omega

end FermatObstructions

#print axioms FermatObstructions.no_balance_v2_9
#print axioms FermatObstructions.no_balance_v2_14

#print axioms FermatObstructions.no_balance_v2_9_all_cores

#print axioms FermatObstructions.no_balance_v2_14_except_one_core
