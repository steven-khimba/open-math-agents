import Mathlib
import FormalConjectures.ErdosProblems.«1052»
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1

/-!
# Growth restriction glued for general odd parts

Proves `log a > (54/125)*2^s - 1` from `Erdos1052.IsUnitaryPerfect` for every
exponent `a = 2^s*m` (`m` odd, `s >= 4`, `a >= 48`) in the exact-card-three
branch, defining S, T, X, f from n and chaining all verified lemmas.
-/

open scoped BigOperators

namespace Erdos1052ThreePrime

private theorem index_le_of_strictMono {n : ℕ} (f : Fin n → ℕ)
    (hf : StrictMono f) (i : Fin n) : i ≤ f i := by
  have claim : ∀ k : ℕ, ∀ i : Fin n, i.val = k → k ≤ f i := by
    intro k
    induction k using Nat.strong_induction_on with
    | h k ih =>
      intro i hik
      by_cases hk : k = 0
      · omega
      · have hkn : k < n := by simpa [hik] using i.isLt
        let i' : Fin n := ⟨k - 1, by omega⟩
        have hi' : i' < i := by
          apply Fin.mk_lt_mk.mpr
          rw [hik]
          omega
        have hprev : (i' : ℕ) ≤ f i' := ih (k - 1) (by omega) i' rfl
        have hstep : f i' < f i := hf hi'
        change k - 1 ≤ f i' at hprev
        omega
  exact claim i.val i rfl

private theorem harmonic_mono_nat {a b : ℕ} (hab : a ≤ b) : harmonic a ≤ harmonic b := by
  rw [harmonic, harmonic]
  apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hab)
  intro i hi hnot
  positivity

/-- Compressing arbitrary distinct nonnegative indices to their increasing
ranks can only increase the reciprocal sum.  This is the step needed because
the actual progression indices need not be at most the number of primes. -/
theorem reciprocal_succ_sum_le_harmonic_card (T : Finset ℕ) :
    ∑ q ∈ T, ((((q + 1 : ℕ) : ℚ)⁻¹)) ≤ harmonic T.card := by
  let e : Fin T.card ↪o ℕ := T.orderEmbOfFin rfl
  have hindex (i : Fin T.card) : (i : ℕ) ≤ e i :=
    index_le_of_strictMono e e.strictMono i
  calc
    ∑ q ∈ T, ((((q + 1 : ℕ) : ℚ)⁻¹)) =
        ∑ i : Fin T.card, ((((e.toEmbedding i + 1 : ℕ) : ℚ)⁻¹)) := by
      have hsum := congrArg
        (fun U : Finset ℕ ↦ ∑ q ∈ U, ((((q + 1 : ℕ) : ℚ)⁻¹)))
        (T.map_orderEmbOfFin_univ rfl)
      simpa only [Finset.sum_map, e] using hsum.symm
    _ ≤ ∑ i : Fin T.card, (((((i : ℕ) + 1 : ℕ) : ℚ)⁻¹)) := by
      exact Finset.sum_le_sum fun i hi ↦
        inv_anti₀ (by positivity : (0 : ℚ) < (((i : ℕ) + 1 : ℕ) : ℚ))
          (by exact_mod_cast Nat.add_le_add_right (hindex i) 1)
    _ = harmonic T.card := by
      rw [harmonic]
      simpa using (Fin.sum_univ_eq_sum_range
        (fun i : ℕ ↦ ((i + 1 : ℕ) : ℚ)⁻¹) T.card)

/-- Rank-compressed version of `reciprocal_sum_le_harmonic`.  Only a bound on
the number of distinct progression indices is required. -/
theorem reciprocal_sum_le_harmonic_of_card
    (S : Finset ℕ) (D N : ℕ) (j : ℕ → ℕ)
    (hD : 0 < D)
    (hinj : Set.InjOn j (S : Set ℕ))
    (hcard : S.card ≤ N)
    (hlower : ∀ p ∈ S, D * (j p + 1) ≤ p) :
    ∑ p ∈ S, ((p : ℚ)⁻¹) ≤ harmonic N / D := by
  let T := S.image j
  have hTcard : T.card = S.card := Finset.card_image_iff.mpr hinj
  have hpoint : ∀ p ∈ S,
      ((p : ℚ)⁻¹) ≤ (((D * (j p + 1) : ℕ) : ℚ)⁻¹) := by
    intro p hp
    have hprod : 0 < D * (j p + 1) := Nat.mul_pos hD (Nat.succ_pos _)
    exact inv_anti₀ (by exact_mod_cast hprod) (by exact_mod_cast hlower p hp)
  have hharmT : ∑ q ∈ T, ((((q + 1 : ℕ) : ℚ)⁻¹)) ≤ harmonic N := by
    calc
      ∑ q ∈ T, ((((q + 1 : ℕ) : ℚ)⁻¹)) ≤ harmonic T.card :=
        reciprocal_succ_sum_le_harmonic_card T
      _ ≤ harmonic N := by
        exact harmonic_mono_nat (hTcard.symm ▸ hcard)
  calc
    ∑ p ∈ S, ((p : ℚ)⁻¹)
        ≤ ∑ p ∈ S, (((D * (j p + 1) : ℕ) : ℚ)⁻¹) :=
          Finset.sum_le_sum fun p hp ↦ hpoint p hp
    _ = (∑ q ∈ T, ((((q + 1 : ℕ) : ℚ)⁻¹))) / D := by
          rw [Finset.sum_image hinj]
          simp only [Nat.cast_mul, mul_inv_rev, div_eq_mul_inv]
          rw [← Finset.sum_mul]
    _ ≤ harmonic N / D := by
          exact div_le_div_of_nonneg_right hharmT (by positivity : (0 : ℚ) ≤ D)

theorem reciprocal_sum_le_harmonic
    (S : Finset ℕ) (D N : ℕ) (j : ℕ → ℕ)
    (hD : 0 < D)
    (hinj : Set.InjOn j (S : Set ℕ))
    (hrange : ∀ p ∈ S, j p < N)
    (hlower : ∀ p ∈ S, D * (j p + 1) ≤ p) :
    ∑ p ∈ S, ((p : ℚ)⁻¹) ≤ harmonic N / D := by
  have hpoint : ∀ p ∈ S,
      ((p : ℚ)⁻¹) ≤ (((D * (j p + 1) : ℕ) : ℚ)⁻¹) := by
    intro p hp
    have hprod : 0 < D * (j p + 1) := Nat.mul_pos hD (Nat.succ_pos _)
    exact inv_anti₀ (by exact_mod_cast hprod) (by exact_mod_cast hlower p hp)
  calc
    ∑ p ∈ S, ((p : ℚ)⁻¹)
        ≤ ∑ p ∈ S, (((D * (j p + 1) : ℕ) : ℚ)⁻¹) :=
          Finset.sum_le_sum fun p hp ↦ hpoint p hp
    _ = ∑ q ∈ S.image j, ((((D * (q + 1) : ℕ) : ℚ)⁻¹)) := by
          rw [Finset.sum_image]
          intro p hp q hq heq
          exact hinj hp hq heq
    _ ≤ ∑ q ∈ Finset.range N, ((((D * (q + 1) : ℕ) : ℚ)⁻¹)) := by
          apply Finset.sum_le_sum_of_subset_of_nonneg
          · intro q hq
            rcases Finset.mem_image.mp hq with ⟨p, hp, rfl⟩
            exact Finset.mem_range.mpr (hrange p hp)
          · intro q hq hnot
            positivity
    _ = harmonic N / D := by
          rw [harmonic]
          push_cast
          simp only [mul_inv_rev]
          simp [div_eq_mul_inv, ← Finset.mul_sum, mul_comm]

theorem reciprocal_sum_le_one_add_log
    (S : Finset ℕ) (D N : ℕ) (j : ℕ → ℕ)
    (hD : 0 < D)
    (hinj : Set.InjOn j (S : Set ℕ))
    (hrange : ∀ p ∈ S, j p < N)
    (hlower : ∀ p ∈ S, D * (j p + 1) ≤ p) :
    ∑ p ∈ S, ((p : ℝ)⁻¹) ≤ (1 + Real.log N) / D := by
  have hrat := reciprocal_sum_le_harmonic S D N j hD hinj hrange hlower
  have hcast :
      (∑ p ∈ S, ((p : ℚ)⁻¹ : ℚ) : ℝ) =
        ∑ p ∈ S, ((p : ℝ)⁻¹) := by
    push_cast
    rfl
  have hharm : (harmonic N : ℝ) ≤ 1 + Real.log N := harmonic_le_one_add_log N
  have hDreal : 0 ≤ (D : ℝ) := by positivity
  rw [← hcast]
  calc
    (∑ p ∈ S, ((p : ℚ)⁻¹ : ℚ) : ℝ)
        ≤ ((harmonic N / D : ℚ) : ℝ) := by exact_mod_cast hrat
    _ = (harmonic N : ℝ) / D := by push_cast; rfl
    _ ≤ (1 + Real.log N) / D := div_le_div_of_nonneg_right hharm hDreal

/-- Real-valued corollary of the rank-compressed bound. -/
theorem reciprocal_sum_le_one_add_log_of_card
    (S : Finset ℕ) (D N : ℕ) (j : ℕ → ℕ)
    (hD : 0 < D)
    (hinj : Set.InjOn j (S : Set ℕ))
    (hcard : S.card ≤ N)
    (hlower : ∀ p ∈ S, D * (j p + 1) ≤ p) :
    ∑ p ∈ S, ((p : ℝ)⁻¹) ≤ (1 + Real.log N) / D := by
  have hrat := reciprocal_sum_le_harmonic_of_card S D N j hD hinj hcard hlower
  have hcast :
      (∑ p ∈ S, ((p : ℚ)⁻¹ : ℚ) : ℝ) =
        ∑ p ∈ S, ((p : ℝ)⁻¹) := by
    push_cast
    rfl
  have hharm : (harmonic N : ℝ) ≤ 1 + Real.log N := harmonic_le_one_add_log N
  have hDreal : 0 ≤ (D : ℝ) := by positivity
  rw [← hcast]
  calc
    (∑ p ∈ S, ((p : ℚ)⁻¹ : ℚ) : ℝ)
        ≤ ((harmonic N / D : ℚ) : ℝ) := by exact_mod_cast hrat
    _ = (harmonic N : ℝ) / D := by push_cast; rfl
    _ ≤ (1 + Real.log N) / D := div_le_div_of_nonneg_right hharm hDreal

/-- The numerical estimate needed for the `m = 1`, `16 ∣ a` branch.  It is
deliberately a little weaker than the paper's decimal estimate, but keeps the
strict rational threshold `0.186`. -/
theorem one_add_log_div_two_lt (t : ℕ) (ht : 16 ≤ t) :
    (1 + Real.log t) / (2 * t) < (93 / 500 : ℝ) := by
  have ht0 : (0 : ℝ) < t := by exact_mod_cast (lt_of_lt_of_le (by norm_num : 0 < 16) ht)
  have hquarter : (0 : ℝ) < (t : ℝ) / 4 := div_pos ht0 (by norm_num)
  have hlogquarter := Real.log_le_sub_one_of_pos hquarter
  have hlogfour : Real.log 4 < (7 / 5 : ℝ) := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    norm_num
    linarith [Real.log_two_lt_d9]
  have hsplit : Real.log t = Real.log 4 + Real.log ((t : ℝ) / 4) := by
    rw [← Real.log_mul (by norm_num : (4 : ℝ) ≠ 0) (ne_of_gt hquarter)]
    congr 1
    field_simp
  have hlog : Real.log t < (t : ℝ) / 4 + 2 / 5 := by
    rw [hsplit]
    linarith
  rw [div_lt_iff₀ (by positivity : (0 : ℝ) < 2 * t)]
  have ht16 : (16 : ℝ) ≤ t := by exact_mod_cast ht
  nlinarith

