import Mathlib
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1

/-!
# Growth restriction chained for all 16|a exponent classes

Assembles `SeedGeneral`, `SeedSize`, `Abundance216` and `GrowthRestriction`
into one conditional theorem covering every exponent `a = 2^s*m` (`m` odd,
`s >= 4`, `a >= 48`) in the exact-three branch.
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

#print axioms Erdos1052GrowthChain.growth_chain

