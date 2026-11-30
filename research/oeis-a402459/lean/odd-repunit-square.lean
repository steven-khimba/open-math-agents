import Mathlib

namespace TernaryOddRepunit

private def step (p : ℤ × ℤ) : ℤ × ℤ :=
  (5 * p.1 + 4 * p.2, 6 * p.1 + 5 * p.2)

private def orbit : ℕ → ℤ × ℤ
  | 0 => (1, 1)
  | n + 1 => step (orbit n)

private theorem orbit_positive (n : ℕ) : 0 < (orbit n).1 ∧ 0 < (orbit n).2 := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [orbit, step]
    omega

private theorem orbit_norm (n : ℕ) : 3 * (orbit n).1 ^ 2 - 2 * (orbit n).2 ^ 2 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [orbit, step]
    linear_combination ih

private theorem all_positive_solutions (a b : ℤ) (ha : 0 < a) (hb : 0 < b)
    (h : 3 * a ^ 2 - 2 * b ^ 2 = 1) : ∃ n, orbit n = (a, b) := by
  by_cases hbase : a = 1
  · have hb1 : b = 1 := by
      by_contra hne
      have hge := pow_le_pow_left₀ (by decide : (0 : ℤ) ≤ 2)
        (show 2 ≤ b by omega) 2
      nlinarith only [hge, h, hbase]
    exact ⟨0, by simp [orbit, hbase, hb1]⟩
  have hne2 : a ≠ 2 := by
    rintro rfl
    norm_num at h
    omega
  have ha3 : 3 ≤ a := by omega
  have ha_sq := pow_le_pow_left₀ (by decide : (0 : ℤ) ≤ 3) ha3 2
  have hab : a < b := by
    by_contra! hba
    have hb_sq := pow_le_pow_left₀ hb.le hba 2
    nlinarith only [h, ha_sq, hb_sq]
  have hleft : 4 * b < 5 * a := by
    by_contra! hge
    have hsq := pow_le_pow_left₀ (show 0 ≤ 5 * a by omega) hge 2
    nlinarith only [hsq, h, ha_sq]
  have hright : 6 * a < 5 * b := by
    by_contra! hge
    have hsq := pow_le_pow_left₀ (show 0 ≤ 5 * b by omega) hge 2
    nlinarith only [hsq, h, ha_sq]
  obtain ⟨n, hn⟩ := all_positive_solutions (5*a-4*b) (5*b-6*a)
    (by omega) (by omega) (by linear_combination h)
  refine ⟨n + 1, ?_⟩
  rw [orbit, hn]
  simp only [step, Prod.mk.injEq]
  constructor <;> ring
termination_by a.toNat
decreasing_by omega

private theorem first_mod_three (n : ℕ) :
    (orbit n).1 % 3 = 0 ↔ n % 3 = 1 := by
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | n + 3 =>
    have hstep : (orbit (n+3)).1 = 485 * (orbit n).1 + 396 * (orbit n).2 := by
      change (step (step (step (orbit n)))).1 = _
      simp only [step]
      ring
    rw [hstep]
    have ih := first_mod_three n
    omega

private def cube (p : ℤ × ℤ) : ℤ × ℤ :=
  (3 * p.1 * (p.1 ^ 2 + 2*p.2 ^ 2), p.2 * (9*p.1 ^ 2 + 2*p.2 ^ 2))