/-- No indexed seed-prime layer can simultaneously satisfy the elementary
order-progression upper bound and the `0.186` abundance lower bound when the
odd part of the binary exponent is one. -/
theorem power_of_two_odd_part_excluded
    (S : Finset ℕ) (t : ℕ) (j : ℕ → ℕ)
    (ht : 16 ≤ t)
    (hinj : Set.InjOn j (S : Set ℕ))
    (hcard : S.card ≤ t)
    (hlower : ∀ p ∈ S, (2 * t) * (j p + 1) ≤ p)
    (habundance : (93 / 500 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹)) : False := by
  have htpos : 0 < 2 * t := by omega
  have hupper := reciprocal_sum_le_one_add_log_of_card S (2 * t) t j
    htpos hinj hcard hlower
  have hstrict := one_add_log_div_two_lt t ht
  norm_num [Nat.cast_mul] at hupper
  linarith

end Erdos1052ThreePrime

namespace Erdos1052SeedIndex

private theorem pow_two_factorization (s : ℕ) : (2 ^ s).factorization 2 = s := by
  rw [Nat.factorization_pow]
  simp [Nat.Prime.factorization_self Nat.prime_two]

/-- For an odd prime `p ∣ 2^(2^s) + 1`, `2^(s+1) = 2*2^s` divides `p - 1`. -/
private theorem pow_two_dvd_pred {s p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hd : p ∣ 2 ^ (2 ^ s) + 1) : 2 ^ (s + 1) ∣ p - 1 := by
  have h := (OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd
    hp hp2 hd).2.2.2.2
  simpa [pow_two_factorization, Nat.factorization_pow,
    Nat.Prime.factorization_self Nat.prime_two] using h

