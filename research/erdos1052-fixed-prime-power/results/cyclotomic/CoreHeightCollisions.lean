import OfficialBalance
import InheritedCoreCollision

namespace UnitaryBalance

private def squaringResidue (q d : ℕ) : ℕ → ℕ
  | 0 => q % d
  | s + 1 => (squaringResidue q d s) ^ 2 % d

private theorem squaringResidue_eq (q d s : ℕ) :
    squaringResidue q d s = q ^ (2 ^ s) % d := by
  induction s with
  | zero => simp [squaringResidue]
  | succ s ih => rw [squaringResidue, ih, pow_succ (2 : ℕ), pow_mul, ← Nat.pow_mod]

private def rootCertificates : List (ℕ × ℕ × List (ℕ × ℕ)) :=
  [(29918035969, 14, [(2, 16), (3, 1), (19, 1), (8009, 1)]),
   (725041153, 13, [(2, 14), (3, 3), (11, 1), (149, 1)]),
   (3391489, 7, [(2, 14), (3, 2), (23, 1)]),
   (30668259329, 3, [(2, 15), (7, 1), (19, 1), (31, 1), (227, 1)]),
   (497221633, 5, [(2, 16), (3, 3), (281, 1)]),
   (319489, 23, [(2, 13), (3, 1), (13, 1)]),
   (2190329, 6, [(2, 3), (7, 1), (39113, 1)]),
   (592476821, 7, [(2, 2), (5, 1), (13, 2), (59, 1), (2971, 1)]),
   (1184953643, 2, [(2, 1), (592476821, 1)]),
   (181688942081191, 3, [(2, 1), (3, 1), (5, 1), (19, 1), (269, 1), (1184953643, 1)]),
   (668960152470852980519, 11, [(2, 1), (11, 1), (29, 2), (199, 1), (181688942081191, 1)]),
   (72019615177179018262963851313153, 5,
     [(2, 14), (3, 1), (2190329, 1), (668960152470852980519, 1)]),
   (1060999004161, 7, [(2, 19), (3, 2), (5, 1), (44971, 1)]),
   (330301441, 22, [(2, 20), (3, 2), (5, 1), (7, 1)]),
   (1901592577, 5, [(2, 19), (3, 2), (13, 1), (31, 1)]),
   (9509784532697089, 31, [(2, 14), (3, 5), (191, 1), (631, 1), (19819, 1)]),
   (1209139201, 31, [(2, 17), (3, 2), (5, 2), (41, 1)]),
   (22806529, 13, [(2, 18), (3, 1), (29, 1)]),
   (6279254532097, 5, [(2, 13), (3, 1), (7, 1), (13, 1), (109, 1), (25759, 1)]),
   (2752513, 20, [(2, 17), (3, 1), (7, 1)]),
   (1376257, 5, [(2, 16), (3, 1), (7, 1)]),
   (983826433, 11, [(2, 18), (3, 3), (139, 1)]),
   (2843429, 2, [(2, 2), (7, 1), (173, 1), (587, 1)]),
   (786433, 10, [(2, 18), (3, 1)]),
   (147849217, 5, [(2, 20), (3, 1), (47, 1)]),
   (1085276161, 11, [(2, 20), (3, 2), (5, 1), (23, 1)]),
   (28559899, 2, [(2, 1), (3, 3), (17, 1), (53, 1), (587, 1)]),
   (1198081, 14, [(2, 11), (3, 2), (5, 1), (13, 1)]),
   (2101249, 7, [(2, 12), (3, 3), (19, 1)]),
   (2331649, 7, [(2, 10), (3, 2), (11, 1), (23, 1)]),
   (4663297, 13, [(2, 11), (3, 2), (11, 1), (23, 1)]),
   (14155777, 7, [(2, 19), (3, 3)]),
   (28311553, 5, [(2, 20), (3, 3)]),
   (28466689, 14, [(2, 9), (3, 1), (43, 1), (431, 1)]),
   (56933377, 5, [(2, 10), (3, 1), (43, 1), (431, 1)]),
   (79638529, 7, [(2, 12), (3, 1), (6481, 1)]),
   (7451351, 13, [(2, 1), (5, 2), (149027, 1)]),
   (14902703, 5, [(2, 1), (7451351, 1)]),
   (89416219, 2, [(2, 1), (3, 1), (14902703, 1)]),
   (166560769, 13, [(2, 10), (3, 2), (11, 1), (31, 1), (53, 1)]),
   (218615809, 7, [(2, 12), (3, 1), (17791, 1)]),
   (799444993, 5, [(2, 12), (3, 1), (17, 1), (43, 1), (89, 1)]),
   (1163558287, 3, [(2, 1), (3, 2), (11, 1), (61, 1), (96337, 1)]),
   (3397816321, 31, [(2, 12), (3, 1), (5, 1), (29, 1), (1907, 1)]),
   (854051782657, 5, [(2, 18), (3, 1), (19, 1), (61, 1), (937, 1)]),
   (989224501249, 7, [(2, 21), (3, 2), (17, 1), (3083, 1)]),
   (1708103565313, 5, [(2, 19), (3, 1), (19, 1), (61, 1), (937, 1)]),
   (2714731, 2, [(2, 1), (3, 1), (5, 1), (17, 1), (5323, 1)]),
   (17043081217, 5, [(2, 11), (3, 1), (7, 2), (56611, 1)]),
   (3457271, 11, [(2, 1), (5, 1), (345727, 1)]),
   (6914543, 5, [(2, 1), (3457271, 1)]),
   (9516181291009, 11, [(2, 16), (3, 1), (7, 1), (6914543, 1)]),
   (3222547, 2, [(2, 1), (3, 1), (537091, 1)]),
   (951618129101, 3, [(2, 2), (5, 2), (2953, 1), (3222547, 1)]),
   (133121, 3, [(2, 11), (5, 1), (13, 1)]),
   (1189032961, 11, [(2, 10), (3, 1), (5, 1), (199, 1), (389, 1)]),
   (4205569, 29, [(2, 10), (3, 1), (37, 2)]),
   (346364929, 23, [(2, 10), (3, 2), (7, 2), (13, 1), (59, 1)]),
   (10039297, 13, [(2, 12), (3, 1), (19, 1), (43, 1)]),
   (5019649, 7, [(2, 11), (3, 1), (19, 1), (43, 1)]),
   (270532609, 22, [(2, 21), (3, 1), (43, 1)]),
   (27053261, 10, [(2, 2), (5, 1), (13, 1), (67, 1), (1553, 1)]),
   (1502959, 3, [(2, 1), (3, 1), (23, 1), (10891, 1)]),
   (5158993921, 31, [(2, 23), (3, 1), (5, 1), (41, 1)]),
   (174222999553, 5, [(2, 23), (3, 1), (7, 1), (23, 1), (43, 1)]),
   (1895129, 3, [(2, 3), (236891, 1)]),
   (534426379, 11, [(2, 1), (3, 1), (47, 1), (1895129, 1)]),
   (25008537601, 13, [(2, 21), (3, 2), (5, 2), (53, 1)]),
   (12504268801, 11, [(2, 20), (3, 2), (5, 2), (53, 1)]),
   (918552577, 5, [(2, 22), (3, 1), (73, 1)]),
   (459276289, 11, [(2, 21), (3, 1), (73, 1)]),
   (53263466497, 7, [(2, 22), (3, 2), (17, 1), (83, 1)]),
   (31491883009, 13, [(2, 20), (3, 2), (47, 1), (71, 1)]),
   (3876971347969, 7, [(2, 23), (3, 1), (154057, 1)]),
   (9688640913409, 11, [(2, 28), (3, 1), (53, 1), (227, 1)]),
   (347892350977, 10, [(2, 32), (3, 4)]),
   (815611772929, 13, [(2, 22), (3, 1), (53, 1), (1223, 1)]),
   (159979143169, 7, [(2, 23), (3, 2), (13, 1), (163, 1)]),
   (12761591, 17, [(2, 1), (5, 1), (139, 1), (9181, 1)]),
   (1786622741, 10, [(2, 2), (5, 1), (7, 1), (12761591, 1)]),
   (1707179, 2, [(2, 1), (11, 1), (73, 1), (1063, 1)]),
   (16239254568961, 13, [(2, 24), (3, 1), (5, 1), (173, 1), (373, 1)]),
   (17096171, 6, [(2, 1), (5, 1), (7, 1), (13, 1), (18787, 1)]),
   (5462021480449, 22, [(2, 13), (3, 1), (13, 1), (17096171, 1)])]

