import OfficialBalance

open scoped BigOperators

set_option maxRecDepth 8192
set_option maxHeartbeats 800000

namespace UnitaryBalance

private theorem nextFermatShiftDvd {t d k p : ℕ} (ht : 0 < t) (hd : d ∣ t)
    (hk : Odd k) (hm : 1 ≡ 2 ^ d [MOD k]) (hr : p ∣ 2 ^ k + 1) :
    p ∣ (2 ^ (2 ^ t) + 1) + 1 := by
  obtain ⟨j, rfl⟩ := hd
  have he : 0 < (2 : ℕ) ^ (d * j) := by positivity
  have hm' : (1 : ℕ) ≡ 2 ^ (d * j) [MOD k] := by
    simpa only [one_pow, pow_mul] using hm.pow j
  have hdiv : k ∣ 2 ^ (d * j) - 1 :=
    (Nat.modEq_iff_dvd' (show (1 : ℕ) ≤ 2 ^ (d * j) from he)).mp hm'
  obtain ⟨z, hz⟩ := hdiv
  have evenTop : Even ((2 : ℕ) ^ (d * j)) := (by decide : Even (2 : ℕ)).pow_of_ne_zero ht.ne'
  obtain ⟨w, hw⟩ := evenTop
  have oddBelow : Odd ((2 : ℕ) ^ (d * j) - 1) := ⟨w - 1, by omega⟩
  have ho : Odd z := by simpa [hz, Nat.odd_mul, hk] using oddBelow
  have hinherit : 2 ^ k + 1 ∣ 2 ^ (k * z) + 1 := by
    simpa only [one_pow, pow_mul] using
      (ho.nat_add_dvd_pow_add_pow (x := (2 : ℕ) ^ k) (y := 1))
  have hs : ((2 : ℕ) ^ (d * j) - 1) + 1 = 2 ^ (d * j) :=
    Nat.sub_add_cancel he
  calc
    p ∣ 2 ^ k + 1 := hr
    _ ∣ 2 ^ (k * z) + 1 := hinherit
    _ ∣ 2 ^ (2 ^ (d * j)) + 1 + 1 := by
      rw [← hz, ← hs, pow_succ]
      simp only [Nat.add_one_sub_one]
      exact ⟨2, by ring⟩

private theorem coreMember {a r : ℕ} {S : Finset ℕ}
    (hp : r.Prime) (h2 : r ≠ 2) (h3 : r ≠ 3)
    (hs : ∀ p ∈ S, p.Prime)
    (hb : (2 ^ a + 1) * (3 ^ 19 + 1) * ∏ p ∈ S, (p + 1) =
      2 ^ (a + 1) * 3 ^ 19 * ∏ p ∈ S, p)
    (hd : r ∣ 3 ^ 19 + 1) : r ∈ S := by
  have hpos := hp.factorization_pos_of_dvd (Nat.succ_ne_zero (3 ^ 19)) hd
  have hbudget := localPrimeBudget Nat.prime_three h2 h3 hs hb
  by_contra hn
  rw [if_neg hn] at hbudget
  simp only [Nat.succ_eq_add_one] at hpos
  omega

/-- A fixed core shift and the shift of a prime Fermat seed cannot
share a supplier. This excludes six infinite height classes at core 3^19. -/
theorem no_core19_prime_fermat_terminal {t : ℕ} (ht : 0 < t)
    (hp : (2 ^ (2 ^ t) + 1 : ℕ).Prime)
    (hclass : 3 ∣ t ∨ 4 ∣ t ∨ 10 ∣ t ∨ 11 ∣ t ∨ 14 ∣ t ∨ 29 ∣ t) :
    ¬ officialWitness (3 ^ 19) (2 ^ t) := by
  intro hw
  obtain ⟨S, hS, -, hB⟩ := officialCoreBalance Nat.prime_three (by decide) (by decide) hw
  let primeInS p h := (hS p h).1
  let F : ℕ := 2 ^ (2 ^ t) + 1
  have hl : 2 ^ (1 : ℕ) ≤ 2 ^ t :=
    Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) (show 1 ≤ t by omega)
  have hh : 2 ^ (2 ^ (1 : ℕ)) ≤ 2 ^ (2 ^ t) :=
    Nat.pow_le_pow_right (by decide) hl
  have h5 : 5 ≤ F := by dsimp [F]; norm_num at hh; omega
  have hf2 : F ≠ 2 := by omega
  have hf3 : F ≠ 3 := by omega
  have hF : F ∈ S := seedPrimeIsForced Nat.prime_three hp hf2 hf3 primeInS hB (dvd_refl _)
  have hc : 101917 ∈ S := coreMember (by norm_num) (by decide) (by decide)
    primeInS hB (by norm_num)
  have force {p r : ℕ} (hr : r.Prime) (h2 : r ≠ 2) (h3 : r ≠ 3)
      (hm : p ∈ S) (hd : r ∣ p + 1) : r ∈ S :=
    ordinaryPrimeIsForced Nat.prime_three hr h2 h3 primeInS hB hm hd
  have reuse {p s r : ℕ} (hr : r.Prime) (h2 : r ≠ 2) (h3 : r ≠ 3)
      (hpS : p ∈ S) (hsS : s ∈ S) (hpd : r ∣ p + 1) (hsd : r ∣ s + 1)
      (hne : p ≠ s) : False :=
    hne (ordinaryPrimeSupplierUnique Nat.prime_three hr h2 h3 primeInS hB hpS hsS hpd hsd)
  have h131 : 131 ∈ S := force (by decide) (by decide) (by decide) hc (by decide)
  have h389 : 389 ∈ S := force (by decide) (by decide) (by decide) hc (by decide)
  have next {d k p : ℕ} (hd : d ∣ t) (hk : Odd k)
      (hm : 1 ≡ 2 ^ d [MOD k]) (hr : p ∣ 2 ^ k + 1) : p ∣ F + 1 :=
    nextFermatShiftDvd ht hd hk hm hr
  rcases hclass with ht3 | ht4 | ht10 | ht11 | ht14 | ht29
  · have h43 : 43 ∈ S := force (by decide) (by decide) (by decide) hF
      (next (k := 7) ht3 (by decide) (by norm_num [Nat.ModEq]) (by norm_num))
    exact reuse (r := 11) (by decide) (by decide) (by decide)
      h43 h131 (by decide) (by decide) (by decide)
  · have ht4' : 4 ≤ t := Nat.le_of_dvd ht ht4
    have hl : 2 ^ 4 ≤ 2 ^ t := Nat.pow_le_pow_right (by decide) ht4'
    have hh : 2 ^ (2 ^ 4) + 1 ≤ F :=
      Nat.succ_le_succ (Nat.pow_le_pow_right (by decide) hl)
    norm_num at hh
    exact reuse (r := 11) (by decide) (by decide) (by decide)
      hF h131 (next (k := 5) ht4 (by decide) (by norm_num [Nat.ModEq]) (by norm_num)) (by decide) (by omega)
  · have h683 : 683 ∈ S := force (by decide) (by decide) (by decide) hF
      (next (k := 11) ht10 (by decide) (by norm_num [Nat.ModEq]) (by norm_num))
    have h19 : 19 ∈ S := force (by decide) (by decide) (by decide) h683 (by decide)
    exact reuse (r := 5) (by decide) (by decide) (by decide)
      h19 h389 (by decide) (by decide) (by decide)
  · have h179 : 179 ∈ S := force (by decide) (by decide) (by decide) hF
      (next (k := 89) ht11 (by decide) (by norm_num [Nat.ModEq]) (by norm_num))
    exact reuse (r := 5) (by decide) (by decide) (by decide)
      h179 h389 (by decide) (by decide) (by decide)
  · have h1033 : 1033 ∈ S := force (by decide) (by decide) (by decide) hF
      (next (k := 129) ht14 (by decide) (by norm_num [Nat.ModEq]) (by norm_num))
    exact reuse (r := 11) (by decide) (by decide) (by decide)
      h1033 h131 (by decide) (by decide) (by decide)
  · have h467 : 467 ∈ S := force (by decide) (by decide) (by decide) hF
      (next (k := 233) ht29 (by decide) (by norm_num [Nat.ModEq]) (by norm_num))
    exact reuse (r := 13) (by decide) (by decide) (by decide)
      h467 h389 (by decide) (by decide) (by decide)

end UnitaryBalance

#print axioms UnitaryBalance.no_core19_prime_fermat_terminal
