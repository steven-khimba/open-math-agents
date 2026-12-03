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
   (68244480929, 3, [(2, 5), (13, 1), (103, 1), (643, 1), (2477, 1)])]

theorem primeCertificates_ok : Classify.prattOk [] primeCertificates = true := by decide +kernel

theorem certifiedPrime {p : ℕ} (h : p ∈ primeCertificates.map Prod.fst) : p.Prime := by
  obtain ⟨row, hrow, rfl⟩ := List.mem_map.1 h
  exact Classify.prattOk_sound primeCertificates [] primeCertificates_ok (by simp) row hrow

theorem inheritedSeedFactor {d m r : ℕ} (hm : Odd m) (hr : r ∣ 2 ^ (2 ^ d) + 1) :
    r ∣ 2 ^ (2 ^ d * m) + 1 := by
  rw [pow_mul]
  exact hr.trans (by simpa only [one_pow] using
    hm.nat_add_dvd_pow_add_pow (2 ^ (2 ^ d) : ℕ) 1)

theorem no_balance_v2_9 {m e : ℕ} {S : Finset ℕ}
    (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ (2 ^ 9 * m) + 1) * (3 ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 9 * m + 1) * 3 ^ e * ∏ p ∈ S, p) : False := by
  have mem2424833 : 2424833 ∈ S :=
    seedPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      (inheritedSeedFactor (d := 9) hm (by decide +kernel))
  have mem1259 : 1259 ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three (by norm_num) (by decide) (by decide) hS h
      mem2424833 (by decide +kernel)
  have mem7455602825647884208337395736200454918783366342657 : 7455602825647884208337395736200454918783366342657 ∈ S :=
    seedPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      (inheritedSeedFactor (d := 9) hm (by decide +kernel))
  have mem7397205338652138126604651761133609 : 7397205338652138126604651761133609 ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      mem7455602825647884208337395736200454918783366342657 (by decide +kernel)
  have contradiction := ordinaryPrimeSupplierUnique Nat.prime_three Nat.prime_five
    (by decide) (by decide) hS h mem1259 mem7397205338652138126604651761133609 (by decide +kernel) (by decide +kernel)
  exact (by decide : (1259 : ℕ) ≠ 7397205338652138126604651761133609) contradiction

theorem no_balance_v2_14 {m e : ℕ} {S : Finset ℕ}
    (hm : Odd m) (hS : ∀ p ∈ S, p.Prime)
    (h : (2 ^ (2 ^ 14 * m) + 1) * (3 ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (2 ^ 14 * m + 1) * 3 ^ e * ∏ p ∈ S, p) : False := by
  have mem116928085873074369829035993834596371340386703423373313 : 116928085873074369829035993834596371340386703423373313 ∈ S :=
    seedPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      (inheritedSeedFactor (d := 14) hm (by decide +kernel))
  have mem77508526903108177 : 77508526903108177 ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      mem116928085873074369829035993834596371340386703423373313 (by decide +kernel)
  have mem38754263451554089 : 38754263451554089 ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      mem77508526903108177 (by decide +kernel)
  have mem78068824171447136188657471 : 78068824171447136188657471 ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      mem116928085873074369829035993834596371340386703423373313 (by decide +kernel)
  have mem68244480929 : 68244480929 ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three (certifiedPrime (by decide +kernel)) (by decide) (by decide) hS h
      mem78068824171447136188657471 (by decide +kernel)
  have contradiction := ordinaryPrimeSupplierUnique Nat.prime_three Nat.prime_five
    (by decide) (by decide) hS h mem38754263451554089 mem68244480929 (by decide +kernel) (by decide +kernel)
  exact (by decide : (38754263451554089 : ℕ) ≠ 68244480929) contradiction

end FermatObstructions

#print axioms FermatObstructions.no_balance_v2_9
#print axioms FermatObstructions.no_balance_v2_14