private theorem rootCertificates_ok : Classify.prattOk [] rootCertificates = true := by
  decide +kernel

private theorem certified_root (row : ℕ × ℕ × List (ℕ × ℕ))
    (hrow : row ∈ rootCertificates) : row.1.Prime :=
  Classify.prattOk_sound rootCertificates [] rootCertificates_ok (by simp) row hrow

private theorem no_witness_at_collision {q s d r u a : ℕ}
    (hq : q.Prime) (hq2 : q ≠ 2) (hr : r.Prime) (hr2 : r ≠ 2) (hrq : r ≠ q)
    (hu : Odd u) (hresidue : squaringResidue q d s + 1 = d)
    (hcollision : RepeatedCoreDemand d q r) :
    ¬ officialWitness (q ^ ((2 ^ s : ℕ) * u)) a := by
  intro hw
  have he : (2 ^ s : ℕ) * u ≠ 0 := mul_ne_zero (by positivity) hu.pos.ne'
  obtain ⟨S, hS, -, hB⟩ := officialCoreBalance hq hq2 he hw
  rw [squaringResidue_eq] at hresidue
  have hd : d ∣ q ^ (2 ^ s : ℕ) + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    rw [← Nat.mod_add_mod, hresidue, Nat.mod_self]
  have hC := hd.trans (core_shift_dvd_of_odd_cofactor q (2 ^ s) u hu)
  exact incompatible_of_inherited_core_collision hq hr hr2 hrq hC hcollision
    (fun p hp => (hS p hp).1) hB