private theorem cube_along_orbit (n : ℕ) : cube (orbit n) = orbit (3*n+1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [show 3 * (n+1)+1 = (3*n+1)+3 by omega]
    change cube (step (orbit n)) = step (step (step (orbit (3*n+1))))
    rw [← ih]
    simp only [cube, step, Prod.mk.injEq]
    constructor <;> ring

private theorem factor_of_power_three {x : ℤ} {k : ℕ} (hx : 0 < x)
    (h : x ∣ (3 : ℤ)^k) : x = 1 ∨ (3 : ℤ) ∣ x := by
  have hcast : (x.toNat : ℤ) = x := Int.toNat_of_nonneg hx.le
  have hnat : x.toNat ∣ (3 : ℕ)^k := by
    apply Int.natCast_dvd_natCast.mp
    simpa [hcast] using h
  obtain ⟨j, _, hj⟩ := (Nat.dvd_prime_pow (by decide : Nat.Prime 3)).mp hnat
  have hxpow : x = (3 : ℤ)^j := by
    exact_mod_cast (hcast.symm.trans (congrArg (fun z : ℕ => (z : ℤ)) hj))
  cases j with
  | zero => exact Or.inl (by simpa using hxpow)
  | succ j =>
    exact Or.inr ⟨(3 : ℤ)^j, by rw [hxpow, pow_succ, mul_comm]⟩

private theorem power_three_orbit {n k : ℕ}
    (h : (orbit n).1 = (3 : ℤ)^k) : k = 0 ∨ k = 2 := by
  by_cases hk : k = 0
  · exact Or.inl hk
  right
  have hd : (3 : ℤ) ∣ (orbit n).1 := by
    obtain ⟨j, rfl⟩ : ∃ j, k = j+1 := ⟨k-1, by omega⟩
    exact ⟨(3 : ℤ)^j, by rw [h, pow_succ, mul_comm]⟩
  have hmod := (first_mod_three n).mp (Int.dvd_iff_emod_eq_zero.mp hd)
  let j := n / 3
  have hn : n = 3*j+1 := by dsimp [j]; omega
  let a := (orbit j).1
  let b := (orbit j).2
  have ha : 0 < a := (orbit_positive j).1
  have hnorm : 3*a^2-2*b^2=1 := orbit_norm j
  have hcube : 3*a*(a^2+2*b^2) = (3 : ℤ)^k := by
    have hfirst := congrArg Prod.fst (cube_along_orbit j)
    change 3*a*(a^2+2*b^2) = (orbit (3*j+1)).1 at hfirst
    rwa [← hn, h] at hfirst
  have hfactor : (3 : ℤ)^k = 3*a*(2*a-1)*(2*a+1) := by
    rw [← hcube]
    calc
      3*a*(a^2+2*b^2) = 3*a*(4*a^2-1) := by
        rw [show a^2 + 2*b^2 = 4*a^2-1 by linear_combination -hnorm]
      _ = _ := by ring
  have hminus : (2*a-1) ∣ (3 : ℤ)^k :=
    ⟨3*a*(2*a+1), by rw [hfactor]; ring⟩
  have hplus : (2*a+1) ∣ (3 : ℤ)^k :=
    ⟨3*a*(2*a-1), by rw [hfactor, mul_comm]⟩
  have ha1 : a = 1 := by
    rcases factor_of_power_three (by omega) hminus with hm | hm
    · omega
    rcases factor_of_power_three (by omega) hplus with hp | hp
    · omega
    have htwo : (3 : ℤ) ∣ 2 := by
      have hdiff := dvd_sub hp hm
      rwa [show (2*a+1)-(2*a-1) = 2 by omega] at hdiff
    norm_num at htwo
  have hj : j = 0 := by
    by_contra hne
    obtain ⟨i, hi⟩ : ∃ i, j=i+1 := ⟨j-1, by omega⟩
    have hp := orbit_positive i
    dsimp [a] at ha1
    rw [hi] at ha1
    simp only [orbit, step] at ha1
    omega
  have hn1 : n = 1 := by omega
  rw [hn1] at h
  change (3 : ℤ)^2 = (3 : ℤ)^k at h
  exact ((pow_right_strictMono₀ (by norm_num : (1 : ℤ) < 3)).injective h).symm

/-- The only odd positive ternary repunits that are squares have
length one or five. The proof uses descent and a cubic factorisation. -/
theorem odd_repunit_square {t : ℕ} {b : ℤ} (ht : t % 2 = 1) (hb : 0 < b)
    (h : (3 : ℤ)^t - 1 = 2*b^2) : t = 1 ∨ t = 5 := by
  obtain ⟨k, hk⟩ : ∃ k, t = k*2+1 := ⟨t/2, by omega⟩
  rw [hk, pow_succ, pow_mul] at h
  have hpos : (0 : ℤ) < 3^k := by positivity
  obtain ⟨n, hn⟩ := all_positive_solutions (3^k) b hpos hb (by linear_combination h)
  have hfirst : (orbit n).1 = (3 : ℤ)^k := congrArg Prod.fst hn
  rcases power_three_orbit hfirst with h0 | h2 <;> omega

end TernaryOddRepunit

#print axioms TernaryOddRepunit.odd_repunit_square