/-- Every seed prime has a distinct positive index in the progression
`1 + (2*2^s)*j`, and `2*(2^s)*(j p + 1) ≤ p`. -/
theorem seed_index_layer (S : Finset ℕ) (s : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1) :
    ∃ j : ℕ → ℕ, Set.InjOn j (S : Set ℕ) ∧
      ∀ p ∈ S, (2 * 2 ^ s) * (j p + 1) ≤ p := by
  let D := 2 ^ (s + 1)
  have hD : D = 2 * 2 ^ s := by simp [D, pow_succ']
  have hD0 : 0 < D := by simp [D]
  let j : ℕ → ℕ := fun p => (p - 1) / D - 1
  have hDvd : ∀ p ∈ S, D ∣ p - 1 := by
    intro p hp
    simpa [D] using pow_two_dvd_pred (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2
  have hpos : ∀ p ∈ S, 0 < p - 1 := by
    intro p hp
    have hp2le : 2 ≤ p := (hS p hp).1.two_le
    omega
  have hDle : ∀ p ∈ S, D ≤ p - 1 := by
    intro p hp
    exact Nat.le_of_dvd (hpos p hp) (hDvd p hp)
  have hdiv : ∀ p ∈ S, (p - 1) / D * D = p - 1 := by
    intro p hp
    exact Nat.div_mul_cancel (hDvd p hp)
  have hquot : ∀ p ∈ S, 1 ≤ (p - 1) / D := by
    intro p hp
    exact (Nat.le_div_iff_mul_le hD0).2 (by simpa using hDle p hp)
  have hj : ∀ p ∈ S, j p + 1 = (p - 1) / D := by
    intro p hp
    have hq := hquot p hp
    dsimp [j]
    omega
  refine ⟨j, ?_, ?_⟩
  · intro p hp q hq heq
    have hpge : 2 ≤ p := (hS p hp).1.two_le
    have hqge : 2 ≤ q := (hS q hq).1.two_le
    have hquot_eq : (p - 1) / D = (q - 1) / D := by
      rw [← hj p hp, ← hj q hq, heq]
    have hsub : p - 1 = q - 1 := by
      calc
        p - 1 = (p - 1) / D * D := (hdiv p hp).symm
        _ = (q - 1) / D * D := by rw [hquot_eq]
        _ = q - 1 := hdiv q hq
    omega
  · intro p hp
    have heq : D * (j p + 1) = p - 1 := by
      rw [hj p hp]
      simpa [Nat.mul_comm] using (hdiv p hp)
    rw [← hD, heq]
    omega

end Erdos1052SeedIndex

namespace Erdos1052SeedCard

private theorem pow_two_factorization (s : ℕ) : (2 ^ s).factorization 2 = s := by
  rw [Nat.factorization_pow]
  simp [Nat.Prime.factorization_self Nat.prime_two]

private theorem pow_two_dvd_pred {s p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2)
    (hd : p ∣ 2 ^ (2 ^ s) + 1) : 2 ^ (s + 1) ∣ p - 1 := by
  have h := (OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd
    hp hp2 hd).2.2.2.2
  simpa [pow_two_factorization, Nat.factorization_pow,
    Nat.Prime.factorization_self Nat.prime_two] using h

/-- The product of a finset of distinct primes dividing `N` itself divides `N`. -/
private theorem prod_primes_dvd (N : ℕ) (S : Finset ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ N) : (∏ p ∈ S, p) ∣ N := by
  classical
  revert hS
  induction S using Finset.induction_on with
  | empty =>
      intro hS
      simp
  | @insert a T haT ih =>
      intro hS
      rw [Finset.prod_insert haT]
      have haN : a ∣ N := (hS a (by simp)).2
      have hT : ∀ p ∈ T, p.Prime ∧ p ∣ N := fun p hp => hS p (by simp [hp])
      have hTN : (∏ p ∈ T, p) ∣ N := ih hT
      have hcop : a.Coprime (∏ p ∈ T, p) := by
        rw [Nat.coprime_prod_right_iff]
        intro p hp
        exact (Nat.coprime_primes (hS a (by simp)).1 (hT p hp).1).2 (by
          intro heq
          subst heq
          exact haT hp)
      exact hcop.mul_dvd_of_dvd_of_dvd haN hTN

/-- At most `2^s` distinct odd primes can divide `2^(2^s) + 1`. -/
theorem seed_card_le_pow_two (S : Finset ℕ) (s : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1) : S.card ≤ 2 ^ s := by
  let t := 2 ^ s
  let N := 2 ^ t + 1
  have ht0 : 0 < t := by simp [t]
  have hS' : ∀ p ∈ S, p.Prime ∧ p ∣ N := fun p hp =>
    ⟨(hS p hp).1, by simpa [N, t] using (hS p hp).2.2⟩
  have hprod_dvd : (∏ p ∈ S, p) ∣ N := prod_primes_dvd N S hS'
  have hN0 : 0 < N := by simp [N]
  have hprod_le : (∏ p ∈ S, p) ≤ N := Nat.le_of_dvd hN0 hprod_dvd
  have hD : 2 * t = 2 ^ (s + 1) := by simp [t, pow_succ']
  have hp_ge : ∀ p ∈ S, 2 * t + 1 ≤ p := by
    intro p hp
    have hdvd := pow_two_dvd_pred (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2
    have hpos : 0 < p - 1 := by
      have hp2le : 2 ≤ p := (hS p hp).1.two_le
      omega
    have hDle : 2 * t ≤ p - 1 := Nat.le_of_dvd hpos (by simpa [hD] using hdvd)
    omega
  have hpow_le_prod : (2 * t + 1) ^ S.card ≤ ∏ p ∈ S, p := by
    calc
      (2 * t + 1) ^ S.card = ∏ _p ∈ S, (2 * t + 1) := (Finset.prod_const (2 * t + 1)).symm
      _ ≤ ∏ p ∈ S, p := Finset.prod_le_prod' hp_ge
  have hmain : (2 * t + 1) ^ S.card ≤ N := hpow_le_prod.trans hprod_le
  by_contra hnot
  have hcard : t + 1 ≤ S.card := by omega
  have hmono : (2 * t + 1) ^ (t + 1) ≤ (2 * t + 1) ^ S.card :=
    Nat.pow_le_pow_right (by omega : 0 < 2 * t + 1) hcard
  have hleN : (2 * t + 1) ^ (t + 1) ≤ N := hmono.trans hmain
  have hbase : 3 ≤ 2 * t + 1 := by omega
  have h3pow : 3 ^ (t + 1) ≤ (2 * t + 1) ^ (t + 1) :=
    Nat.pow_le_pow_left hbase (t + 1)
  have h2le3 : 2 ^ t ≤ 3 ^ t := Nat.pow_le_pow_left (by norm_num : 2 ≤ 3) t
  have hbig : N < 3 ^ (t + 1) := by
    rw [show 3 ^ (t + 1) = 3 * 3 ^ t by rw [pow_succ']]
    have h2pos : 0 < 2 ^ t := Nat.pow_pos (by norm_num : 0 < 2)
    simp only [N]
    nlinarith
  omega

end Erdos1052SeedCard

namespace Erdos1052SeedLayerFinal

/-- A power-of-two-exponent seed layer cannot exceed the `93/500` abundance
    threshold, for any finset of its distinct odd prime divisors. -/
theorem power_of_two_seed_abundance_impossible (S : Finset ℕ) (s : ℕ)
    (hs : 4 ≤ s)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1)
    (habundance : (93 / 500 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹)) : False := by
  obtain ⟨j, hinj, hlower⟩ := Erdos1052SeedIndex.seed_index_layer S s hS
  have hcard : S.card ≤ 2 ^ s := Erdos1052SeedCard.seed_card_le_pow_two S s hS
  have ht' : 2 ^ 4 ≤ 2 ^ s := Nat.pow_le_pow_right (by decide : 0 < 2) hs
  norm_num at ht'
  exact Erdos1052ThreePrime.power_of_two_odd_part_excluded S (2 ^ s) j ht'
    hinj hcard hlower habundance

end Erdos1052SeedLayerFinal

namespace Erdos1052ComplementBound

/-- Pointwise: `X ≥ p` and `p ≥ 3` give `1 + 1/X ≤ 1 + 1/3`. -/
private theorem one_add_inv_le_four_thirds (p : ℕ) (X : ℝ)
    (hXpos : 0 < X) (hp3 : (3 : ℝ) ≤ p) (hXp : (p : ℝ) ≤ X) :
    1 + X⁻¹ ≤ (4 / 3 : ℝ) := by
  have h3X : (3 : ℝ) ≤ X := hp3.trans hXp
  have hinv := inv_anti₀ (by norm_num : (0 : ℝ) < 3) h3X
  norm_num at hinv ⊢
  linarith

/-- Pointwise variant with `p ≥ 5`: `1 + 1/X ≤ 1 + 1/5`. -/
private theorem one_add_inv_le_six_fifths (p : ℕ) (X : ℝ)
    (hXpos : 0 < X) (hp5 : (5 : ℝ) ≤ p) (hXp : (p : ℝ) ≤ X) :
    1 + X⁻¹ ≤ (6 / 5 : ℝ) := by
  have h5X : (5 : ℝ) ≤ X := hp5.trans hXp
  have hinv := inv_anti₀ (by norm_num : (0 : ℝ) < 5) h5X
  norm_num at hinv ⊢
  linarith

/-- At most two distinct odd primes contribute at most `8/5` to the
    unitary abundancy ratio. -/
theorem two_odd_primes_product_le (T : Finset ℕ) (X : ℕ → ℝ)
    (hcard : T.card ≤ 2)
    (hprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2)
    (hXge : ∀ p ∈ T, (p : ℝ) ≤ X p)
    (hXpos : ∀ p ∈ T, 0 < X p) :
    ∏ p ∈ T, (1 + (X p)⁻¹) ≤ 8 / 5 := by
  classical
  interval_cases hc : T.card
  · have hT : T = ∅ := Finset.card_eq_zero.mp hc
    simp [hT]
    norm_num
  · rcases Finset.card_eq_one.mp hc with ⟨a, rfl⟩
    simp only [Finset.prod_singleton]
    have ha : a.Prime ∧ a ≠ 2 := hprime a (by simp)
    have hage : (a : ℝ) ≤ X a := hXge a (by simp)
    have hapos : 0 < X a := hXpos a (by simp)
    have ha3n : 3 ≤ a := by
      have h2 := ha.1.two_le
      omega
    have ha3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3n
    have h := one_add_inv_le_four_thirds a (X a) hapos ha3 hage
    linarith
  · rcases Finset.card_eq_two.mp hc with ⟨a, b, hab, rfl⟩
    have ha : a.Prime ∧ a ≠ 2 := hprime a (by simp [hab])
    have hb : b.Prime ∧ b ≠ 2 := hprime b (by simp [hab])
    have hage : (a : ℝ) ≤ X a := hXge a (by simp [hab])
    have hbge : (b : ℝ) ≤ X b := hXge b (by simp [hab])
    have hapos : 0 < X a := hXpos a (by simp [hab])
    have hbpos : 0 < X b := hXpos b (by simp [hab])
    have ha3n : 3 ≤ a := by have := ha.1.two_le; omega
    have hb3n : 3 ≤ b := by have := hb.1.two_le; omega
    have ha3 : (3 : ℝ) ≤ a := by exact_mod_cast ha3n
    have hb3 : (3 : ℝ) ≤ b := by exact_mod_cast hb3n
    have hfa := one_add_inv_le_four_thirds a (X a) hapos ha3 hage
    have hfb := one_add_inv_le_four_thirds b (X b) hbpos hb3 hbge
    have hposfa : (1 : ℝ) ≤ 1 + (X a)⁻¹ := by have := inv_pos.mpr hapos; linarith
    have hposfb : (1 : ℝ) ≤ 1 + (X b)⁻¹ := by have := inv_pos.mpr hbpos; linarith
    have hlarge : (5 : ℕ) ≤ a ∨ 5 ≤ b := by
      by_contra h
      push_neg at h
      rcases ha.1.odd_of_ne_two ha.2 with ⟨ka, hka⟩
      rcases hb.1.odd_of_ne_two hb.2 with ⟨kb, hkb⟩
      omega
    rw [Finset.prod_insert (by simp [hab]), Finset.prod_singleton]
    rcases hlarge with hla | hlb
    · have ha5 : (5 : ℝ) ≤ a := by exact_mod_cast hla
      have hfa5 := one_add_inv_le_six_fifths a (X a) hapos ha5 hage
      nlinarith
    · have hb5 : (5 : ℝ) ≤ b := by exact_mod_cast hlb
      have hfb5 := one_add_inv_le_six_fifths b (X b) hbpos hb5 hbge
      nlinarith

/-- With one large prime (`X_q ≥ B`) and at most two others, the complement
    product is at most `(8/5)*(1 + 1/B)`: the paper's complement bound. -/
theorem three_odd_primes_complement_le (T : Finset ℕ) (X : ℕ → ℝ) (B : ℕ)
    (hcard : T.card ≤ 3)
    (hprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2)
    (hXge : ∀ p ∈ T, (p : ℝ) ≤ X p)
    (hXpos : ∀ p ∈ T, 0 < X p)
    (hlarge : ∃ q ∈ T, (B : ℝ) ≤ X q)
    (hB0 : 0 < B) :
    ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := by
  classical
  rcases hlarge with ⟨q, hqT, hqB⟩
  let T' := T.erase q
  have hT'card : T'.card ≤ 2 := by
    dsimp [T']
    rw [Finset.card_erase_of_mem hqT]
    omega
  have hpT' : ∀ p ∈ T', p.Prime ∧ p ≠ 2 := fun p hp =>
    hprime p (Finset.mem_of_mem_erase hp)
  have hgeT' : ∀ p ∈ T', (p : ℝ) ≤ X p := fun p hp =>
    hXge p (Finset.mem_of_mem_erase hp)
  have hposT' : ∀ p ∈ T', 0 < X p := fun p hp =>
    hXpos p (Finset.mem_of_mem_erase hp)
  have hprodT' : ∏ p ∈ T', (1 + (X p)⁻¹) ≤ 8 / 5 :=
    two_odd_primes_product_le T' X hT'card hpT' hgeT' hposT'
  have hfq : 1 + (X q)⁻¹ ≤ 1 + (B : ℝ)⁻¹ := by
    have hBpos : (0 : ℝ) < B := by exact_mod_cast hB0
    have hinv := inv_anti₀ hBpos hqB
    linarith
  have hfq1 : (1 : ℝ) ≤ 1 + (X q)⁻¹ := by
    have := inv_pos.mpr (hXpos q hqT)
    linarith
  have hprodT'1 : (1 : ℝ) ≤ ∏ p ∈ T', (1 + (X p)⁻¹) := by
    apply Finset.one_le_prod
    intro p hp
    have hx := hposT' p hp
    have := inv_pos.mpr hx
    linarith
  rw [← Finset.mul_prod_erase T (fun p => 1 + (X p)⁻¹) hqT]
  change (1 + (X q)⁻¹) * (∏ p ∈ T', (1 + (X p)⁻¹)) ≤
    (8 / 5) * (1 + (B : ℝ)⁻¹)
  nlinarith

end Erdos1052ComplementBound

namespace Erdos1052AbundanceCorrected

private theorem log_one_plus_x_gt : (93 / 500 : ℝ) < Real.log (1 + (27 / 128 - 1 / 40000 : ℝ)) := by
  have h := Real.le_log_one_add_of_nonneg (show (0 : ℝ) ≤ 27 / 128 - 1 / 40000 by norm_num)
  norm_num at h ⊢
  linarith

/-- Abundance with the corrected product lower bound `2 - 2^{-a}` (`a ≥ 16`)
and the paper's `(8/5)(1+1/B)` complement bound (`B ≥ 31`). -/
theorem seed_abundance_of_complement_corrected
    (S T : Finset ℕ) (X : ℕ → ℝ) (B a : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (ha : 16 ≤ a) (hB : 31 ≤ B)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤ ∏ p ∈ S ∪ T, (1 + (X p)⁻¹))
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹)) :
    (93 / 500 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹) := by
  have hXpS : ∀ p ∈ S, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inl hp))
  have hXpT : ∀ p ∈ T, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inr hp))
  have hSprod_pos : 0 < ∏ p ∈ S, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpS p hp
    positivity
  have hTprod_pos : 0 < ∏ p ∈ T, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpT p hp
    positivity
  have hbinv : (B : ℝ)⁻¹ ≤ (31 : ℝ)⁻¹ := by
    apply inv_anti₀ (by norm_num : (0 : ℝ) < 31)
    exact_mod_cast hB
  have hT' : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (256 / 155 : ℝ) := by
    calc
      ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := hT
      _ ≤ (8 / 5) * (1 + (31 : ℝ)⁻¹) := by nlinarith
      _ = 256 / 155 := by norm_num
  have hpow : (65536 : ℝ) ≤ (2 : ℝ) ^ a := by
    have hmono : (2 : ℝ) ^ 16 ≤ (2 : ℝ) ^ a := by
      exact pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (by exact_mod_cast ha)
    norm_num at hmono ⊢
    exact hmono
  have hinv2a : ((2 : ℝ) ^ a)⁻¹ ≤ (1 / 65536 : ℝ) := by
    have h := inv_anti₀ (by norm_num : (0 : ℝ) < 65536) hpow
    norm_num at h ⊢
    exact h
  rw [Finset.prod_union hdisj] at hprod
  have hA_lower : (155 / 256 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hdelta : (1 + (27 / 128 - 1 / 40000 : ℝ)) ≤
      (155 / 256 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) := by
    nlinarith
  have hA_ge : (1 + (27 / 128 - 1 / 40000 : ℝ)) ≤ ∏ p ∈ S, (1 + (X p)⁻¹) :=
    hdelta.trans hA_lower
  have hlogA : (93 / 500 : ℝ) < Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) := by
    have hmono := Real.log_le_log (by norm_num : (0 : ℝ) < 1 + (27 / 128 - 1 / 40000)) hA_ge
    linarith [log_one_plus_x_gt, hmono]
  have hlog_sum : Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
        apply Real.log_prod
        intro p hp
        have hx := hXpS p hp
        positivity
      _ ≤ ∑ p ∈ S, (X p)⁻¹ := by
        apply Finset.sum_le_sum
        intro p hp
        have hx := hXpS p hp
        have h := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (X p)⁻¹)
        linarith
  have hsumX : (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := lt_of_lt_of_le hlogA hlog_sum
  calc
    (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

/-- The exact odd-part product `2*2^a/(2^a+1)` dominates the corrected lower
    bound `2 - 2^{1-a}` used above. -/
theorem odd_product_lower_bound (a : ℕ) :
    (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤
      (2 * (2 : ℝ) ^ a) / ((2 : ℝ) ^ a + 1) := by
  have hx : (0 : ℝ) < (2 : ℝ) ^ a := by positivity
  have hden : (0 : ℝ) < (2 : ℝ) ^ a + 1 := by positivity
  have hrewrite : (2 * (2 : ℝ) ^ a) / ((2 : ℝ) ^ a + 1) =
      2 - 2 / ((2 : ℝ) ^ a + 1) := by
    field_simp
    ring
  rw [hrewrite]
  simp only [div_eq_mul_inv]
  have hle : (2 : ℝ) ^ a ≤ (2 : ℝ) ^ a + 1 := by linarith
  have hinv := inv_anti₀ hx hle
  nlinarith

end Erdos1052AbundanceCorrected

namespace Erdos1052V2Budget

/-- From the v2 budget, some complement prime has `X_q ≥ 31`. -/
theorem exists_large_X_of_v2_budget
    (S T : Finset ℕ) (f : ℕ → ℕ) (X : ℕ → ℕ) (a : ℕ)
    (hdisj : Disjoint S T)
    (hfS : ∀ p ∈ S, f p = 1)
    (hbudget : ∑ p ∈ S ∪ T, f p = a + 1)
    (hSsize : 5 * S.card < a + 1)
    (hTcard : T.card ≤ 3)
    (hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + X p)
    (ha : 16 ≤ a) :
    ∃ q ∈ T, 31 ≤ X q := by
  have hsumS : ∑ p ∈ S, f p = S.card := by
    calc
      ∑ p ∈ S, f p = ∑ _p ∈ S, 1 := by
        apply Finset.sum_congr rfl
        intro p hp
        rw [hfS p hp]
      _ = S.card := by simp
  rw [Finset.sum_union hdisj, hsumS] at hbudget
  have hsumT : ∑ p ∈ T, f p = a + 1 - S.card := by omega
  have hsumT_large : 13 < ∑ p ∈ T, f p := by omega
  have hex : ∃ q ∈ T, 5 ≤ f q := by
    by_contra h
    push_neg at h
    have hle : ∑ p ∈ T, f p ≤ T.card • 4 :=
      Finset.sum_le_card_nsmul T f 4 (fun p hp => by
        have hp4 := h p hp
        omega)
    have hle' : ∑ p ∈ T, f p ≤ T.card * 4 := by simpa [nsmul_eq_mul] using hle
    omega
  rcases hex with ⟨q, hqT, hfq⟩
  have hpow : 2 ^ 5 ≤ 2 ^ f q := Nat.pow_le_pow_right (by norm_num : 0 < 2) hfq
  norm_num at hpow
  have h32 : 32 ≤ 1 + X q := hpow.trans (hXf q hqT)
  exact ⟨q, hqT, by omega⟩

end Erdos1052V2Budget

namespace Erdos1052FromBudget

/-- Conditional contradiction using only arithmetic/budget-level hypotheses:
    the v2 budget forces the large complement prime, and the verified
    analytic chain closes the power-of-two odd-part seed layer. -/
theorem power_of_two_seed_contradiction_from_budget
    (S T : Finset ℕ) (s a : ℕ) (X f : ℕ → ℕ)
    (hs : 4 ≤ s) (ha : 16 ≤ a)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1)
    (hTcard : T.card ≤ 3)
    (hTprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hXgeS : ∀ p ∈ S, p ≤ X p)
    (hXgeT : ∀ p ∈ T, p ≤ X p)
    (hfS : ∀ p ∈ S, f p = 1)
    (hbudget : ∑ p ∈ S ∪ T, f p = a + 1)
    (hSsize : 5 * S.card < a + 1)
    (hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + X p)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤
      ∏ p ∈ S ∪ T, (1 + ((X p : ℝ))⁻¹)) : False := by
  let Y : ℕ → ℝ := fun p => (X p : ℝ)
  rcases Erdos1052V2Budget.exists_large_X_of_v2_budget
    S T f X a hdisj hfS hbudget hSsize hTcard hXf ha with ⟨q, hqT, hXq⟩
  have hlarge : ∃ q ∈ T, ((31 : ℕ) : ℝ) ≤ Y q := by
    refine ⟨q, hqT, ?_⟩
    dsimp [Y]
    exact_mod_cast hXq
  have hYpos : ∀ p ∈ S ∪ T, 0 < Y p := fun p hp => by
    dsimp [Y]
    exact_mod_cast hXpos p hp
  have hSpos : ∀ p ∈ S, (0 : ℝ) < p := fun p hp => by
    exact_mod_cast (hS p hp).1.pos
  have hYgeS : ∀ p ∈ S, (p : ℝ) ≤ Y p := fun p hp => by
    dsimp [Y]
    exact_mod_cast hXgeS p hp
  have hYgeT : ∀ p ∈ T, (p : ℝ) ≤ Y p := fun p hp => by
    dsimp [Y]
    exact_mod_cast hXgeT p hp
  have hT := Erdos1052ComplementBound.three_odd_primes_complement_le
    T Y 31 hTcard hTprime hYgeT
    (fun p hp => hYpos p (Finset.mem_union.mpr (Or.inr hp))) hlarge (by norm_num)
  have hab := Erdos1052AbundanceCorrected.seed_abundance_of_complement_corrected
    S T Y 31 a hdisj hYpos hSpos hYgeS ha (by norm_num) (by simpa [Y] using hprod) hT
  exact Erdos1052SeedLayerFinal.power_of_two_seed_abundance_impossible S s hs hS hab

end Erdos1052FromBudget

namespace Erdos1052GrowthRestriction

/-- `log a > 0.432*t - 1` from the `27/125` abundance lower bound. -/
theorem exponent_growth_restriction (S : Finset ℕ) (t a : ℕ) (j : ℕ → ℕ)
    (ht : 16 ≤ t)
    (hcard : S.card ≤ a)
    (hinj : Set.InjOn j (S : Set ℕ))
    (hlower : ∀ p ∈ S, (2 * t) * (j p + 1) ≤ p)
    (hab : (27 / 125 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹)) :
    (54 / 125 : ℝ) * (t : ℝ) - 1 < Real.log a := by
  have hDpos_nat : 0 < 2 * t := by omega
  have hupper := Erdos1052ThreePrime.reciprocal_sum_le_one_add_log_of_card
    S (2 * t) a j hDpos_nat hinj hcard hlower
  have hDpos : (0 : ℝ) < (2 * t : ℕ) := by exact_mod_cast hDpos_nat
  have hlt : (27 / 125 : ℝ) < (1 + Real.log a) / (2 * t : ℕ) := lt_of_lt_of_le hab hupper
  rw [lt_div_iff₀ hDpos] at hlt
  push_cast at hlt
  nlinarith

end Erdos1052GrowthRestriction

namespace Erdos1052SeedGeneral

/-- The 2-adic valuation of the exponent `2^s * m` is `s` for odd `m`. -/
theorem factorization_two_of_pow_mul_odd (s m : ℕ) (hm : Odd m) :
    (2 ^ s * m).factorization 2 = s := by
  rcases hm with ⟨k, hk⟩
  have hm0 : m ≠ 0 := by omega
  have hnot : ¬ 2 ∣ m := by
    intro hd
    rcases hd with ⟨c, hc⟩
    omega
  rw [Nat.factorization_mul (by positivity) hm0, Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd hnot]
  simp [Nat.factorization_pow, Nat.Prime.factorization_self Nat.prime_two]

/-- `2^(s+1) | p-1` for an odd prime divisor of `2^(2^s*m)+1` with `m` odd. -/
theorem pow_two_dvd_pred_general {s m p : ℕ} (hm : Odd m) (hp : p.Prime)
    (hp2 : p ≠ 2) (hd : p ∣ 2 ^ (2 ^ s * m) + 1) :
    2 ^ (s + 1) ∣ p - 1 := by
  have h := (OMA.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1.orderOf_two_mod_odd_prime_dvd
    hp hp2 hd).2.2.2.2
  simpa [factorization_two_of_pow_mul_odd s m hm] using h

/-- Injective progression indices for the seed layer of a general exponent. -/
theorem seed_index_layer_general (S : Finset ℕ) (s m : ℕ) (hm : Odd m)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s * m) + 1) :
    ∃ j : ℕ → ℕ, Set.InjOn j (S : Set ℕ) ∧
      ∀ p ∈ S, (2 * 2 ^ s) * (j p + 1) ≤ p := by
  let D := 2 ^ (s + 1)
  have hD : D = 2 * 2 ^ s := by simp [D, pow_succ']
  have hD0 : 0 < D := by simp [D]
  let j : ℕ → ℕ := fun p => (p - 1) / D - 1
  have hDvd : ∀ p ∈ S, D ∣ p - 1 := by
    intro p hp
    simpa [D] using pow_two_dvd_pred_general hm (hS p hp).1 (hS p hp).2.1 (hS p hp).2.2
  have hpos : ∀ p ∈ S, 0 < p - 1 := by
    intro p hp
    have hp2le : 2 ≤ p := (hS p hp).1.two_le
    omega
  have hDle : ∀ p ∈ S, D ≤ p - 1 := by
    intro p hp
    exact Nat.le_of_dvd (hpos p hp) (hDvd p hp)
  have hdiv : ∀ p ∈ S, (p - 1) / D * D = p - 1 := by
    intro p hp
    exact Nat.div_mul_cancel (hDvd p hp)
  have hquot : ∀ p ∈ S, 1 ≤ (p - 1) / D := by
    intro p hp
    exact (Nat.le_div_iff_mul_le hD0).2 (by simpa using hDle p hp)
  have hj : ∀ p ∈ S, j p + 1 = (p - 1) / D := by
    intro p hp
    have hq := hquot p hp
    dsimp [j]
    omega
  refine ⟨j, ?_, ?_⟩
  · intro p hp q hq heq
    have hpge : 2 ≤ p := (hS p hp).1.two_le
    have hqge : 2 ≤ q := (hS q hq).1.two_le
    have hquot_eq : (p - 1) / D = (q - 1) / D := by
      rw [← hj p hp, ← hj q hq, heq]
    have hsub : p - 1 = q - 1 := by
      calc
        p - 1 = (p - 1) / D * D := (hdiv p hp).symm
        _ = (q - 1) / D * D := by rw [hquot_eq]
        _ = q - 1 := hdiv q hq
    omega
  · intro p hp
    have heq : D * (j p + 1) = p - 1 := by
      rw [hj p hp]
      simpa [Nat.mul_comm] using (hdiv p hp)
    rw [← hD, heq]
    omega

end Erdos1052SeedGeneral

namespace Erdos1052SeedSize

private theorem prod_primes_dvd (N : ℕ) (S : Finset ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ N) : (∏ p ∈ S, p) ∣ N := by
  classical
  revert hS
  induction S using Finset.induction_on with
  | empty =>
      intro hS
      simp
  | @insert a T haT ih =>
      intro hS
      rw [Finset.prod_insert haT]
      have haN : a ∣ N := (hS a (by simp)).2
      have hT : ∀ p ∈ T, p.Prime ∧ p ∣ N := fun p hp => hS p (by simp [hp])
      have hTN : (∏ p ∈ T, p) ∣ N := ih hT
      have hcop : a.Coprime (∏ p ∈ T, p) := by
        rw [Nat.coprime_prod_right_iff]
        intro p hp
        exact (Nat.coprime_primes (hS a (by simp)).1 (hT p hp).1).2 (by
          intro heq
          subst heq
          exact haT hp)
      exact hcop.mul_dvd_of_dvd_of_dvd haN hTN

/-- `2^(s+1) | p-1` with `s >= 4` and `p >= 2` forces `p >= 33`. -/
theorem prime_ge_33_of_pow_dvd_pred {s p : ℕ} (hs : 4 ≤ s) (hp : 2 ≤ p)
    (h : 2 ^ (s + 1) ∣ p - 1) : 33 ≤ p := by
  have hpos : 0 < p - 1 := by omega
  have hle : 2 ^ (s + 1) ≤ p - 1 := Nat.le_of_dvd hpos h
  have h32 : 2 ^ 5 ≤ 2 ^ (s + 1) := Nat.pow_le_pow_right (by norm_num : 0 < 2) (by omega)
  norm_num at h32
  omega

/-- `5|S| < a+1` for a set of distinct primes dividing `2^a+1`, all at least 33. -/
theorem seed_card_bound (S : Finset ℕ) (a : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ 2 ^ a + 1)
    (hlarge : ∀ p ∈ S, 33 ≤ p) (ha : 1 ≤ a) :
    5 * S.card < a + 1 := by
  have hprod_dvd : (∏ p ∈ S, p) ∣ 2 ^ a + 1 := prod_primes_dvd (2 ^ a + 1) S hS
  have hNpos : 0 < 2 ^ a + 1 := by positivity
  have hprod_le : (∏ p ∈ S, p) ≤ 2 ^ a + 1 := Nat.le_of_dvd hNpos hprod_dvd
  have h33pow : (33 : ℕ) ^ S.card ≤ ∏ p ∈ S, p := by
    calc
      (33 : ℕ) ^ S.card = ∏ _p ∈ S, 33 := (Finset.prod_const (33 : ℕ)).symm
      _ ≤ ∏ p ∈ S, p := Finset.prod_le_prod' hlarge
  have h32pow : (32 : ℕ) ^ S.card ≤ (33 : ℕ) ^ S.card :=
    Nat.pow_le_pow_left (by norm_num : (32 : ℕ) ≤ 33) S.card
  have h2pow : 2 ^ (5 * S.card) ≤ ∏ p ∈ S, p := by
    calc
      2 ^ (5 * S.card) = (32 : ℕ) ^ S.card := by
        rw [show (32 : ℕ) = 2 ^ 5 by norm_num, ← pow_mul]
      _ ≤ (33 : ℕ) ^ S.card := h32pow
      _ ≤ ∏ p ∈ S, p := h33pow
  have hlt : 2 ^ a + 1 < 2 ^ (a + 1) := by
    rw [pow_succ']
    have hpowgt1 : 1 < 2 ^ a := by
      have hmono := Nat.pow_le_pow_right (by norm_num : 0 < 2) ha
      norm_num at hmono
      omega
    nlinarith
  have h2pow_lt : 2 ^ (5 * S.card) < 2 ^ (a + 1) :=
    (h2pow.trans hprod_le).trans_lt hlt
  exact (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h2pow_lt

end Erdos1052SeedSize

namespace Erdos1052Abundance216

private theorem log_bound : (27 / 125 : ℝ) <
    Real.log (1 + (1019 / 4096 - 1 / 1000000 : ℝ)) := by
  have h := Real.le_log_one_add_of_nonneg
    (show (0 : ℝ) ≤ 1019 / 4096 - 1 / 1000000 by norm_num)
  have hratio : (27 / 125 : ℝ) <
      2 * (1019 / 4096 - 1 / 1000000) / ((1019 / 4096 - 1 / 1000000) + 2) := by
    norm_num
  linarith

/-- `27/125 < sum_{p in S} 1/p` with the corrected product and the `1023`
    complement bound. -/
theorem seed_abundance_216 (S T : Finset ℕ) (X : ℕ → ℝ) (B a : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (ha : 48 ≤ a) (hB : 1023 ≤ B)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤ ∏ p ∈ S ∪ T, (1 + (X p)⁻¹))
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹)) :
    (27 / 125 : ℝ) < ∑ p ∈ S, ((p : ℝ)⁻¹) := by
  have hXpS : ∀ p ∈ S, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inl hp))
  have hXpT : ∀ p ∈ T, 0 < X p := fun p hp => hXpos p (Finset.mem_union.mpr (Or.inr hp))
  have hSprod_pos : 0 < ∏ p ∈ S, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpS p hp
    positivity
  have hTprod_pos : 0 < ∏ p ∈ T, (1 + (X p)⁻¹) := by
    apply Finset.prod_pos
    intro p hp
    have hx := hXpT p hp
    positivity
  have hbinv : (B : ℝ)⁻¹ ≤ (1023 : ℝ)⁻¹ := by
    apply inv_anti₀ (by norm_num : (0 : ℝ) < 1023)
    exact_mod_cast hB
  have hT' : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8192 / 5115 : ℝ) := by
    calc
      ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := hT
      _ ≤ (8 / 5) * (1 + (1023 : ℝ)⁻¹) := by nlinarith
      _ = 8192 / 5115 := by norm_num
  have hpow : (2 : ℝ) ^ 48 ≤ (2 : ℝ) ^ a := by
    exact pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (by exact_mod_cast ha)
  have hinv2a : ((2 : ℝ) ^ a)⁻¹ ≤ (1 / (2 : ℝ) ^ 48 : ℝ) := by
    have h := inv_anti₀ (by positivity : (0 : ℝ) < (2 : ℝ) ^ 48) hpow
    simpa using h
  rw [Finset.prod_union hdisj] at hprod
  have hA_lower : (5115 / 8192 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hdelta : (1 + (1019 / 4096 - 1 / 1000000 : ℝ)) ≤
      (5115 / 8192 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) := by
    nlinarith
  have hA_ge : (1 + (1019 / 4096 - 1 / 1000000 : ℝ)) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := hdelta.trans hA_lower
  have hlogA : (27 / 125 : ℝ) < Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) := by
    have hmono := Real.log_le_log
      (by norm_num : (0 : ℝ) < 1 + (1019 / 4096 - 1 / 1000000)) hA_ge
    linarith [log_bound, hmono]
  have hlog_sum : Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
        apply Real.log_prod
        intro p hp
        have hx := hXpS p hp
        positivity
      _ ≤ ∑ p ∈ S, (X p)⁻¹ := by
        apply Finset.sum_le_sum
        intro p hp
        have hx := hXpS p hp
        have h := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (X p)⁻¹)
        linarith
  have hsumX : (27 / 125 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := lt_of_lt_of_le hlogA hlog_sum
  calc
    (27 / 125 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

end Erdos1052Abundance216

namespace Erdos1052GrowthChain

/-- The paper's growth restriction `log a > 0.432 t - 1` for every `16 | a`
    exponent class (`a >= 48`) in the exact-three branch, chained from the
    verified index layer, seed-size bound, 0.216 abundance bound and harmonic
    upper bound. -/
theorem growth_chain (S T : Finset ℕ) (s m a B : ℕ) (X : ℕ → ℝ) (j : ℕ → ℕ)
    (hs : 4 ≤ s) (hm : Odd m) (ha_eq : a = 2 ^ s * m) (ha48 : 48 ≤ a)
    (hB : 1023 ≤ B)
    (hSprime : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ a + 1)
    (hlarge : ∀ p ∈ S, 33 ≤ p)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hXge : ∀ p ∈ S ∪ T, (p : ℝ) ≤ X p)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤
      ∏ p ∈ S ∪ T, (1 + (X p)⁻¹))
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹)) :
    (54 / 125 : ℝ) * ((2 ^ s : ℕ) : ℝ) - 1 < Real.log a := by
  have ht : 16 ≤ 2 ^ s := by
    have hm16 : 2 ^ 4 ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num : 0 < 2) hs
    norm_num at hm16 ⊢
    exact hm16
  have hSsize : 5 * S.card < a + 1 := by
    apply Erdos1052SeedSize.seed_card_bound S a
    · intro p hp
      exact ⟨(hSprime p hp).1, (hSprime p hp).2.2⟩
    · exact hlarge
    · omega
  have hcard : S.card ≤ a := by omega
  obtain ⟨j', hinj, hlower⟩ := Erdos1052SeedGeneral.seed_index_layer_general S s m hm
    (fun p hp => ⟨(hSprime p hp).1, (hSprime p hp).2.1, by
      rw [← ha_eq]
      exact (hSprime p hp).2.2⟩)
  have hSpos : ∀ p ∈ S, (0 : ℝ) < p := fun p hp => by
    exact_mod_cast (hSprime p hp).1.pos
  have hXgeS : ∀ p ∈ S, (p : ℝ) ≤ X p := fun p hp =>
    hXge p (Finset.mem_union.mpr (Or.inl hp))
  have hab := Erdos1052Abundance216.seed_abundance_216
    S T X B a hdisj hXpos hSpos hXgeS ha48 hB hprod hT
  exact Erdos1052GrowthRestriction.exponent_growth_restriction
    S (2 ^ s) a j' ht hcard hinj hlower hab