/-- The forced child 1049 has two factors of 5 in its shift. -/
theorem no_witness_core_seventeen_height_fourteen {u a : ℕ} (hu : Odd u) :
    ¬ officialWitness (17 ^ ((2 ^ 14 : ℕ) * u)) a := by
  have hp := certified_root (29918035969, 14, [(2, 16), (3, 1), (19, 1), (8009, 1)]) (by decide)
  have hroot : ForcedFrom 29918035969 17 29918035969 :=
    ForcedFrom.root hp (by decide) (by decide) (dvd_refl _)
  have hchild : ForcedFrom 29918035969 17 1049 :=
    ForcedFrom.step (p := 29918035969) (by norm_num) (by decide) (by decide)
      (by decide +kernel) hroot
  exact no_witness_at_collision (by decide) (by decide) Nat.prime_five (by decide)
    (by decide) hu (by decide +kernel) (Or.inr (Or.inl ⟨1049, hchild, by decide⟩))

theorem no_witness_core_twenty_three_height_twelve {u a : ℕ} (hu : Odd u) :
    ¬ officialWitness (23 ^ ((2 ^ 12 : ℕ) * u)) a := by
  have hp := certified_root (725041153, 13, [(2, 14), (3, 3), (11, 1), (149, 1)]) (by decide)
  have hroot : ForcedFrom 725041153 23 725041153 :=
    ForcedFrom.root hp (by decide) (by decide) (dvd_refl _)
  have hchild : ForcedFrom 725041153 23 211 :=
    ForcedFrom.step (p := 725041153) (by norm_num) (by decide) (by decide)
      (by decide +kernel) hroot
  have hlast : ForcedFrom 725041153 23 53 :=
    ForcedFrom.step (p := 211) (by decide) (by decide) (by decide) (by decide) hchild
  exact no_witness_at_collision (by decide) (by decide) Nat.prime_three (by decide)
    (by decide) hu (by decide +kernel) (Or.inr (Or.inl ⟨53, hlast, by decide⟩))

theorem no_witness_core_41_height_twelve {u a : ℕ} (hu : Odd u) :
    ¬ officialWitness (41 ^ ((2 ^ 12 : ℕ) * u)) a := by
  have hp := certified_root (3391489, 7, [(2, 14), (3, 2), (23, 1)]) (by decide)
  have hroot : ForcedFrom 3391489 41 3391489 :=
    ForcedFrom.root hp (by decide) (by decide) (dvd_refl _)
  have hchild : ForcedFrom 3391489 41 229 :=
    ForcedFrom.step (p := 3391489) (by norm_num) (by decide) (by decide)
      (by decide +kernel) hroot
  exact no_witness_at_collision (by decide) (by decide) Nat.prime_five (by decide)
    (by decide) hu (by decide +kernel) (Or.inr (Or.inr (Or.inr
      ⟨3391489, 229, by decide, hroot, hchild, by decide, by decide⟩)))

