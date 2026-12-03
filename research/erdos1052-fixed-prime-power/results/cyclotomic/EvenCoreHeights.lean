import OfficialBalance
import InheritedCoreCollision
import OMAReductions.R_Erdos1052_erdos_1052_R1_H2_R1

/-! Inherited exponent exclusions from an odd divisor of the core shift. -/

open scoped BigOperators

namespace UnitaryBalance

/-- An odd divisor congruent to two modulo three of an even core shift
forces a second ordinary demand. The divisor itself can be composite. -/
theorem incompatible_even_core_bad_divisor {q e a d : ℕ} {S : Finset ℕ}
    (hq : q.Prime) (hq2 : q ≠ 2) (hq3 : q ≠ 3)
    (he : Even e) (he0 : e ≠ 0) (hdodd : Odd d) (hdmod : d % 3 = 2)
    (hd : d ∣ q ^ e + 1) (hS : ∀ p ∈ S, p.Prime)
    (hB : (2 ^ a + 1) * (q ^ e + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * q ^ e * ∏ p ∈ S, p) : False := by
  have hqodd := hq.odd_of_ne_two hq2
  have hq3nd : ¬ 3 ∣ q := by
    intro h
    rcases (Nat.dvd_prime hq).mp h with h | h
    · norm_num at h
    · exact hq3 h.symm
  have hqpow3 : q ^ e % 3 = 1 := by
    rcases he with ⟨k, hk⟩
    rw [hk, ← two_mul, pow_mul, Nat.pow_mod]
    have hmod : q % 3 = 1 ∨ q % 3 = 2 := by omega
    have hsq : q ^ 2 % 3 = 1 := by
      rw [Nat.pow_mod]
      rcases hmod with h | h <;> rw [h]
    simp [hsq]
  have hqpow4 : q ^ e % 4 = 1 := by
    rcases he with ⟨k, hk⟩
    rw [hk, ← two_mul, pow_mul, Nat.pow_mod]
    have hmod : q % 4 = 1 ∨ q % 4 = 3 := by
      rcases hqodd with ⟨w, hw⟩
      omega
    have hsq : q ^ 2 % 4 = 1 := by
      rw [Nat.pow_mod]
      rcases hmod with h | h <;> rw [h]
    simp [hsq]
  have heven : 2 ∣ q ^ e + 1 := by
    exact Nat.dvd_of_mod_eq_zero (by omega)
  obtain ⟨N, hN⟩ := heven
  have hN3' : (2 * N) % 3 = 2 := by
    rw [← hN, Nat.add_mod, hqpow3]
  have hN3 : N % 3 = 1 := by
    rw [Nat.mul_mod] at hN3'
    omega
  have hN2 : N % 2 = 1 := by omega
  have hdN : d ∣ N :=
    (Nat.coprime_two_right.mpr hdodd).dvd_of_dvd_mul_left (hN ▸ hd)
  obtain ⟨k, hk⟩ := hdN
  have hk3 : k % 3 = 2 := by
    rw [hk, Nat.mul_mod, hdmod] at hN3
    omega
  have hqnd : ¬ q ∣ q ^ e + 1 := by
    intro h
    have h1 : q ∣ 1 := by simpa using Nat.dvd_sub h (dvd_pow_self _ he0)
    exact hq.ne_one (Nat.dvd_one.mp h1)
  have hprimePart := OMA.R_Erdos1052_erdos_1052_R1_H2_R1.exists_prime_mod3
  obtain ⟨r, hr, hrd, hr3⟩ := hprimePart d hdmod
  obtain ⟨s, hs, hsk, hs3⟩ := hprimePart k hk3
  have hdivd : d ∣ N := ⟨k, hk⟩
  have hdivk : k ∣ N := dvd_mul_left k d |>.trans (dvd_of_eq hk.symm)
  have hcore (p : ℕ) (hp : p ∣ N) : p ∣ q ^ e + 1 := by
    rw [hN]
    exact dvd_mul_of_dvd_right hp _
  have hrN := hrd.trans hdivd
  have hsN := hsk.trans hdivk
  have r2 : r ≠ 2 := by
    rintro rfl
    omega
  have s2 : s ≠ 2 := by
    rintro rfl
    omega
  have rq : r ≠ q := fun h => hqnd (h ▸ hcore r hrN)
  have sq : s ≠ q := fun h => hqnd (h ▸ hcore s hsN)
  have hCollision : RepeatedCoreDemand (q ^ e + 1) q 3 ∨ r ^ 2 ∣ q ^ e + 1 := by
    by_cases hrs : r = s
    · right
      subst s
      apply hcore
      rw [hk, pow_two]
      exact Nat.mul_dvd_mul hrd hsk
    · exact Or.inl (Or.inr (Or.inr (Or.inr
        ⟨r, s, hrs, ForcedFrom.root hr r2 rq (hcore r hrN),
          ForcedFrom.root hs s2 sq (hcore s hsN), by omega, by omega⟩)))
  rcases hCollision with h | h
  · exact incompatible_of_inherited_core_collision hq Nat.prime_three
      (by decide) (Ne.symm hq3) (dvd_refl _) h hS hB
  · exact incompatible_of_inherited_core_collision hq hr r2 rq
      (dvd_refl _) (Or.inl h) hS hB

private def squaringResidue (q d : ℕ) : ℕ → ℕ
  | 0 => q % d
  | s + 1 => (squaringResidue q d s) ^ 2 % d

private theorem squaringResidue_eq (q d s : ℕ) :
    squaringResidue q d s = q ^ (2 ^ s) % d := by
  induction s with
  | zero => simp [squaringResidue]
  | succ s ih => rw [squaringResidue, ih, pow_succ (2 : ℕ), pow_mul, ← Nat.pow_mod]

def evenCoreHeightCertificates : List (ℕ × ℕ × ℕ) :=
  [
    (11, 9, 1578535964835518545627495431146947018052208210150401),
    (11, 10, 42237203863381694192672035203997697),
    (11, 11, 3351550775297),
    (11, 14, 163841),
    (11, 15, 65537),
    (11, 16, 149300051969),
    (11, 19, 70254593),
    (11, 27, 3489660929),
    (11, 28, 9521405624321),
    (11, 31, 184683593729),
    (11, 35, 19035295055873),
    (17, 8, 416420137483480695801857),
    (17, 11, 52556480513),
    (17, 12, 4169729),
    (17, 13, 65537),
    (17, 19, 796870574081),
    (17, 24, 167772161),
    (17, 26, 2131914391553),
    (17, 36, 13149471873433601),
    (17, 38, 2748779069441),
    (19, 8, 295667201),
    (19, 9, 2191178753),
    (19, 12, 3141385388033),
    (19, 14, 65537),
    (19, 16, 29616504833),
    (19, 17, 52166657),
    (19, 18, 1671522942977),
    (19, 22, 645922817),
    (19, 23, 1396216692737),
    (19, 26, 14361296897),
    (19, 39, 225399883694081),
    (23, 7, 179130288069377),
    (23, 8, 60982384663752733499877167536356353),
    (23, 9, 19927944770561),
    (23, 10, 333174736076801),
    (23, 15, 65537),
    (23, 16, 77443760129),
    (23, 18, 4340580353),
    (23, 19, 957349889),
    (23, 39, 325131085891502081),
    (41, 14, 110135738369),
    (41, 15, 65537),
    (41, 16, 132287621890049),
    (41, 17, 21342453761),
    (41, 18, 7340033),
    (41, 28, 34896609281),
    (41, 31, 60266981097473),
    (41, 36, 21498063663136769),
    (41, 39, 8702634533847041),
    (53, 5, 3283525959862263846587393),
    (53, 11, 25995071489),
    (53, 14, 65537),
    (53, 19, 78137786369),
    (53, 21, 534639542273),
    (53, 22, 469762049),
    (53, 29, 75161927681),
    (53, 34, 12232066859009),
    (257, 11, 114689),
    (257, 13, 124665857),
    (257, 14, 163841),
    (257, 15, 11272193),
    (257, 17, 409993217),
    (257, 18, 26214401),
    (257, 20, 715128833),
    (257, 21, 10410262529),
    (257, 36, 762236435955713)
  ]

private theorem heightCertificates_valid : ∀ row ∈ evenCoreHeightCertificates,
    row.1.Prime ∧ row.1 ≠ 2 ∧ row.1 ≠ 3 ∧ 0 < row.2.1 ∧ Odd row.2.2 ∧
    row.2.2 % 3 = 2 ∧ squaringResidue row.1 row.2.2 row.2.1 + 1 = row.2.2 := by
  decide +kernel

/-- All the recorded heights are excluded for every odd cofactor and
every binary exponent in the official fixed-core witness. -/
theorem no_witness_even_core_listed_height {q s d m a : ℕ}
    (hrow : (q, s, d) ∈ evenCoreHeightCertificates) (hm : Odd m) :
    ¬ officialWitness (q ^ (2 ^ s * m)) a := by
  obtain ⟨hq, hq2, hq3, hs, hdodd, hdmod, htest⟩ :=
    heightCertificates_valid (q, s, d) hrow
  dsimp only at hq hq2 hq3 hs hdodd hdmod htest
  have he : Even (2 ^ s * m) := even_iff_two_dvd.mpr
    (dvd_mul_of_dvd_left (dvd_pow_self _ hs.ne') _)
  have he0 : 2 ^ s * m ≠ 0 := mul_ne_zero (by positivity) hm.pos.ne'
  rw [squaringResidue_eq] at htest
  have hd : d ∣ q ^ (2 ^ s) + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    rw [← Nat.mod_add_mod, htest, Nat.mod_self]
  have hdiv := hd.trans (core_shift_dvd_of_odd_cofactor q (2 ^ s) m hm)
  intro hw
  obtain ⟨S, hS, -, hB⟩ := officialCoreBalance hq hq2 he0 hw
  exact incompatible_even_core_bad_divisor hq hq2 hq3 he he0 hdodd hdmod hdiv
    (fun p hp => (hS p hp).1) hB

structure EvenCoreCofactorCertificate where
  q : ℕ
  height : ℕ
  cofactor : ℕ
  divisor : ℕ
  deriving DecidableEq

def evenCoreCofactorCertificates : List EvenCoreCofactorCertificate :=
  [⟨17, 9, 11, 4618241⟩,
   ⟨17, 9, 13, 1051649⟩,
   ⟨17, 9, 29, 1841153⟩,
   ⟨17, 10, 5, 778241⟩,
   ⟨17, 10, 7, 329729⟩,
   ⟨17, 10, 17, 557057⟩,
   ⟨17, 10, 29, 59393⟩,
   ⟨19, 19, 5, 246415361⟩,
   ⟨19, 19, 7, 7340033⟩,
   ⟨19, 19, 13, 13631489⟩,
   ⟨23, 11, 5, 286721⟩,
   ⟨23, 11, 23, 188417⟩,
   ⟨41, 20, 17, 27004934029313⟩,
   ⟨41, 20, 19, 243219300353⟩,
   ⟨53, 18, 5, 104857601⟩,
   ⟨53, 18, 7, 7340033⟩,
   ⟨53, 18, 11, 5767169⟩,
   ⟨53, 18, 13, 136314881⟩,
   ⟨53, 18, 17, 329777153⟩,
   ⟨53, 18, 23, 146198757377⟩,
   ⟨257, 10, 17, 526661633⟩,
   ⟨257, 10, 23, 188417⟩,
   ⟨17, 9, 17, 28590369924278273⟩,
   ⟨17, 9, 19, 167699830865921⟩,
   ⟨17, 9, 31, 3262933000193⟩,
   ⟨17, 9, 43, 176129⟩,
   ⟨17, 9, 53, 7760897⟩,
   ⟨17, 10, 37, 151553⟩,
   ⟨17, 10, 41, 83969⟩,
   ⟨17, 10, 53, 11982063617⟩,
   ⟨17, 10, 59, 120833⟩,
   ⟨19, 19, 47, 1133510657⟩,
   ⟨23, 11, 41, 6885377⟩,
   ⟨23, 11, 53, 2387969⟩,
   ⟨41, 20, 47, 1281359873⟩,
   ⟨41, 20, 59, 260332060673⟩,
   ⟨41, 20, 89, 186646529⟩,
   ⟨11, 1, 223, 345931211921⟩,
   ⟨11, 1, 227, 30249113⟩]

private theorem cofactorCertificates_valid : ∀ row ∈ evenCoreCofactorCertificates,
    row.q.Prime ∧ row.q ≠ 2 ∧ row.q ≠ 3 ∧ 0 < row.height ∧
    Odd row.cofactor ∧ Odd row.divisor ∧ row.divisor % 3 = 2 ∧
    Classify.powMod row.q (2 ^ row.height * row.cofactor) row.divisor + 1 = row.divisor := by
  decide +kernel

/-- A bad divisor at the recorded exponent also rules out all its odd multiples. -/
theorem no_witness_even_core_listed_cofactor {row : EvenCoreCofactorCertificate} {u a : ℕ}
    (hrow : row ∈ evenCoreCofactorCertificates) (hu : Odd u) :
    ¬ officialWitness (row.q ^ ((2 ^ row.height * row.cofactor) * u)) a := by
  obtain ⟨hq, hq2, hq3, hs, hm, hdodd, hdmod, htest⟩ :=
    cofactorCertificates_valid row hrow
  have he : Even ((2 ^ row.height * row.cofactor) * u) := even_iff_two_dvd.mpr
    (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_pow_self _ hs.ne') _) _)
  have he0 : (2 ^ row.height * row.cofactor) * u ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by positivity) hm.pos.ne') hu.pos.ne'
  rw [Classify.powMod_eq] at htest
  have hd : row.divisor ∣ row.q ^ (2 ^ row.height * row.cofactor) + 1 := by
    apply Nat.dvd_of_mod_eq_zero
    rw [← Nat.mod_add_mod, htest, Nat.mod_self]
  have hdiv := hd.trans (core_shift_dvd_of_odd_cofactor row.q (2 ^ row.height * row.cofactor) u hu)
  intro hw
  obtain ⟨S, hS, -, hB⟩ := officialCoreBalance hq hq2 he0 hw
  exact incompatible_even_core_bad_divisor hq hq2 hq3 he he0 hdodd hdmod hdiv
    (fun p hp => (hS p hp).1) hB

end UnitaryBalance

#print axioms UnitaryBalance.no_witness_even_core_listed_height
#print axioms UnitaryBalance.no_witness_even_core_listed_cofactor