end Erdos1052GrowthChain

namespace OMA.BoundedPrimeComponents

theorem upn1052_sum_all (n : ℕ) (hn : 0 < n) :
    ∑ d ∈ n.divisors.filter (fun d => d.Coprime (n / d)), d
      = (∑ i ∈ Erdos1052.properUnitaryDivisors n, i) + n := by
  have hset : n.divisors.filter (fun d => d.Coprime (n / d))
      = insert n (Erdos1052.properUnitaryDivisors n) := by
    ext d
    simp only [Finset.mem_filter, Nat.mem_divisors, Finset.mem_insert,
      Erdos1052.properUnitaryDivisors, Finset.mem_Ico]
    constructor
    · rintro ⟨⟨hd, -⟩, hc⟩
      rcases (Nat.le_of_dvd hn hd).lt_or_eq with h | h
      · right; exact ⟨⟨Nat.pos_of_dvd_of_pos hd hn, h⟩, hd, hc⟩
      · left; exact h
    · rintro (rfl | ⟨⟨_, _⟩, hd, hc⟩)
      · refine ⟨⟨dvd_rfl, hn.ne'⟩, ?_⟩
        rw [Nat.div_self hn]; exact Nat.coprime_one_right _
      · exact ⟨⟨hd, hn.ne'⟩, hc⟩
  rw [hset, Finset.sum_insert, add_comm]
  simp [Erdos1052.properUnitaryDivisors]