theorem no_witness_core_41_height_thirteen {u a : ℕ} (hu : Odd u) :
    ¬ officialWitness (41 ^ ((2 ^ 13 : ℕ) * u)) a := by
  have hp := certified_root (30668259329, 3, [(2, 15), (7, 1), (19, 1), (31, 1), (227, 1)])
    (by decide)
  have hroot : ForcedFrom 30668259329 41 30668259329 :=
    ForcedFrom.root hp (by decide) (by decide) (dvd_refl _)
  exact no_witness_at_collision (by decide) (by decide) Nat.prime_three (by decide)
    (by decide) hu (by decide +kernel) (Or.inr (Or.inl ⟨30668259329, hroot, by decide⟩))

theorem no_witness_core_53_height_thirteen {u a : ℕ} (hu : Odd u) :
    ¬ officialWitness (53 ^ ((2 ^ 13 : ℕ) * u)) a := by
  have hp := certified_root (497221633, 5, [(2, 16), (3, 3), (281, 1)]) (by decide)
  have hroot : ForcedFrom 497221633 53 497221633 :=
    ForcedFrom.root hp (by decide) (by decide) (dvd_refl _)
  have hchild : ForcedFrom 497221633 53 13 :=
    ForcedFrom.step (p := 497221633) (by decide) (by decide) (by decide)
      (by decide +kernel) hroot
  exact no_witness_at_collision (by decide) (by decide) (by decide : Nat.Prime 7)
    (by decide) (by decide) hu (by decide +kernel) (Or.inr (Or.inr (Or.inr
      ⟨497221633, 13, by decide, hroot, hchild, by decide, by decide⟩)))

theorem no_witness_core_257_height_twelve {u a : ℕ} (hu : Odd u) :
    ¬ officialWitness (257 ^ ((2 ^ 12 : ℕ) * u)) a := by
  have hp := certified_root (319489, 23, [(2, 13), (3, 1), (13, 1)]) (by decide)
  have hroot : ForcedFrom 319489 257 319489 :=
    ForcedFrom.root hp (by decide) (by decide) (dvd_refl _)
  have hleft : ForcedFrom 319489 257 5 :=
    ForcedFrom.step (p := 319489) Nat.prime_five (by decide) (by decide)
      (by decide +kernel) hroot
  have hright : ForcedFrom 319489 257 743 :=
    ForcedFrom.step (p := 319489) (by norm_num) (by decide) (by decide)
      (by decide +kernel) hroot
  exact no_witness_at_collision (by norm_num : Nat.Prime 257) (by decide) Nat.prime_three (by decide)
    (by decide) hu (by decide +kernel) (Or.inr (Or.inr (Or.inr
      ⟨5, 743, by decide, hleft, hright, by decide, by decide⟩)))

private def primeCheck (p : ℕ) : Prop :=
  Classify.primeOk (rootCertificates.map Prod.fst) p = true

private theorem primeCheck_sound {p : ℕ} (h : primeCheck p) : p.Prime := by
  unfold primeCheck Classify.primeOk at h
  rw [Bool.or_eq_true] at h
  rcases h with h | h
  · have hm : p ∈ rootCertificates.map Prod.fst := by simpa using h
    obtain ⟨entry, hentry, rfl⟩ := List.mem_map.mp hm
    exact certified_root entry hentry
  · rw [Bool.and_eq_true] at h
    exact Classify.isPrimeT_sound h.2

/-- In a reversed chain, the last prime occurs directly in the core seed. -/
private def checkedPath (C q : ℕ) : ℕ → List ℕ → Prop
  | p, [] => primeCheck p ∧ p ≠ 2 ∧ p ≠ q ∧ p ∣ C
  | p, x :: xs => primeCheck p ∧ p ≠ 2 ∧ p ≠ q ∧ p ∣ x + 1 ∧ checkedPath C q x xs

private instance (C q p : ℕ) (xs : List ℕ) : Decidable (checkedPath C q p xs) := by
  induction xs generalizing p with
  | nil => unfold checkedPath primeCheck; infer_instance
  | cons x xs ih =>
      let _ := ih x
      unfold checkedPath primeCheck
      infer_instance

