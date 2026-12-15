import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.BigOperators.Group.List.Defs

namespace FermatUnary

theorem one_charge {q p : ℕ} (hseed : q % 16 = 1) (hrow : q + 1 = 6 * p) :
    p % 8 = 3 := by
  omega

theorem three_charges {q p : ℕ} (hseed : q % 16 = 1) (hrow : q + 1 = 54 * p) :
    p % 8 = 3 := by
  omega

theorem two_charge_first {q p : ℕ} (hseed : q % 256 = 1) (hrow : q + 1 = 18 * p) :
    p % 128 = 57 := by
  omega

theorem two_charge_chain {p r s : ℕ} (hp : p % 128 = 57)
    (hpr : p + 1 = 2 * r) (hrs : r + 1 = 2 * s) :
    r % 64 = 29 ∧ s % 32 = 15 := by
  omega

/-- Carry an inverse-residue calculation down a unary edge, dropping
exactly the bits consumed by the dyadic cost of the edge. -/
theorem unary_step {D p r n u h k : ℕ}
    (hsource : D * p ≡ n [MOD 2 ^ (h + k)])
    (hrow : p + 1 = 2 ^ h * r)
    (hnumerator : n + D = 2 ^ h * u) :
    D * r ≡ u [MOD 2 ^ k] := by
  have hcong := hsource.add_right D
  have hleft : D * p + D = 2 ^ h * (D * r) := by
    calc
      D * p + D = D * (p + 1) := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 ^ h * (D * r) := by rw [hrow, Nat.mul_left_comm]
  rw [hleft, hnumerator, pow_add] at hcong
  exact Nat.ModEq.mul_left_cancel' (Nat.ne_of_gt (Nat.pow_pos (by decide))) hcong

theorem bare_leaf_residue {D p n u h k : ℕ}
    (hsource : D * p ≡ n [MOD 2 ^ (h + k)])
    (hleaf : p + 1 = 2 ^ h) (hnumerator : n + D = 2 ^ h * u) :
    D ≡ u [MOD 2 ^ k] := by
  have hrow : p + 1 = 2 ^ h * 1 := by simpa only [Nat.mul_one] using hleaf
  simpa only [Nat.mul_one] using unary_step hsource hrow hnumerator

theorem inferred_cost {D p n u h : ℕ} (hD : Odd D) (hu : Odd u)
    (hsource : D * p ≡ n [MOD 2 ^ (h + 1)])
    (hnumerator : n + D = 2 ^ h * u) :
    p + 1 ≡ 2 ^ h [MOD 2 ^ (h + 1)] := by
  have hsum : D * (p + 1) ≡ 2 ^ h * u [MOD 2 ^ (h + 1)] := by
    rw [Nat.mul_add, Nat.mul_one, ← hnumerator]
    exact hsource.add_right D
  have hud : u ≡ D [MOD 2] := (Nat.odd_iff.mp hu).trans (Nat.odd_iff.mp hD).symm
  have hscaled := hud.mul_left' (2 ^ h)
  rw [← pow_succ] at hscaled
  have hcop := (Nat.coprime_pow_left_iff (by omega : 0 < h + 1) 2 D).mpr
    (Nat.coprime_two_left.mpr hD)
  apply Nat.ModEq.cancel_left_of_coprime hcop
  exact hsum.trans (by simpa only [Nat.mul_comm D] using hscaled)

/-- A row of even dyadic cost needs an odd part other than 1 modulo 3,
unless its source is divisible by 3. -/
theorem even_cost_divisible {p h d : ℕ} (heven : Even h) (hd : d % 3 = 1)
    (hrow : p + 1 = 2 ^ h * d) : 3 ∣ p := by
  obtain ⟨k, hk⟩ := heven
  have hpow : 2 ^ h ≡ 1 [MOD 3] := by
    rw [hk, pow_add, ← mul_pow]
    simpa only [one_pow] using (by decide : 2 * 2 ≡ 1 [MOD 3]).pow k
  have hmul := hpow.mul (show d ≡ 1 [MOD 3] from hd)
  rw [← hrow] at hmul
  change (p + 1) % 3 = 1 at hmul
  omega

