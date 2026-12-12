import Consequences

namespace E935

open scoped BigOperators

private def rad (n : ℕ) : ℕ := ∏ p ∈ n.primeFactors, p

private lemma rad_le_of_dvd {a b : ℕ} (hb : b ≠ 0) (h : a ∣ b) : rad a ≤ rad b := by
  apply Finset.prod_le_prod_of_subset_of_one_le
  · intro p hp
    have hpa := Nat.prime_of_mem_primeFactors hp
    exact Nat.mem_primeFactors.mpr
      ⟨hpa, (Nat.dvd_of_mem_primeFactors hp).trans h, hb⟩
  · intro p hp _
    exact (Nat.prime_of_mem_primeFactors hp).one_le

private lemma rad_mul_le (x y : ℕ) (hx : x ≠ 0) (hy : y ≠ 0) :
    rad (x * y) ≤ rad x * rad y := by
  unfold rad
  rw [Nat.primeFactors_mul hx hy, ← Finset.prod_union_inter]
  exact Nat.le_mul_of_pos_right _ (Finset.prod_pos fun p hp =>
    (Nat.prime_of_mem_primeFactors (Finset.mem_inter.mp hp).1).pos)

private lemma rad_le_self (n : ℕ) (hn : n ≠ 0) : rad n ≤ n :=
  Nat.le_of_dvd (Nat.pos_of_ne_zero hn) (Nat.prod_primeFactors_dvd n)

private lemma pairwise_of_sum (A B : ℕ) (hAB : A.Coprime B) :
    ({A, B, A + B} : Set ℕ).Pairwise Nat.Coprime :=
  OMA.Hall_weak_hall_conjecture_R2_H2.pairwise_of_sum A B hAB