private theorem checkedPath_sound {C q p : ℕ} {xs : List ℕ}
    (h : checkedPath C q p xs) : ForcedFrom C q p := by
  induction xs generalizing p with
  | nil =>
      rcases h with ⟨hp, h2, hq, hd⟩
      exact ForcedFrom.root (primeCheck_sound hp) h2 hq hd
  | cons x xs ih =>
      rcases h with ⟨hp, h2, hq, hd, hx⟩
      exact ForcedFrom.step (primeCheck_sound hp) h2 hq hd (ih hx)

inductive HeightCollisionKind where
  | squareShift (supplier : ℕ) (path : List ℕ)
  | twoShifts (p t : ℕ) (pPath tPath : List ℕ)
  deriving DecidableEq

structure HeightCollisionRow where
  q : ℕ
  height : ℕ
  seedDivisor : ℕ
  repeatedPrime : ℕ
  kind : HeightCollisionKind
  deriving DecidableEq

private def checkedCollision (C q r : ℕ) : HeightCollisionKind → Prop
  | .squareShift p path => checkedPath C q p path ∧ r ^ 2 ∣ p + 1
  | .twoShifts p t pPath tPath =>
      p ≠ t ∧ checkedPath C q p pPath ∧ checkedPath C q t tPath ∧ r ∣ p + 1 ∧ r ∣ t + 1

private instance (C q r : ℕ) (kind : HeightCollisionKind) :
    Decidable (checkedCollision C q r kind) := by
  cases kind <;> unfold checkedCollision <;> infer_instance

private theorem checkedCollision_sound {C q r : ℕ} {kind : HeightCollisionKind}
    (h : checkedCollision C q r kind) : RepeatedCoreDemand C q r := by
  cases kind with
  | squareShift p path =>
      exact Or.inr (Or.inl ⟨p, checkedPath_sound h.1, h.2⟩)
  | twoShifts p t pPath tPath =>
      rcases h with ⟨hne, hp, ht, hdp, hdt⟩
      exact Or.inr (Or.inr (Or.inr ⟨p, t, hne, checkedPath_sound hp, checkedPath_sound ht, hdp, hdt⟩))

def extraHeightCollisionRows : List HeightCollisionRow :=
  [⟨11, 12, 72019615177179018262963851313153, 167,
      .twoShifts 72019615177179018262963851313153 298261 []
        [72019615177179018262963851313153]⟩,
   ⟨17, 15, 9516181291009, 3, .squareShift 951618129101 [9516181291009]⟩,
   ⟨17, 16, 1060999004161, 5, .twoShifts 109 47459 [1060999004161] [1060999004161]⟩,
   ⟨17, 17, 330301441 * 1901592577, 37, .twoShifts 330301441 1901592577 [] []⟩,
   ⟨19, 13, 9509784532697089, 3, .squareShift 269 [9509784532697089]⟩,
   ⟨19, 15, 1209139201, 3, .twoShifts 47 761 [1209139201] [1209139201]⟩,
   ⟨23, 17, 22806529, 3, .twoShifts 5 1301 [22806529] [22806529]⟩,
   ⟨23, 20, 159979143169, 3, .squareShift 179 [159979143169]⟩,
   ⟨23, 21, 16239254568961, 3, .twoShifts 15923 593633
     [16239254568961] [16239254568961]⟩,
   ⟨41, 9, 1189032961, 13, .squareShift 1189032961 []⟩,
   ⟨41, 10, 133121, 3, .twoShifts 133121 11 [] [133121]⟩,
   ⟨41, 11, 12289, 5, .twoShifts 12289 1229 [] [12289]⟩,
   ⟨41, 19, 1085276161, 5, .squareShift 28559899 [1085276161]⟩,
   ⟨41, 22, 3876971347969, 3, .squareShift 1786622741 [3876971347969]⟩,
   ⟨41, 24, 9688640913409, 3, .squareShift 17 [9688640913409]⟩,
   ⟨41, 26, 347892350977, 3, .twoShifts 101891 1707179 [347892350977] [347892350977]⟩,
   ⟨53, 12, 6279254532097, 7, .squareShift 6761 [6279254532097]⟩,
   ⟨53, 15, 2752513, 7, .twoShifts 13 1231 [1376257, 2752513] [1376257, 2752513]⟩,
   ⟨53, 16, 983826433, 3, .twoShifts 173 2843429 [983826433] [983826433]⟩,
   ⟨53, 17, 786433 * 147849217, 11, .twoShifts 786433 147849217 [] []⟩,
   ⟨53, 20, 815611772929, 5, .twoShifts 815611772929 3169 [] [815611772929]⟩,
   ⟨257, 16, 786433, 3, .squareShift 35747 [786433]⟩]