private theorem product_residue {a : ℕ} (ha8 : a < 8) (ha : a * a % 8 = 1)
    {rows : List ℕ} (hrows : ∀ r ∈ rows, r % 8 = 1 ∨ r % 8 = a) :
    rows.prod % 8 = 1 ∨ rows.prod % 8 = a := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    have hr := hrows r (by simp)
    have hs := ih (fun s hs => hrows s (by simp [hs]))
    simp only [List.prod_cons, Nat.mul_mod r rs.prod 8]
    rcases hr with hr | hr <;> rcases hs with hs | hs
    · left
      rw [hr, hs]
    · right
      simpa [hr, hs] using Nat.mod_eq_of_lt ha8
    · right
      simpa [hr, hs] using Nat.mod_eq_of_lt ha8
    · exact Or.inl (by simpa only [hr, hs] using ha)

/-- Without a child of residue 3, a product of residue 3 needs both
residue 5 and residue 7 when every factor is 1, 5 or 7 modulo 8. -/
theorem needs_mixed_children {rows : List ℕ}
    (hrows : ∀ r ∈ rows, r % 8 = 1 ∨ r % 8 = 5 ∨ r % 8 = 7)
    (hprod : rows.prod % 8 = 3) :
    (∃ r ∈ rows, r % 8 = 5) ∧ (∃ r ∈ rows, r % 8 = 7) := by
  constructor
  · by_contra hn
    push Not at hn
    have h := product_residue (a := 7) (by decide) (by decide)
      (fun r hr => (hrows r hr).elim Or.inl
        (fun hh => hh.elim (fun h5 => (hn r hr h5).elim) Or.inr))
    omega
  · by_contra hn
    push Not at hn
    have h := product_residue (a := 5) (by decide) (by decide)
      (fun r hr => (hrows r hr).elim Or.inl
        (fun hh => hh.elim Or.inr (fun h7 => (hn r hr h7).elim)))
    omega

/-- A six-bit period with increment 3 cannot continue through seven
prime vertices above 7. -/
theorem seven_cycle_collision (p : ℕ → ℕ)
    (hstep : ∀ k < 6, 64 * p (k + 1) = p k + 3) :
    ∃ k < 7, 7 ∣ p k := by
  have hl : ∀ k ≤ 6, p k % 7 = (p 0 + 3 * k) % 7 := by
    intro k hk
    induction k with
    | zero => simp
    | succ k ih =>
      have h := hstep k (by omega)
      have hmod := ih (by omega)
      omega
  let k := (5 * (7 - p 0 % 7)) % 7
  have hk : k < 7 := Nat.mod_lt _ (by decide)
  have hm := hl k (by omega)
  refine ⟨k, hk, Nat.dvd_of_mod_eq_zero ?_⟩
  omega

theorem period_collision {ell H C : ℕ} [Fact ell.Prime]
    (hpow : (2 : ZMod ell) ^ H = 1) (hC : (C : ZMod ell) ≠ 0)
    (p : ℕ → ℕ) (hstep : ∀ k, k + 1 < ell → 2 ^ H * p (k + 1) = p k + C) :
    ∃ k < ell, ell ∣ p k := by
  have hline : ∀ k < ell, (p k : ZMod ell) = (p 0 : ZMod ell) + k * C := by
    intro k hk
    induction k with
    | zero => simp
    | succ k ih =>
      have h := congrArg (fun x : ℕ => (x : ZMod ell)) (hstep k hk)
      push_cast at h
      rw [hpow, one_mul, ih (by omega)] at h
      rw [h, Nat.cast_succ, add_mul, one_mul, add_assoc]
  let x : ZMod ell := -(p 0 : ZMod ell) / (C : ZMod ell)
  have hx : x.val < ell := x.val_lt
  refine ⟨x.val, hx, (ZMod.natCast_eq_zero_iff _ _).mp ?_⟩
  rw [hline x.val hx, ZMod.natCast_zmod_val]
  simp [x, div_mul_cancel₀ _ hC]