private theorem nat_shift (abc : ConstantABC) (s : ℕ) (hs : 0 < s)
    (δ : ℝ) (hd : 0 < δ) :
    ∃ K : ℝ, 0 < K ∧ ∀ A : ℕ, 0 < A →
      ((A + s : ℕ) : ℝ) ≤ K * ((rad (A * (A + s)) : ℕ) : ℝ) ^ (1 + δ) := by
  obtain ⟨C, hC⟩ := abc δ hd
  let e : ℝ := 1 + δ
  let K : ℝ := (s : ℝ) * (|C| + 1) * (s : ℝ) ^ e
  have hsR : (0 : ℝ) < s := by exact_mod_cast hs
  have he : 0 < e := by dsimp [e]; linarith
  have hK : 0 < K := by
    dsimp [K]
    positivity
  refine ⟨K, hK, fun A hA => ?_⟩
  let g := A.gcd s
  have hg : 0 < g := Nat.gcd_pos_of_pos_left s hA
  have hgA : g ∣ A := Nat.gcd_dvd_left A s
  have hgs : g ∣ s := Nat.gcd_dvd_right A s
  have hgAs : g ∣ A + s := Nat.dvd_add hgA hgs
  have ha : 0 < A / g := Nat.div_pos (Nat.le_of_dvd hA hgA) hg
  have hb : 0 < s / g := Nat.div_pos (Nat.le_of_dvd hs hgs) hg
  have hc : 0 < (A + s) / g := Nat.div_pos (Nat.le_of_dvd (Nat.add_pos_left hA s) hgAs) hg
  have hab : (A / g).Coprime (s / g) := Nat.coprime_div_gcd_div_gcd hg
  have hsum : A / g + s / g = (A + s) / g := by
    rw [← Nat.add_div_of_dvd_right hgA]
  have hpair : ({A / g, s / g, (A + s) / g} : Set ℕ).Pairwise Nat.Coprime := by
    rw [← hsum]
    exact pairwise_of_sum _ _ hab
  have habc := hC (A / g) (s / g) ((A + s) / g) ha hb hc hpair hsum
  let R := rad (A * (A + s))
  let r := rad (A / g * (s / g) * ((A + s) / g))
  have hdivA : A / g ∣ A := Nat.div_dvd_of_dvd hgA
  have hdivs : s / g ∣ s := Nat.div_dvd_of_dvd hgs
  have hdivc : (A + s) / g ∣ A + s := Nat.div_dvd_of_dvd hgAs
  have hdivAC : (A / g) * ((A + s) / g) ∣ A * (A + s) := Nat.mul_dvd_mul hdivA hdivc
  have hR0 : A * (A + s) ≠ 0 := Nat.mul_ne_zero hA.ne' (Nat.add_pos_left hA s).ne'
  have hr_bound : r ≤ s * R := by
    have hrad_ac : rad ((A / g) * ((A + s) / g)) ≤ R := rad_le_of_dvd hR0 hdivAC
    have hrad_b : rad (s / g) ≤ s :=
      (rad_le_of_dvd hs.ne' hdivs).trans (rad_le_self s hs.ne')
    have hm : (A / g) * (s / g) * ((A + s) / g) =
        ((A / g) * ((A + s) / g)) * (s / g) := by ring
    rw [show r = rad (((A / g) * ((A + s) / g)) * (s / g)) by simp [r, hm]]
    calc
      rad (((A / g) * ((A + s) / g)) * (s / g))
          ≤ rad ((A / g) * ((A + s) / g)) * rad (s / g) :=
            rad_mul_le _ _ (Nat.mul_ne_zero ha.ne' hc.ne') hb.ne'
      _ ≤ R * s := Nat.mul_le_mul hrad_ac hrad_b
      _ = s * R := by ac_rfl
  have hrR : (r : ℝ) ≤ (s : ℝ) * R := by exact_mod_cast hr_bound
  have hr_nonneg : (0 : ℝ) ≤ r := by positivity
  have hpow : (r : ℝ) ^ e ≤ ((s : ℝ) * R) ^ e :=
    Real.rpow_le_rpow hr_nonneg hrR he.le
  have hC_le : C ≤ |C| + 1 := by
    have := le_abs_self C
    linarith
  have hrpow0 : (0 : ℝ) ≤ (r : ℝ) ^ e := Real.rpow_nonneg hr_nonneg _
  have habc' : (((A + s) / g : ℕ) : ℝ) < (|C| + 1) * (r : ℝ) ^ e := by
    calc
      (((A + s) / g : ℕ) : ℝ) < C * (r : ℝ) ^ e := by simpa [r, e, rad] using habc
      _ ≤ (|C| + 1) * (r : ℝ) ^ e := mul_le_mul_of_nonneg_right hC_le hrpow0
  have hg_le : g ≤ s := Nat.le_of_dvd hs hgs
  have hgR : (g : ℝ) ≤ s := by exact_mod_cast hg_le
  have hcR : (0 : ℝ) ≤ ((A + s) / g : ℕ) := by positivity
  have hgc : (A + s : ℕ) = g * ((A + s) / g) := (Nat.mul_div_cancel' hgAs).symm
  calc
    ((A + s : ℕ) : ℝ) = (g : ℝ) * (((A + s) / g : ℕ) : ℝ) := by exact_mod_cast hgc
    _ ≤ (s : ℝ) * (((A + s) / g : ℕ) : ℝ) := mul_le_mul_of_nonneg_right hgR hcR
    _ ≤ (s : ℝ) * ((|C| + 1) * (r : ℝ) ^ e) := by
      gcongr
    _ ≤ (s : ℝ) * ((|C| + 1) * (((s : ℝ) * R) ^ e)) := by
      gcongr
    _ = K * (R : ℝ) ^ e := by
      rw [Real.mul_rpow (by positivity) (by positivity)]
      simp only [K]
      ring

theorem shift (abc : ConstantABC) (k : ℤ) (hk : k ≠ 0) (δ : ℝ) (hd : 0 < δ) :
    ∃ K : ℝ, 0 < K ∧ ∀ z : ℤ, k.natAbs < z →
      (z : ℝ) ≤ K *
        ((∏ p ∈ (z * (z - k)).natAbs.primeFactors, p : ℕ) : ℝ) ^ (1 + δ) := by
  have hs : 0 < k.natAbs := Int.natAbs_pos.mpr hk
  obtain ⟨K, hK, hshift⟩ := nat_shift abc k.natAbs hs δ hd
  refine ⟨K, hK, fun z hz => ?_⟩
  have hz0 : 0 < z := lt_of_le_of_lt (Int.natCast_nonneg _) hz
  have hzabs : (z.natAbs : ℤ) = z := Int.natAbs_of_nonneg hz0.le
  by_cases hk0 : 0 ≤ k
  · have hkabs : (k.natAbs : ℤ) = k := Int.natAbs_of_nonneg hk0
    have hdiff : 0 < z - k := by omega
    have hdiffabs : ((z - k).natAbs : ℤ) = z - k := Int.natAbs_of_nonneg hdiff.le
    have hsum : (z - k).natAbs + k.natAbs = z.natAbs := by
      omega
    have hA : 0 < (z - k).natAbs := Int.natAbs_pos.mpr (by omega)
    have h := hshift (z - k).natAbs hA
    rw [hsum] at h
    calc
      (z : ℝ) = (z.natAbs : ℝ) := by
        simpa using congrArg (fun x : ℤ => (x : ℝ)) hzabs.symm
      _ ≤ K * ((rad ((z - k).natAbs * z.natAbs) : ℕ) : ℝ) ^ (1 + δ) := h
      _ = K * ((∏ p ∈ (z * (z - k)).natAbs.primeFactors, p : ℕ) : ℝ) ^ (1 + δ) := by
        rw [Int.natAbs_mul]
        simp only [rad, mul_comm]
  · have hkneg : k < 0 := lt_of_not_ge hk0
    have hsum : z.natAbs + k.natAbs = (z - k).natAbs := by
      have hnegabs : (k.natAbs : ℤ) = -k := Int.ofNat_natAbs_of_nonpos hkneg.le
      have hdiff : 0 ≤ z - k := by omega
      have hdiffabs : ((z - k).natAbs : ℤ) = z - k := Int.natAbs_of_nonneg hdiff
      omega
    have h := hshift z.natAbs (Int.natAbs_pos.mpr (by omega))
    rw [hsum] at h
    calc
      (z : ℝ) ≤ ((z - k).natAbs : ℕ) := by
        have hdiffabs : ((z - k).natAbs : ℤ) = z - k :=
          Int.natAbs_of_nonneg (show 0 ≤ z - k by omega)
        rw [show (((z - k).natAbs : ℕ) : ℝ) = (z - k : ℤ) by
          simpa using congrArg (fun x : ℤ => (x : ℝ)) hdiffabs]
        exact_mod_cast (show z ≤ z - k by omega)
      _ ≤ K * ((rad (z.natAbs * (z - k).natAbs) : ℕ) : ℝ) ^ (1 + δ) := h
      _ = K * ((∏ p ∈ (z * (z - k)).natAbs.primeFactors, p : ℕ) : ℝ) ^ (1 + δ) := by
        rw [Int.natAbs_mul]
        simp only [rad]

end E935