private theorem extraHeightRows_checked : ∀ row ∈ extraHeightCollisionRows,
    primeCheck row.q ∧ row.q ≠ 2 ∧ primeCheck row.repeatedPrime ∧
      row.repeatedPrime ≠ 2 ∧ row.repeatedPrime ≠ row.q ∧
      squaringResidue row.q row.seedDivisor row.height + 1 = row.seedDivisor ∧
      checkedCollision row.seedDivisor row.q row.repeatedPrime row.kind := by
  unfold primeCheck
  decide +kernel

/-- Every checked row excludes the core height for every odd cofactor
and every binary exponent. -/
theorem no_witness_extra_core_height {row : HeightCollisionRow} {u a : ℕ}
    (hrow : row ∈ extraHeightCollisionRows) (hu : Odd u) :
    ¬ officialWitness (row.q ^ ((2 ^ row.height : ℕ) * u)) a := by
  obtain ⟨hq, hq2, hr, hr2, hrq, hres, hcollision⟩ := extraHeightRows_checked row hrow
  exact no_witness_at_collision (primeCheck_sound hq) hq2 (primeCheck_sound hr)
    hr2 hrq hu hres (checkedCollision_sound hcollision)

/-- Every odd cofactor is excluded at the three indicated heights of the 41 core. -/
theorem no_witness_core_41_heights_nine_to_eleven {h u a : ℕ}
    (hh : h = 9 ∨ h = 10 ∨ h = 11) (hu : Odd u) :
    ¬ officialWitness (41 ^ ((2 ^ h : ℕ) * u)) a := by
  rcases hh with rfl | rfl | rfl
  · exact no_witness_extra_core_height
      (row := ⟨41, 9, 1189032961, 13, .squareShift 1189032961 []⟩) (by decide) hu
  · exact no_witness_extra_core_height
      (row := ⟨41, 10, 133121, 3, .twoShifts 133121 11 [] [133121]⟩) (by decide) hu
  · exact no_witness_extra_core_height
      (row := ⟨41, 11, 12289, 5, .twoShifts 12289 1229 [] [12289]⟩) (by decide) hu

/-- Each row gives the odd cofactor to test and its repeated ordinary demand. -/
def oddCofactorCollisionRows : List (ℕ × HeightCollisionRow) :=
  [(3, ⟨17, 9, 9482867054886913, 5, .twoShifts 166560769 28466689 [] [56933377]⟩),
   (5, ⟨17, 9, 138241, 13, .squareShift 138241 []⟩),
   (3, ⟨17, 10, 12289, 3, .twoShifts 5 1229 [12289] [12289]⟩),
   (13, ⟨17, 10, 1198081, 3, .twoShifts 353 1697 [1198081] [1198081]⟩),
   (23, ⟨17, 10, 4663297, 5, .squareShift 2331649 [4663297]⟩),
   (3, ⟨19, 19, 28311553, 13, .squareShift 14155777 [28311553]⟩),
   (3, ⟨23, 11, 978677882881, 5, .twoShifts 12289 79638529 [] []⟩),
   (7, ⟨23, 11, 86017, 3, .twoShifts 41 1049 [86017] [86017]⟩),
   (17, ⟨23, 11, 799444993, 5, .squareShift 37699 [799444993]⟩),
   (3, ⟨41, 20, 989224501249, 5, .squareShift 989224501249 []⟩),
   (19, ⟨53, 18, 1708103565313, 3, .twoShifts 23 113 [367, 854051782657, 1708103565313] [1163558287, 854051782657, 1708103565313]⟩),
   (3, ⟨257, 10, 218615809, 3, .twoShifts 5 1553 [218615809] [218615809]⟩),
   (13, ⟨257, 10, 79873, 3, .twoShifts 5 263 [19, 39937, 79873] [1051, 39937, 79873]⟩),
   (19, ⟨257, 10, 2101249, 5, .squareShift 2101249 []⟩),
   (29, ⟨257, 10, 3397816321, 5, .twoShifts 19 89416219 [3397816321] [3397816321]⟩),
   (7, ⟨17, 9, 17043081217, 3, .twoShifts 11 21893 [43, 17043081217] [2714731, 17043081217]⟩),
   (37, ⟨17, 9, 4205569, 5, .twoShifts 4205569 29 [] [420557, 4205569]⟩),
   (59, ⟨17, 9, 346364929, 5, .twoShifts 346364929 2039 [] [346364929]⟩),
   (43, ⟨17, 10, 10039297, 5, .squareShift 5019649 [10039297]⟩),
   (43, ⟨19, 19, 270532609, 5, .twoShifts 270532609 1502959 [] [27053261, 270532609]⟩),
   (47, ⟨23, 11, 577537, 7, .twoShifts 13 97 [577537] [577537]⟩),
   (13, ⟨23, 11, 5462021480449, 5, .squareShift 5462021480449 []⟩),
   (41, ⟨41, 20, 5158993921, 3, .twoShifts 22037 117053 [5158993921] [5158993921]⟩),
   (43, ⟨41, 20, 174222999553, 5, .twoShifts 534426379 3889
     [174222999553] [534426379, 174222999553]⟩),
   (53, ⟨41, 20, 25008537601, 3, .squareShift 71 [12504268801, 25008537601]⟩),
   (73, ⟨41, 20, 918552577, 3, .twoShifts 5 11
     [459276289, 918552577] [459276289, 918552577]⟩),
   (83, ⟨41, 20, 53263466497, 11, .squareShift 53263466497 []⟩),
   (47, ⟨53, 18, 31491883009, 7, .squareShift 31491883009 []⟩)]