theorem carry_size_bound {seedBound priorFactor current factor child : ℕ}
    (hprefix : seedBound ≤ priorFactor * current)
    (hrow : current + 1 = factor * child) :
    seedBound ≤ (priorFactor * factor) * child := by
  calc
    seedBound ≤ priorFactor * current := hprefix
    _ ≤ priorFactor * (current + 1) := Nat.mul_le_mul_left _ (by omega)
    _ = (priorFactor * factor) * child := by rw [hrow, Nat.mul_assoc]

theorem above_cutoff {multiplier child bits cutoff t : ℕ}
    (hbits : bits + cutoff ≤ t + 1)
    (hmul : multiplier < 2 ^ bits)
    (hsize : 2 ^ (t + 1) ≤ multiplier * child) :
    2 ^ cutoff < child := by
  by_contra! hchild
  have hlt : 2 ^ (t + 1) < 2 ^ (t + 1) := calc
    2 ^ (t + 1) ≤ multiplier * child := hsize
    _ ≤ multiplier * 2 ^ cutoff := Nat.mul_le_mul_left _ hchild
    _ < 2 ^ bits * 2 ^ cutoff := Nat.mul_lt_mul_of_pos_right hmul (Nat.pow_pos (by decide))
    _ = 2 ^ (bits + cutoff) := (pow_add _ _ _).symm
    _ ≤ 2 ^ (t + 1) := Nat.pow_le_pow_right (by decide) hbits
  exact (Nat.lt_irrefl _ hlt)

theorem odd_seed_three {a : ℕ} (hodd : a % 2 = 1) : 3 ∣ 2 ^ a + 1 := by
  have ha : a = 2 * (a / 2) + 1 := by omega
  obtain ⟨k, rfl⟩ : ∃ k, a = 2 * k + 1 := ⟨a / 2, ha⟩
  rw [pow_succ, pow_mul]
  have hfour : 4 ≡ 1 [MOD 3] := by decide
  have hpow : 4 ^ k ≡ 1 [MOD 3] := by simpa using hfour.pow k
  have hseed : 4 ^ k * 2 + 1 ≡ 3 [MOD 3] := (hpow.mul_right 2).add_right 1
  exact Nat.dvd_of_mod_eq_zero hseed

theorem exists_negative_prime {n : ℕ} (hn : n % 3 = 2) :
    ∃ p, p.Prime ∧ p % 3 = 2 ∧ p ∣ n := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    obtain ⟨p, hp, hpn⟩ := Nat.exists_prime_and_dvd (n := n) (by omega)
    by_cases hnegative : p % 3 = 2
    · exact ⟨p, hp, hnegative, hpn⟩
    have hnonzero : p % 3 ≠ 0 := by
      intro hz
      have hdiv : 3 ∣ n := (Nat.dvd_of_mod_eq_zero hz).trans hpn
      have := Nat.mod_eq_zero_of_dvd hdiv
      omega
    have hpone : p % 3 = 1 := by omega
    obtain ⟨m, rfl⟩ := hpn
    rw [Nat.mul_mod, hpone, one_mul, Nat.mod_mod] at hn
    have hsmaller : m < p * m := by
      simpa using Nat.mul_lt_mul_of_pos_right hp.one_lt (show 0 < m by omega)
    obtain ⟨q, hq, hnegativeQ, hqm⟩ := ih m hsmaller hn
    exact ⟨q, hq, hnegativeQ, dvd_mul_of_dvd_right hqm p⟩

#print axioms one_charge
#print axioms three_charges
#print axioms two_charge_first
#print axioms two_charge_chain
#print axioms unary_step
#print axioms bare_leaf_residue
#print axioms inferred_cost
#print axioms even_cost_divisible
#print axioms needs_mixed_children
#print axioms seven_cycle_collision
#print axioms period_collision
#print axioms carry_size_bound
#print axioms above_cutoff
#print axioms odd_seed_three
#print axioms exists_negative_prime

end FermatUnary
