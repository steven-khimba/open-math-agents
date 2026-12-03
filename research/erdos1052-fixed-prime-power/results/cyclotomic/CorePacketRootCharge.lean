import CoreSeedRootCongruence

namespace UnitaryBalance

/-- Integer size bound after applying the signed multiplier congruence. -/
theorem coreRootChargeNumeric {p H x E J : ℕ}
    (hH : 3 ≤ H) (hHodd : Odd H) (hx : 2 ≤ x) (hxeven : Even x)
    (hE : 0 < E) (hJ : 0 < J)
    (hs : p + 1 = x * H ^ J) (hdivsize : p ≤ x ^ E + 1)
    (hseedsize : 2 * p ≤ H ^ E + 1) : J + 1 < E ∨ (H = 3 ∧ E = 2 ∧ J = 1 ∧ p = 5) := by
  have hpowSize (k : ℕ) (hk : k + 1 = E) : H ^ J ≤ x ^ k + 1 := by
    rw [← hk, pow_succ] at hdivsize
    by_contra! hbad
    have hb : x ^ k + 2 ≤ H ^ J := by omega
    have hmul := Nat.mul_le_mul_left x hb
    rw [mul_add, ← hs, mul_comm x (x ^ k)] at hmul
    nlinarith
  have hHj : H ≤ H ^ J := by
    calc
      H = H ^ 1 := by simp
      _ ≤ H ^ J := Nat.pow_le_pow_right (by omega) hJ
  by_cases hb : J + 1 < E
  · exact Or.inl hb
  right
  have hn : E ≤ J + 1 := by omega
  by_cases he1 : E = 1
  · have := hpowSize 0 (by omega)
    simp at this
    omega
  by_cases he2 : E = 2
  · have hpw := hpowSize 1 (by omega)
    simp only [pow_one] at hpw
    have hxl : H - 1 ≤ x := by omega
    have hm : (H - 1) * H ≤ x * H ^ J := Nat.mul_le_mul hxl hHj
    rw [← hs] at hm
    rw [he2, pow_two] at hseedsize
    have hHeq : H = 3 := by
      by_contra! hnot
      have hfour : 4 ≤ H := by omega
      have hm' : (H - 1) * H + H = H * H := by
        calc
          (H - 1) * H + H = (H - 1) * H + 1 * H := by rw [one_mul]
          _ = H * H := by rw [← Nat.add_mul, Nat.sub_add_cancel (by omega : 1 ≤ H)]
      have hfourmul : 4 * H ≤ H * H := Nat.mul_le_mul_right _ hfour
      omega
    have hp : p = 5 := by subst H; norm_num at hm hseedsize; omega
    have hJeq : J = 1 := by
      by_contra! hnot
      have hJ2 : 2 ≤ J := by omega
      have hjpow : H ^ 2 ≤ H ^ J := Nat.pow_le_pow_right (by omega) hJ2
      have hmul : 2 * H ^ 2 ≤ x * H ^ J := Nat.mul_le_mul hx hjpow
      rw [← hs, hHeq, hp] at hmul
      norm_num at hmul
    exact ⟨hHeq, he2, hJeq, hp⟩
  · have hE3 : 3 ≤ E := by omega
    let k := E - 1
    have hk : k + 1 = E := by dsimp [k]; omega
    have hk2 : 2 ≤ k := by omega
    have hkj : k ≤ J := by omega
    have hpw : H ^ k ≤ x ^ k + 1 :=
      (Nat.pow_le_pow_right (by omega) hkj).trans (hpowSize k hk)
    have hHl : H ≤ x := by
      by_contra! hl
      have hbase : x ^ k + 2 ≤ (x + 1) ^ k := by
        have he : k - 2 + 2 = k := by omega
        have h1 : 1 ≤ x ^ (k - 2) := one_le_pow₀ (by omega)
        have h2 : (2 : ℕ) ≤ x ^ (k - 2) * 2 := by omega
        have h3 : x ^ 2 + 2 ≤ (x + 1) ^ 2 := by nlinarith
        calc
          x ^ k + 2 ≤ x ^ (k - 2) * (x ^ 2 + 2) := by
            rw [mul_add, ← pow_add, he]
            omega
          _ ≤ (x + 1) ^ (k - 2) * (x + 1) ^ 2 :=
            Nat.mul_le_mul (Nat.pow_le_pow_left (by omega) _) h3
          _ = (x + 1) ^ k := by rw [← pow_add, he]
      have hcontra := hbase.trans (Nat.pow_le_pow_left (by omega : x + 1 ≤ H) k)
      omega
    have hHx : H + 1 ≤ x := by
      obtain ⟨a, ha⟩ := hHodd
      obtain ⟨b, hb⟩ := hxeven
      omega
    have hmul : (H + 1) * H ^ k ≤ x * H ^ J :=
      Nat.mul_le_mul hHx (Nat.pow_le_pow_right (by omega) hkj)
    rw [← hs, add_mul, one_mul, ← pow_succ', hk] at hmul
    have hp2 : 3 ≤ H ^ k := hH.trans (by
      calc
        H = H ^ 1 := by simp
        _ ≤ H ^ k := Nat.pow_le_pow_right (by omega) (by omega))
    omega

/-- A charged root of a core seed cannot use all but its common divisor
with the packet exponent, except in the core `3^2` at its root `5`. -/
theorem coreRootChargeBound {p q n j x : ℕ} [Fact p.Prime]
    (hp2 : p ≠ 2) (hq : 3 ≤ q) (hqodd : Odd q)
    (hn : 0 < n) (hj : 0 < j) (hx : 2 ≤ x) (hxeven : Even x)
    (hroot : p ∣ q ^ n + 1) (hshift : p + 1 = x * q ^ j) :
    j + n.gcd j < n ∨ (q = 3 ∧ n = 2 ∧ j = 1 ∧ p = 5) := by
  let d := n.gcd j
  have hd : 0 < d := Nat.gcd_pos_of_pos_left j hn
  obtain ⟨E, hne⟩ := Nat.gcd_dvd_left n j
  obtain ⟨J, hje⟩ := Nat.gcd_dvd_right n j
  change n = d * E at hne
  change j = d * J at hje
  have hE : 0 < E := by
    by_contra! h
    have hz : E = 0 := by omega
    simp [hz] at hne
    omega
  have hJ : 0 < J := by
    by_contra! h
    have hz : J = 0 := by omega
    simp [hz] at hje
    omega
  have hseed : p ∣ q ^ (d * E) + 1 := by rwa [← hne]
  have hs : p + 1 = x * q ^ (d * J) := by rwa [← hje]
  have hds := core_seed_root_dvd_signed_multiplier hseed hs (by omega : 1 ≤ x)
  have hxs : 1 < x ^ E := by
    calc
      1 < x ^ 1 := by simp only [pow_one]; omega
      _ ≤ x ^ E := Nat.pow_le_pow_right (by omega) hE
  have hdivsize : p ≤ x ^ E + 1 := by
    rcases hds with h | h
    · exact Nat.le_of_dvd (by omega) h
    · have hp := Nat.le_of_dvd (by omega : 0 < x ^ E - 1) h
      omega
  have hseedsize : 2 * p ≤ (q ^ d) ^ E + 1 := by
    obtain ⟨k, hk⟩ := hseed
    have hkpos : 0 < k := by
      by_contra! h
      have hz : k = 0 := by omega
      simp [hz] at hk
    have hmod : q ^ (d * E) % 2 = 1 := Nat.odd_iff.mp hqodd.pow
    have hpmod : p % 2 = 1 := Nat.odd_iff.mp ((Fact.out : p.Prime).odd_of_ne_two hp2)
    have he := congrArg (fun t : ℕ => t % 2) hk
    simp only [Nat.add_mod, hmod, Nat.mul_mod p k 2, hpmod, one_mul, Nat.mod_mod] at he
    norm_num at he
    have hk2 : 2 ≤ k := by omega
    calc
      2 * p = p * 2 := Nat.mul_comm _ _
      _ ≤ p * k := Nat.mul_le_mul_left _ hk2
      _ = (q ^ d) ^ E + 1 := by rw [← hk, pow_mul]
  have hqpow : q ≤ q ^ d := by
    calc
      q = q ^ 1 := by simp
      _ ≤ q ^ d := Nat.pow_le_pow_right (by omega) hd
  have hh : 3 ≤ q ^ d := hq.trans hqpow
  have hs' : p + 1 = x * (q ^ d) ^ J := by rw [← pow_mul, ← hje, hshift]
  rcases coreRootChargeNumeric hh hqodd.pow hx hxeven hE hJ hs' hdivsize hseedsize with h | h
  · left
    change j + d < n
    rw [hje, hne]
    simpa [Nat.mul_add] using Nat.mul_lt_mul_of_pos_left h hd
  · rcases h with ⟨hQ, rfl, rfl, rfl⟩
    have hq3 : q = 3 := by omega
    have hd1 : d = 1 := by
      by_contra! hd1
      have hqpow2 : q ^ 2 ≤ q ^ d := Nat.pow_le_pow_right (by omega) (by omega)
      rw [hQ, hq3] at hqpow2
      norm_num at hqpow2
    exact Or.inr ⟨hq3, by omega, by omega, rfl⟩

end UnitaryBalance

#print axioms UnitaryBalance.coreRootChargeBound