private theorem oddCofactorRows_checked : ∀ entry ∈ oddCofactorCollisionRows,
    Odd entry.1 ∧ primeCheck entry.2.q ∧ entry.2.q ≠ 2 ∧
      primeCheck entry.2.repeatedPrime ∧ entry.2.repeatedPrime ≠ 2 ∧
      entry.2.repeatedPrime ≠ entry.2.q ∧
      Classify.powMod entry.2.q (2 ^ entry.2.height * entry.1) entry.2.seedDivisor + 1 =
        entry.2.seedDivisor ∧
      checkedCollision entry.2.seedDivisor entry.2.q entry.2.repeatedPrime entry.2.kind := by
  unfold primeCheck
  decide +kernel

/-- Repeated ordinary demand at a listed exponent excludes every odd multiple. -/
theorem no_witness_odd_cofactor_collision {entry : ℕ × HeightCollisionRow} {u a : ℕ}
    (hrow : entry ∈ oddCofactorCollisionRows) (hu : Odd u) :
    ¬ officialWitness (entry.2.q ^ ((2 ^ entry.2.height * entry.1) * u)) a := by
  obtain ⟨hm, hq, hq2, hr, hr2, hrq, htest, hcollision⟩ := oddCofactorRows_checked entry hrow
  have he : (2 ^ entry.2.height * entry.1) * u ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by positivity) hm.pos.ne') hu.pos.ne'
  rw [Classify.powMod_eq] at htest
  have hd : entry.2.seedDivisor ∣ entry.2.q ^ (2 ^ entry.2.height * entry.1) + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    rw [← Nat.mod_add_mod, htest, Nat.mod_self]
  have hdiv := hd.trans
    (core_shift_dvd_of_odd_cofactor entry.2.q (2 ^ entry.2.height * entry.1) u hu)
  intro hw
  obtain ⟨S, hS, -, hB⟩ := officialCoreBalance (primeCheck_sound hq) hq2 he hw
  exact incompatible_of_inherited_core_collision (primeCheck_sound hq) (primeCheck_sound hr)
    hr2 hrq hdiv (checkedCollision_sound hcollision) (fun p hp => (hS p hp).1) hB

end UnitaryBalance

#print axioms UnitaryBalance.no_witness_core_seventeen_height_fourteen
#print axioms UnitaryBalance.no_witness_core_twenty_three_height_twelve
#print axioms UnitaryBalance.no_witness_core_41_height_twelve
#print axioms UnitaryBalance.no_witness_core_41_height_thirteen
#print axioms UnitaryBalance.no_witness_core_53_height_thirteen
#print axioms UnitaryBalance.no_witness_core_257_height_twelve
#print axioms UnitaryBalance.no_witness_extra_core_height
#print axioms UnitaryBalance.no_witness_core_41_heights_nine_to_eleven
#print axioms UnitaryBalance.no_witness_odd_cofactor_collision