theorem upn1052_prod_ne_zero (n : ℕ) (T : Finset ℕ) (hT : T ⊆ n.primeFactors) :
    (∏ p ∈ T, p ^ n.factorization p) ≠ 0 :=
  Finset.prod_ne_zero_iff.2 fun _ hp =>
    pow_ne_zero _ (Nat.mem_primeFactors.1 (hT hp)).1.ne_zero

theorem upn1052_sub_mem (n : ℕ) (hn : 0 < n) (T : Finset ℕ) (hT : T ⊆ n.primeFactors) :
    (∏ p ∈ T, p ^ n.factorization p) ∈ n.divisors.filter (fun d => d.Coprime (n / d)) := by
  have hn' : (∏ p ∈ n.primeFactors \ T, p ^ n.factorization p)
      * (∏ p ∈ T, p ^ n.factorization p) = n := by
    rw [Finset.prod_sdiff hT]
    exact (Nat.prod_primeFactors_pow_factorization hn.ne').symm
  have hd0 : 0 < ∏ p ∈ T, p ^ n.factorization p :=
    Nat.pos_of_ne_zero (upn1052_prod_ne_zero n T hT)
  have hdiv : n / (∏ p ∈ T, p ^ n.factorization p)
      = ∏ p ∈ n.primeFactors \ T, p ^ n.factorization p := by
    exact Nat.div_eq_of_eq_mul_left hd0 hn'.symm
  simp only [Finset.mem_filter, Nat.mem_divisors]
  refine ⟨⟨Dvd.intro_left _ hn', hn.ne'⟩, ?_⟩
  rw [hdiv]
  apply Nat.Coprime.prod_left
  intro p hp
  apply Nat.Coprime.prod_right
  intro q hq
  rw [Finset.mem_sdiff] at hq
  have hpP := (Nat.mem_primeFactors.1 (hT hp)).1
  have hqP := (Nat.mem_primeFactors.1 hq.1).1
  apply Nat.Coprime.pow
  rw [Nat.coprime_primes hpP hqP]
  rintro rfl
  exact hq.2 hp

theorem upn1052_fact_ne (n p : ℕ) (hp : p ∈ n.primeFactors) : n.factorization p ≠ 0 := by
  have h := Nat.mem_primeFactors.1 hp
  exact (Nat.Prime.factorization_pos_of_dvd h.1 h.2.2 h.2.1).ne'

theorem upn1052_pf_prod (n : ℕ) (T : Finset ℕ) (hT : T ⊆ n.primeFactors) :
    (∏ p ∈ T, p ^ n.factorization p).primeFactors = T := by
  ext p
  rw [Nat.mem_primeFactors]
  constructor
  · rintro ⟨hp, hdvd, -⟩
    obtain ⟨q, hq, hpq⟩ := (Prime.dvd_finsetProd_iff hp.prime _).1 hdvd
    have hqP := (Nat.mem_primeFactors.1 (hT hq)).1
    rw [(Nat.prime_dvd_prime_iff_eq hp hqP).1 (hp.dvd_of_dvd_pow hpq)]
    exact hq
  · intro hp
    have hpP := Nat.mem_primeFactors.1 (hT hp)
    refine ⟨hpP.1, ?_, upn1052_prod_ne_zero n T hT⟩
    exact dvd_trans (dvd_pow_self p (upn1052_fact_ne n p (hT hp)))
      (Finset.dvd_prod_of_mem _ hp)

theorem upn1052_right_inv (n : ℕ) (hn : 0 < n) (d : ℕ)
    (hd : d ∈ n.divisors.filter (fun d => d.Coprime (n / d))) :
    ∏ p ∈ d.primeFactors, p ^ n.factorization p = d := by
  simp only [Finset.mem_filter, Nat.mem_divisors] at hd
  obtain ⟨⟨hd, -⟩, hc⟩ := hd
  have hd0 : d ≠ 0 := ne_zero_of_dvd_ne_zero hn.ne' hd
  have hq0 : n / d ≠ 0 := (Nat.div_pos (Nat.le_of_dvd hn hd) (Nat.pos_of_ne_zero hd0)).ne'
  conv_rhs => rw [Nat.prod_primeFactors_pow_factorization hd0]
  apply Finset.prod_congr rfl
  intro p hp
  have hp' := Nat.mem_primeFactors.1 hp
  have hnd : n = d * (n / d) := (Nat.mul_div_cancel' hd).symm
  have hz : (n / d).factorization p = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro h
    have := Nat.dvd_gcd hp'.2.1 h
    rw [Nat.Coprime.gcd_eq_one hc] at this
    exact hp'.1.not_dvd_one this
  have h2 : n.factorization p = d.factorization p := by
    conv_lhs => rw [hnd]
    rw [Nat.factorization_mul hd0 hq0, Finsupp.add_apply, hz, add_zero]
  rw [h2]

theorem upn1052_sum_eq_prod (n : ℕ) (hn : 0 < n) :
    ∑ d ∈ n.divisors.filter (fun d => d.Coprime (n / d)), d
      = ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) := by
  rw [Finset.prod_one_add]
  symm
  apply Finset.sum_nbij' (fun T => ∏ p ∈ T, p ^ n.factorization p) (fun d => d.primeFactors)
  · intro T hT
    rw [Finset.mem_powerset] at hT
    exact upn1052_sub_mem n hn T hT
  · intro d hd
    simp only [Finset.mem_filter, Nat.mem_divisors] at hd
    rw [Finset.mem_powerset]
    exact Nat.primeFactors_mono hd.1.1 hn.ne'
  · intro T hT
    rw [Finset.mem_powerset] at hT
    exact upn1052_pf_prod n T hT
  · intro d hd
    exact upn1052_right_inv n hn d hd
  · intro T _
    rfl

theorem upn1052_formula (n : ℕ) (h : Erdos1052.IsUnitaryPerfect n) :
    ∏ p ∈ n.primeFactors, (1 + p ^ n.factorization p) = 2 * n := by
  rw [← upn1052_sum_eq_prod n h.2, upn1052_sum_all n h.2, h.1]
  ring

/-- If each factor is at least m + 1, the product of the successors differs
from the product of the factors by a controlled multiplicative amount. -/
private theorem tail_product (T : Finset ℕ) (x : ℕ → ℕ) (m : ℕ)
    (least : ∀ i ∈ T, m + 1 ≤ x i) :
    (m + 1) * (∏ i ∈ T, (x i + 1)) ≤ (m + 2 ^ T.card) * (∏ i ∈ T, x i) := by
  induction T using Finset.induction_on with
  | empty => simp
  | @insert i T hi ih =>
    have h := ih fun j hj => least j (Finset.mem_insert_of_mem hj)
    have hm := Nat.le_mul_of_pos_right m (by positivity : 0 < 2 ^ T.card)
    have hx := Nat.mul_le_mul_left (2 ^ T.card) (least i (Finset.mem_insert_self ..))
    have step : (m + 2 ^ T.card) * (x i + 1) ≤ (m + 2 ^ (T.card + 1)) * x i := by
      rw [pow_succ]
      nlinarith only [hm, hx]
    rw [Finset.prod_insert hi, Finset.prod_insert hi, Finset.card_insert_of_notMem hi]
    calc
      _ = ((m + 1) * ∏ j ∈ T, (x j + 1)) * (x i + 1) := by ring
      _ ≤ ((m + 2 ^ T.card) * ∏ j ∈ T, x j) * (x i + 1) := Nat.mul_le_mul_right _ h
      _ = ((m + 2 ^ T.card) * (x i + 1)) * ∏ j ∈ T, x j := by ring
      _ ≤ _ := by simpa only [Nat.mul_assoc] using Nat.mul_le_mul_right (∏ j ∈ T, x j) step

/-- After removing a smallest component q, the new numerator is a * (q + 1).
Scaling both numerators by C makes the new one at most the square of the old one. -/
private theorem product_bound (T : Finset ℕ) (x : ℕ → ℕ) (a b C : ℕ)
    (ha : 0 < a) (hc : 2 ^ T.card ≤ C) (pos : ∀ i ∈ T, 0 < x i)
    (balance : a * (∏ i ∈ T, (x i + 1)) = b * (∏ i ∈ T, x i)) :
    b * (∏ i ∈ T, x i) * C ≤ (a * C) ^ (2 ^ T.card) := by
  induction T using Finset.strongInductionOn generalizing a b with
  | _ T ih =>
    rcases T.eq_empty_or_nonempty with rfl | hT
    · simp_all
    obtain ⟨s, hs, least⟩ := T.exists_min_image x hT
    obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (pos s hs).ne'
    let P := ∏ i ∈ T, x i
    let Q := ∏ i ∈ T, (x i + 1)
    change a * Q = b * P at balance
    have gap : a < b := by
      have h := Nat.mul_lt_mul_of_pos_left
        (Finset.prod_lt_prod_of_nonempty pos (fun i _ => Nat.lt_succ_self (x i)) hT) ha
      change a * P < a * Q at h
      rw [balance] at h
      exact lt_of_not_ge fun hba => (not_lt_of_ge (Nat.mul_le_mul_right P hba)) h
    have tail : (m + 1) * Q ≤ (m + 2 ^ T.card) * P :=
      tail_product T x m fun i hi => by simpa only [hm] using least i hi
    have ratio : (m + 1) * b ≤ a * (m + 2 ^ T.card) :=
      (Nat.mul_le_mul_right_iff (Finset.prod_pos pos)).mp (calc
        ((m + 1) * b) * P = (m + 1) * (b * P) := by ring
        _ = a * ((m + 1) * Q) := by rw [← balance]; ring
        _ ≤ a * ((m + 2 ^ T.card) * P) := Nat.mul_le_mul_left _ tail
        _ = _ := by ring)
    have small : x s + 1 ≤ a * C := by
      have h := Nat.mul_le_mul_left (m + 1) (show a + 1 ≤ b from gap)
      rw [hm]
      exact (show m + 1 + 1 ≤ a * 2 ^ T.card by nlinarith only [ratio, h, ha]).trans
        (Nat.mul_le_mul_left _ hc)
    have split : (a * (x s + 1)) * (∏ j ∈ T.erase s, (x j + 1)) =
        (b * x s) * (∏ j ∈ T.erase s, x j) := by
      rw [Nat.mul_assoc, Nat.mul_assoc, Finset.mul_prod_erase T (fun j => x j + 1) hs,
        Finset.mul_prod_erase T x hs]
      exact balance
    have rem := ih (T.erase s) (Finset.erase_ssubset hs) (a * (x s + 1)) (b * x s)
      (by positivity) ((Nat.pow_le_pow_right (by decide) (Finset.card_le_card (Finset.erase_subset s T))).trans hc)
      (fun j hj => pos j (Finset.mem_of_mem_erase hj)) split
    have square : a * (x s + 1) * C ≤ (a * C) ^ 2 := by
      simpa only [pow_two, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using
        Nat.mul_le_mul_left (a * C) small
    calc
      _ = (b * x s) * (∏ j ∈ T.erase s, x j) * C := by
        rw [Nat.mul_assoc b (x s), Finset.mul_prod_erase T x hs]
      _ ≤ _ := rem
      _ ≤ ((a * C) ^ 2) ^ (2 ^ (T.erase s).card) := Nat.pow_le_pow_left square _
      _ = _ := by rw [← pow_mul, ← Finset.card_erase_add_one hs, pow_succ' 2]

theorem valuation_bound (K n : ℕ) (h : Erdos1052.IsUnitaryPerfect n)
    (card : n.primeFactors.card ≤ K) : padicValNat 2 n ≤ (2 ^ K) ^ (2 ^ K) := by
  let x (p : ℕ) := p ^ n.factorization p
  have pos (p : ℕ) (hp : p ∈ n.primeFactors) : 0 < x p :=
    pow_pos (Nat.prime_of_mem_primeFactors hp).pos _
  have form := upn1052_formula n h
  have hc := Nat.pow_le_pow_right (by decide : 0 < 2) card
  have eqn : 1 * (∏ p ∈ n.primeFactors, (x p + 1)) = 2 * (∏ p ∈ n.primeFactors, x p) := by
    simpa only [one_mul, x, Nat.add_comm _ 1, ← Nat.prod_primeFactors_pow_factorization h.2.ne'] using form
  have bound := product_bound n.primeFactors x 1 2 (2 ^ K) (by decide) hc pos eqn
  rw [one_mul, ← Nat.prod_primeFactors_pow_factorization h.2.ne'] at bound
  calc
    padicValNat 2 n ≤ n := Nat.padicValNat_le_self n
    _ ≤ 2 * n * 2 ^ K := by
      have := Nat.le_mul_of_pos_right (2 * n) (by positivity : 0 < 2 ^ K)
      omega
    _ ≤ _ := bound.trans (Nat.pow_le_pow_right (by positivity) hc)

end OMA.BoundedPrimeComponents

namespace Erdos1052Abundance

/-- The unitary abundancy identity in rational form. -/
theorem unitary_reciprocal_product (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n) :
    ∏ p ∈ n.primeFactors, (1 + (((p ^ n.factorization p : ℕ) : ℚ))⁻¹) = 2 := by
  let X : ℕ → ℚ := fun p => (p ^ n.factorization p : ℕ)
  have hn0 : n ≠ 0 := hn.2.ne'
  have hprod_nat : n = ∏ p ∈ n.primeFactors, p ^ n.factorization p :=
    Nat.prod_primeFactors_pow_factorization hn0
  have hXne : ∀ p ∈ n.primeFactors, X p ≠ 0 := by
    intro p hp
    have hpp : 0 < p := (Nat.prime_of_mem_primeFactors hp).pos
    simp [X, hpp.ne']
  have hform : ∏ p ∈ n.primeFactors, (1 + X p) = (2 * n : ℚ) := by
    have h := OMA.BoundedPrimeComponents.upn1052_formula n hn
    simpa [X] using (show
      (∏ p ∈ n.primeFactors, (1 + ((p ^ n.factorization p : ℕ) : ℚ))) = (2 * n : ℚ) from by
        exact_mod_cast h)
  have hprod : (∏ p ∈ n.primeFactors, X p) = (n : ℚ) := by
    calc
      ∏ p ∈ n.primeFactors, X p =
          ((∏ p ∈ n.primeFactors, p ^ n.factorization p : ℕ) : ℚ) := by
        simp only [X]
        exact (Nat.cast_prod (fun p => p ^ n.factorization p) n.primeFactors).symm
      _ = (n : ℚ) := by rw [← hprod_nat]
  calc
    ∏ p ∈ n.primeFactors, (1 + (X p)⁻¹) =
        ∏ p ∈ n.primeFactors, ((1 + X p) / X p) := by
      apply Finset.prod_congr rfl
      intro p hp
      have hx := hXne p hp
      field_simp
      ring
    _ = (∏ p ∈ n.primeFactors, (1 + X p)) / (∏ p ∈ n.primeFactors, X p) := by
      exact Finset.prod_div_distrib (fun p => 1 + X p) X
    _ = 2 := by
      rw [hform, hprod]
      have hnq : (n : ℚ) ≠ 0 := by exact_mod_cast hn0
      field_simp


/-- `log 2 ≤ sum 1/p` over the distinct primes of a unitary perfect number:
    the first consequence of the reciprocal product identity. -/
theorem unitary_reciprocal_sum_ge_log_two (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n) :
    Real.log 2 ≤ ∑ p ∈ n.primeFactors, ((p : ℝ)⁻¹) := by
  let X : ℕ → ℚ := fun p => (p ^ n.factorization p : ℕ)
  have hQ : ∏ p ∈ n.primeFactors, (1 + (X p)⁻¹) = 2 := by
    simpa [X] using Erdos1052Abundance.unitary_reciprocal_product n hn
  have hR : ∏ p ∈ n.primeFactors, (1 + (((X p : ℚ) : ℝ))⁻¹) = (2 : ℝ) := by
    have hc := congrArg (fun q : ℚ => (q : ℝ)) hQ
    push_cast at hc
    simpa using hc
  have hXpos : ∀ p ∈ n.primeFactors, (0 : ℝ) < ((X p : ℚ) : ℝ) := by
    intro p hp
    have hppR : (0 : ℝ) < p := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).pos
    simpa [X] using pow_pos hppR (n.factorization p)
  have hlog : Real.log 2 = ∑ p ∈ n.primeFactors, Real.log (1 + (((X p : ℚ) : ℝ))⁻¹) := by
    rw [← hR]
    apply Real.log_prod
    intro p hp
    have hx := hXpos p hp
    positivity
  calc
    Real.log 2 = ∑ p ∈ n.primeFactors, Real.log (1 + (((X p : ℚ) : ℝ))⁻¹) := hlog
    _ ≤ ∑ p ∈ n.primeFactors, (((X p : ℚ) : ℝ))⁻¹ := by
      apply Finset.sum_le_sum
      intro p hp
      have hx := hXpos p hp
      have h := Real.log_le_sub_one_of_pos (by positivity : (0 : ℝ) < 1 + (((X p : ℚ) : ℝ))⁻¹)
      linarith
    _ ≤ ∑ p ∈ n.primeFactors, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      have hpp : 0 < p := (Nat.prime_of_mem_primeFactors hp).pos
      have he : 1 ≤ n.factorization p :=
        Nat.Prime.factorization_pos_of_dvd (Nat.prime_of_mem_primeFactors hp) hn.2.ne'
          (Nat.mem_primeFactors.mp hp).2.1
      have hle : p ≤ p ^ n.factorization p := by
        simpa using (Nat.pow_le_pow_right hpp he)
      have hxcast : (((X p : ℚ) : ℝ)) = (p ^ n.factorization p : ℝ) := by simp [X]
      rw [hxcast]
      exact inv_anti₀ (by exact_mod_cast hpp) (by exact_mod_cast hle)

/-- Exact reciprocal product over the odd primes of a unitary perfect number
    (the seed/complement part of the paper's balance equation). -/
theorem unitary_odd_reciprocal_product (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    (ha : 1 ≤ n.factorization 2) :
    ∏ p ∈ n.primeFactors.erase 2, (1 + (((p ^ n.factorization p : ℕ) : ℚ))⁻¹)
      = (2 * (2 ^ n.factorization 2 : ℚ)) / ((2 ^ n.factorization 2 : ℚ) + 1) := by
  let X : ℕ → ℚ := fun p => (p ^ n.factorization p : ℕ)
  have hn0 : n ≠ 0 := hn.2.ne'
  have h2dvd : 2 ^ 1 ∣ n :=
    (Nat.Prime.pow_dvd_iff_le_factorization Nat.prime_two hn0).mpr ha
  have h2mem : 2 ∈ n.primeFactors := by
    rw [Nat.mem_primeFactors]
    exact ⟨Nat.prime_two, by simpa using h2dvd, hn0⟩
  have hfull : (1 + (X 2)⁻¹) *
      (∏ p ∈ n.primeFactors.erase 2, (1 + (X p)⁻¹)) = 2 := by
    rw [Finset.mul_prod_erase n.primeFactors (fun p => 1 + (X p)⁻¹) h2mem]
    simpa [X] using Erdos1052Abundance.unitary_reciprocal_product n hn
  have hX2 : X 2 = (2 ^ n.factorization 2 : ℚ) := by simp [X]
  rw [hX2] at hfull
  have hden : (1 + ((2 ^ n.factorization 2 : ℚ))⁻¹) ≠ 0 := by positivity
  calc
    ∏ p ∈ n.primeFactors.erase 2, (1 + (X p)⁻¹) =
        2 / (1 + ((2 ^ n.factorization 2 : ℚ))⁻¹) := by
      apply (eq_div_iff hden).2
      rw [mul_comm]
      exact hfull
    _ = (2 * (2 ^ n.factorization 2 : ℚ)) /
        ((2 ^ n.factorization 2 : ℚ) + 1) := by
      have hx : (2 ^ n.factorization 2 : ℚ) ≠ 0 := by positivity
      field_simp

end Erdos1052Abundance

namespace Erdos1052BudgetIdentity

/-- `padicValNat 2` of a product of positive integers is the sum of the
    valuations. -/
theorem padicValNat_two_prod_of_pos (s : Finset ℕ) (g : ℕ → ℕ)
    (hpos : ∀ p ∈ s, 0 < g p) :
    padicValNat 2 (∏ p ∈ s, g p) = ∑ p ∈ s, padicValNat 2 (g p) := by
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  classical
  revert hpos
  induction s using Finset.induction_on with
  | empty =>
      intro hpos
      simp
  | @insert a T haT ih =>
      intro hpos
      rw [Finset.prod_insert haT, Finset.sum_insert haT]
      have hga : g a ≠ 0 := (hpos a (by simp)).ne'
      have hprod : (∏ p ∈ T, g p) ≠ 0 := by
        apply Finset.prod_ne_zero_iff.mpr
        intro p hp
        exact (hpos p (by simp [hp])).ne'
      rw [padicValNat.mul hga hprod]
      congr 1
      apply ih
      intro p hp
      exact hpos p (by simp [hp])

/-- `1 + 2^e` is odd when `e >= 1`, hence has 2-adic valuation zero. -/
theorem padicValNat_two_one_add_two_pow_eq_zero {e : ℕ} (he : 1 ≤ e) :
    padicValNat 2 (1 + 2 ^ e) = 0 := by
  apply padicValNat.eq_zero_of_not_dvd
  have h2pow : 2 ∣ 2 ^ e := dvd_pow_self 2 (by omega)
  intro hdiv
  have := (Nat.dvd_add_left h2pow).mp hdiv
  norm_num at this

/-- The v2 budget identity for a unitary perfect number. -/
theorem unitary_v2_budget (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    (ha1 : 1 ≤ padicValNat 2 n) :
    ∑ p ∈ n.primeFactors.erase 2, padicValNat 2 (1 + p ^ n.factorization p) =
      padicValNat 2 n + 1 := by
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hn0 : n ≠ 0 := hn.2.ne'
  have h2dvd : 2 ∣ n := dvd_of_one_le_padicValNat ha1
  have h2mem : 2 ∈ n.primeFactors := Nat.mem_primeFactors.mpr ⟨Nat.prime_two, h2dvd, hn0⟩
  let g : ℕ → ℕ := fun p => 1 + p ^ n.factorization p
  have hform : ∏ p ∈ n.primeFactors, g p = 2 * n := by
    simpa [g] using OMA.BoundedPrimeComponents.upn1052_formula n hn
  rw [← Finset.mul_prod_erase n.primeFactors g h2mem] at hform
  have hg2 : g 2 ≠ 0 := by simp [g]
  have hgprod : (∏ p ∈ n.primeFactors.erase 2, g p) ≠ 0 := by
    apply Finset.prod_ne_zero_iff.mpr
    intro p hp
    simp [g]
  have hval := congrArg (padicValNat 2) hform
  rw [padicValNat.mul hg2 hgprod, padicValNat.mul (by norm_num) hn0,
    padicValNat_self] at hval
  have he : 1 ≤ n.factorization 2 := by
    rw [Nat.factorization_def n Nat.prime_two]
    exact ha1
  have hz : padicValNat 2 (g 2) = 0 := by
    simpa [g] using padicValNat_two_one_add_two_pow_eq_zero he
  have hprod_val : padicValNat 2 (∏ p ∈ n.primeFactors.erase 2, g p) =
      ∑ p ∈ n.primeFactors.erase 2, padicValNat 2 (g p) := by
    apply padicValNat_two_prod_of_pos
    intro p hp
    simp [g]
  rw [hz, zero_add, hprod_val] at hval
  simpa [g, Nat.add_comm] using hval

end Erdos1052BudgetIdentity

namespace Erdos1052ProductBound

/-- The corrected product lower bound for the odd primes of a unitary perfect
    number, in the exact form needed by `ExactThreeFromBudget`. -/
theorem unitary_odd_product_lower_bound (n : ℕ) (hn : Erdos1052.IsUnitaryPerfect n)
    (ha : 1 ≤ n.factorization 2) :
    (2 : ℝ) - 2 * ((2 : ℝ) ^ n.factorization 2)⁻¹ ≤
      ∏ p ∈ n.primeFactors.erase 2, (1 + (((p ^ n.factorization p : ℕ) : ℝ))⁻¹) := by
  let a := n.factorization 2
  have hQ := Erdos1052Abundance.unitary_odd_reciprocal_product n hn ha
  have hR : ∏ p ∈ n.primeFactors.erase 2, (1 + (((p ^ n.factorization p : ℕ) : ℝ))⁻¹) =
      (2 * (2 : ℝ) ^ a) / ((2 : ℝ) ^ a + 1) := by
    have hc := congrArg (fun q : ℚ => (q : ℝ)) hQ
    push_cast at hc
    simpa [a] using hc
  rw [hR]
  exact Erdos1052AbundanceCorrected.odd_product_lower_bound a

end Erdos1052ProductBound

namespace Erdos1052SeedValuation

/-- `p ≡ 1 mod 4` forces `1 + p^e ≡ 2 mod 4` for every exponent. -/
theorem one_add_pow_mod_four {p e : ℕ} (h : p % 4 = 1) : (1 + p ^ e) % 4 = 2 := by
  have hp1 : 1 ≤ p := by omega
  have hm' : 1 ≡ p [MOD 4] := (Nat.modEq_iff_dvd' hp1).2 (by omega)
  have hm : p ≡ 1 [MOD 4] := hm'.symm
  have hp : p ^ e ≡ 1 ^ e [MOD 4] := Nat.ModEq.pow e hm
  have hp1 : p ^ e ≡ 1 [MOD 4] := by simpa using hp
  have hsum : 1 + p ^ e ≡ 1 + 1 [MOD 4] := Nat.ModEq.add_left 1 hp1
  have hres : (1 + p ^ e) % 4 ≡ 2 [MOD 4] :=
    (Nat.mod_modEq (1 + p ^ e) 4).trans (by simpa using hsum)
  exact Nat.ModEq.eq_of_lt_of_lt hres (Nat.mod_lt _ (by norm_num)) (by norm_num)

/-- For `p ≡ 1 mod 4`, `padicValNat 2 (1 + p^e) = 1`. -/
theorem valuation_one_of_mod_four {p e : ℕ} (h : p % 4 = 1) :
    padicValNat 2 (1 + p ^ e) = 1 := by
  let a := 1 + p ^ e
  have ha : a % 4 = 2 := by simpa [a] using one_add_pow_mod_four h
  have e' : a = 2 * (a / 2) := by omega
  have notEven : ¬ 2 ∣ a / 2 := by omega
  calc
    padicValNat 2 a = padicValNat 2 2 + padicValNat 2 (a / 2) :=
      (congrArg (padicValNat 2) e').trans (padicValNat.mul (by decide) (by omega))
    _ = 1 := by
      rw [padicValNat.eq_zero_of_not_dvd notEven, padicValNat_self, add_zero]

/-- `4 ∣ p - 1` gives `p ≡ 1 mod 4`. -/
theorem mod_four_eq_one_of_four_dvd_pred {p : ℕ} (hp : 1 ≤ p) (h : 4 ∣ p - 1) :
    p % 4 = 1 := by
  omega

/-- On a set of primes congruent to 1 mod 4, all seed valuations equal one. -/
theorem seed_valuations_eq_one (S : Finset ℕ) (n : ℕ)
    (hS : ∀ p ∈ S, p % 4 = 1) :
    ∀ p ∈ S, padicValNat 2 (1 + p ^ n.factorization p) = 1 := by
  intro p hp
  exact valuation_one_of_mod_four (hS p hp)


/-- The order congruence `2^(s+1) | p - 1` (`s >= 1`) gives `p ≡ 1 mod 4`. -/
theorem mod_four_eq_one_of_pow_two_dvd_pred {s p : ℕ} (hs : 1 ≤ s) (hp : 1 ≤ p)
    (h : 2 ^ (s + 1) ∣ p - 1) : p % 4 = 1 := by
  have h4pow : 2 ^ 2 ∣ 2 ^ (s + 1) := Nat.pow_dvd_pow 2 (by omega)
  have h4 : 4 ∣ p - 1 := by
    norm_num at h4pow
    exact h4pow.trans h
  exact mod_four_eq_one_of_four_dvd_pred hp h4

end Erdos1052SeedValuation

namespace Erdos1052CardBound

/-- If `2^a(2^a+1) | n`, every odd prime `p | n` with `p ∤ 2^a+1` divides the
    quotient `u = n / (2^a(2^a+1))`; hence `T ⊆ u.primeFactors`. -/
theorem complement_subset_quotient_primeFactors (n a u : ℕ) (T : Finset ℕ)
    (h : 2 ^ a * (2 ^ a + 1) ∣ n)
    (hu : u = n / (2 ^ a * (2 ^ a + 1)))
    (hn0 : n ≠ 0)
    (hT : ∀ p ∈ T, p.Prime ∧ p ≠ 2 ∧ p ∣ n ∧ ¬ p ∣ 2 ^ a + 1) :
    T ⊆ u.primeFactors := by
  let d := 2 ^ a * (2 ^ a + 1)
  rcases h with ⟨k, hk⟩
  have hd0 : 0 < d := by simp [d]
  have hu_eq : u = k := by
    rw [hu, hk]
    exact Nat.mul_div_right k hd0
  intro p hp
  have hpp := hT p hp
  rw [Nat.mem_primeFactors]
  refine ⟨hpp.1, ?_, ?_⟩
  · rw [hu_eq]
    have hpd : ¬ p ∣ d := by
      intro hpd
      rcases (hpp.1.dvd_mul.mp (by simpa [d] using hpd)) with hpa | hpa
      · have hp2 : p ∣ 2 := hpp.1.dvd_of_dvd_pow hpa
        have hple : p ≤ 2 := Nat.le_of_dvd (by norm_num) hp2
        have hpge : 2 ≤ p := hpp.1.two_le
        omega
      · exact hpp.2.2.2 hpa
    have hn : p ∣ d * k := by rw [← hk]; exact hpp.2.2.1
    exact (hpp.1.dvd_mul.mp hn).resolve_left hpd
  · rw [hu_eq]
    intro hk0
    rw [hk0, mul_zero] at hk
    exact hn0 (by omega)

/-- The complement has at most three elements when the exact-card-three
    quotient has at most three distinct prime factors. -/
theorem card_complement_le_three (n a u : ℕ) (T : Finset ℕ)
    (h : 2 ^ a * (2 ^ a + 1) ∣ n)
    (hu : u = n / (2 ^ a * (2 ^ a + 1)))
    (hn0 : n ≠ 0)
    (hT : ∀ p ∈ T, p.Prime ∧ p ≠ 2 ∧ p ∣ n ∧ ¬ p ∣ 2 ^ a + 1)
    (hcard : u.primeFactors.card ≤ 3) :
    T.card ≤ 3 := by
  have hsub := complement_subset_quotient_primeFactors n a u T h hu hn0 hT
  exact (Finset.card_le_card hsub).trans hcard

/-- Structural identification: `S ∪ (U \ S) = U` and disjointness, for
    `U = n.primeFactors.erase 2`. -/
theorem seed_complement_union (U S : Finset ℕ) (hsub : S ⊆ U) :
    S ∪ (U \ S) = U ∧ Disjoint S (U \ S) := by
  exact ⟨Finset.union_sdiff_of_subset hsub, Finset.disjoint_sdiff⟩

end Erdos1052CardBound

namespace Erdos1052V2Budget1023

theorem exists_large_X_of_v2_budget_1023
    (S T : Finset ℕ) (f X : ℕ → ℕ) (a : ℕ)
    (hdisj : Disjoint S T)
    (hfS : ∀ p ∈ S, f p = 1)
    (hbudget : ∑ p ∈ S ∪ T, f p = a + 1)
    (hSsize : 5 * S.card < a + 1)
    (hTcard : T.card ≤ 3)
    (hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + X p)
    (ha : 48 ≤ a) :
    ∃ q ∈ T, 1023 ≤ X q := by
  have hsumS : ∑ p ∈ S, f p = S.card := by
    calc
      ∑ p ∈ S, f p = ∑ _p ∈ S, 1 := by
        apply Finset.sum_congr rfl
        intro p hp
        rw [hfS p hp]
      _ = S.card := by simp
  rw [Finset.sum_union hdisj, hsumS] at hbudget
  have hsumT : ∑ p ∈ T, f p = a + 1 - S.card := by omega
  have hsumT_large : 40 ≤ ∑ p ∈ T, f p := by omega
  have hex : ∃ q ∈ T, 14 ≤ f q := by
    by_contra h
    push_neg at h
    have hle : ∑ p ∈ T, f p ≤ T.card • 13 :=
      Finset.sum_le_card_nsmul T f 13 (fun p hp => by
        have hp13 := h p hp
        omega)
    have hle' : ∑ p ∈ T, f p ≤ T.card * 13 := by simpa [nsmul_eq_mul] using hle
    omega
  rcases hex with ⟨q, hqT, hfq⟩
  have hpow : 2 ^ 14 ≤ 2 ^ f q := Nat.pow_le_pow_right (by norm_num : 0 < 2) hfq
  norm_num at hpow
  have hbig : 16384 ≤ 1 + X q := hpow.trans (hXf q hqT)
  exact ⟨q, hqT, by omega⟩

end Erdos1052V2Budget1023

namespace Erdos1052GlueGeneral

/-- The growth restriction `log a > (54/125)*2^s - 1` holds for every unitary
    perfect number whose exponent is `a = 2^s*m` (`m` odd, `s >= 4`,
    `a >= 48`) in the exact-card-three branch. -/
theorem growth_restriction_of_unitary_perfect (n s m : ℕ)
    (hn : Erdos1052.IsUnitaryPerfect n)
    (hs : 4 ≤ s) (hm : Odd m)
    (ha_eq : padicValNat 2 n = 2 ^ s * m)
    (ha48 : 48 ≤ padicValNat 2 n)
    (hdiv : 2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1) ∣ n)
    (hucard : (n / (2 ^ padicValNat 2 n * (2 ^ padicValNat 2 n + 1))).primeFactors.card ≤ 3) :
    (54 / 125 : ℝ) * ((2 ^ s : ℕ) : ℝ) - 1 < Real.log (padicValNat 2 n) := by
  let a := padicValNat 2 n
  let U := n.primeFactors.erase 2
  let S := U.filter (fun p => p ∣ 2 ^ a + 1)
  let T := U \ S
  let Xnat : ℕ → ℕ := fun p => p ^ n.factorization p
  let X : ℕ → ℝ := fun p => (p ^ n.factorization p : ℕ)
  let f : ℕ → ℕ := fun p => padicValNat 2 (1 + p ^ n.factorization p)
  have hn0 : n ≠ 0 := hn.2.ne'
  have hae : a = 2 ^ s * m := by simpa [a] using ha_eq
  have hfac2 : n.factorization 2 = a := by
    simp [a, Nat.factorization_def n Nat.prime_two]
  have ha1 : 1 ≤ a := by omega
  have hU_mem : ∀ p ∈ U, p.Prime ∧ p ≠ 2 ∧ p ∣ n := by
    intro p hp
    change p ∈ n.primeFactors.erase 2 at hp
    have hm' := Finset.mem_erase.mp hp
    have hpf := Nat.mem_primeFactors.mp hm'.2
    exact ⟨hpf.1, hm'.1, hpf.2.1⟩
  have hS_props : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ n ∧ p ∣ 2 ^ a + 1 := by
    intro p hp
    change p ∈ (n.primeFactors.erase 2).filter (fun p => p ∣ 2 ^ a + 1) at hp
    have hf' := Finset.mem_filter.mp hp
    have hu := hU_mem p hf'.1
    exact ⟨hu.1, hu.2.1, hu.2.2, hf'.2⟩
  have hT_props : ∀ p ∈ T, p.Prime ∧ p ≠ 2 ∧ p ∣ n ∧ ¬ p ∣ 2 ^ a + 1 := by
    intro p hp
    change p ∈ (n.primeFactors.erase 2) \ S at hp
    have hsdf := Finset.mem_sdiff.mp hp
    have hu := hU_mem p hsdf.1
    refine ⟨hu.1, hu.2.1, hu.2.2, ?_⟩
    intro hpd
    have hpS : p ∈ S := by
      simp only [S, Finset.mem_filter]
      exact ⟨hsdf.1, hpd⟩
    exact hsdf.2 hpS
  have hsub : S ⊆ U := by
    intro p hp
    exact (Finset.filter_subset (fun p => p ∣ 2 ^ a + 1) U) (by simpa only [S] using hp)
  have hdisj : Disjoint S T := by
    simpa [T] using (Finset.disjoint_sdiff : Disjoint S (U \ S))
  have hunion : S ∪ T = U := by
    simpa [T] using (Finset.union_sdiff_of_subset hsub)
  have hseed_general : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s * m) + 1 := by
    intro p hp
    have hpp := hS_props p hp
    refine ⟨hpp.1, hpp.2.1, ?_⟩
    rw [← hae]
    exact hpp.2.2.2
  have hcong : ∀ p ∈ S, 2 ^ (s + 1) ∣ p - 1 := by
    intro p hp
    exact Erdos1052SeedGeneral.pow_two_dvd_pred_general hm
      (hseed_general p hp).1 (hseed_general p hp).2.1 (hseed_general p hp).2.2
  have hSprime : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ a + 1 := by
    intro p hp
    have hpp := hS_props p hp
    exact ⟨hpp.1, hpp.2.1, hpp.2.2.2⟩
  have hlarge : ∀ p ∈ S, 33 ≤ p := by
    intro p hp
    have hpp := hS_props p hp
    exact Erdos1052SeedSize.prime_ge_33_of_pow_dvd_pred hs
      (by have := hpp.1.two_le; omega) (hcong p hp)
  have hTprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2 := fun p hp =>
    let h := hT_props p hp; ⟨h.1, h.2.1⟩
  have hfS : ∀ p ∈ S, f p = 1 := by
    intro p hp
    have hpp := hS_props p hp
    have hp4 := Erdos1052SeedValuation.mod_four_eq_one_of_pow_two_dvd_pred
      (by omega : 1 ≤ s) (by have := hpp.1.two_le; omega) (hcong p hp)
    simpa [f] using Erdos1052SeedValuation.valuation_one_of_mod_four hp4
  have hSsize : 5 * S.card < a + 1 := by
    apply Erdos1052SeedSize.seed_card_bound S a
    · intro p hp
      exact ⟨(hS_props p hp).1, (hS_props p hp).2.2.2⟩
    · exact hlarge
    · omega
  have hbudget : ∑ p ∈ S ∪ T, f p = a + 1 := by
    rw [hunion]
    have hb := Erdos1052BudgetIdentity.unitary_v2_budget n hn (by simpa [a] using ha1)
    simpa [U, f, a] using hb
  have hXf : ∀ p ∈ T, 2 ^ f p ≤ 1 + Xnat p := by
    intro p hp
    have hpos : 0 < 1 + Xnat p := by simp [Xnat]
    have hdvd : 2 ^ f p ∣ 1 + Xnat p := by
      simpa [f, Xnat] using (pow_padicValNat_dvd (p := 2) (n := 1 + p ^ n.factorization p))
    exact Nat.le_of_dvd hpos hdvd
  have hTcard : T.card ≤ 3 := by
    apply Erdos1052CardBound.card_complement_le_three n a
      (n / (2 ^ a * (2 ^ a + 1))) T
    · simpa [a] using hdiv
    · rfl
    · exact hn0
    · exact hT_props
    · simpa [a] using hucard
  have hl1023_nat : ∃ q ∈ T, 1023 ≤ Xnat q := by
    apply Erdos1052V2Budget1023.exists_large_X_of_v2_budget_1023
      S T f Xnat a hdisj hfS hbudget hSsize hTcard hXf
    simpa [a] using ha48
  have hl1023 : ∃ q ∈ T, ((1023 : ℕ) : ℝ) ≤ X q := by
    rcases hl1023_nat with ⟨q, hqT, hq⟩
    refine ⟨q, hqT, ?_⟩
    simp only [X, Xnat]
    exact_mod_cast hq
  have hXge : ∀ p ∈ S ∪ T, (p : ℝ) ≤ X p := by
    intro p hp
    have hpU : p ∈ U := by rw [← hunion]; exact hp
    have hu := hU_mem p hpU
    have he : 1 ≤ n.factorization p :=
      Nat.Prime.factorization_pos_of_dvd hu.1 hn0 hu.2.2
    have hp0 : 0 < p := hu.1.pos
    have hpow := Nat.pow_le_pow_right hp0 he
    simp only [X]
    exact_mod_cast (show p ≤ p ^ n.factorization p from by simpa using hpow)
  have hXpos : ∀ p ∈ S ∪ T, 0 < X p := by
    intro p hp
    have hpU : p ∈ U := by rw [← hunion]; exact hp
    have hu := hU_mem p hpU
    have hge := hXge p hp
    have h2 : (2 : ℝ) ≤ p := by exact_mod_cast hu.1.two_le
    linarith
  have hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + ((1023 : ℕ) : ℝ)⁻¹) := by
    apply Erdos1052ComplementBound.three_odd_primes_complement_le
      T X 1023 hTcard hTprime
    · intro p hp
      exact hXge p (Finset.mem_union.mpr (Or.inr hp))
    · intro p hp
      exact hXpos p (Finset.mem_union.mpr (Or.inr hp))
    · exact hl1023
    · norm_num
  have hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤
      ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) := by
    rw [hunion]
    have hb := Erdos1052ProductBound.unitary_odd_product_lower_bound n hn (by
      rw [hfac2]; exact ha1)
    simpa [U, X, hfac2] using hb
  exact Erdos1052GrowthChain.growth_chain S T s m a 1023 X (fun _ => 0)
    hs hm hae (by simpa [a] using ha48) (by norm_num)
    hSprime hlarge hdisj hXpos hXge hprod hT

end Erdos1052GlueGeneral

#print axioms Erdos1052GlueGeneral.growth_restriction_of_unitary_perfect
