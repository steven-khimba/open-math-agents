import Mathlib

/-!
# Growth restriction for the remaining `v2(a) >= 1` classes

With `s >= 1` (i.e. `2 | a`, `t = 2^s >= 2`), `a >= 48`, and the exact-three
hypotheses, the seed-card bound gives `2|S| < a+1`; the generalised v2 budget
(`V2Budget511`) and complement bound give `prod_T <= (8/5)(1+1/511)`, so
`seed_abundance_216_B511` yields `27/125 < sum_{p in S} 1/p`, and the
generalised growth restriction gives `log a > (54/125)*2^s - 1`. Together with
`SeedGeneral.seed_index_layer_general` (any odd part) and
`GeneralizedBounds.prime_ge_pow_of_pow_dvd_pred` (k = s+1 >= 2), this covers
every even exponent `a >= 48` in the exact-three branch.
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

namespace Erdos1052GeneralizedBounds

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

/-- `2^k <= p` for every seed prime forces `k*|S| < a+1`. -/
theorem seed_card_bound_general (S : Finset ℕ) (a k : ℕ)
    (hS : ∀ p ∈ S, p.Prime ∧ p ∣ 2 ^ a + 1)
    (hlarge : ∀ p ∈ S, 2 ^ k ≤ p) (ha : 1 ≤ a) :
    k * S.card < a + 1 := by
  have hprod_dvd : (∏ p ∈ S, p) ∣ 2 ^ a + 1 := prod_primes_dvd (2 ^ a + 1) S hS
  have hNpos : 0 < 2 ^ a + 1 := by positivity
  have hprod_le : (∏ p ∈ S, p) ≤ 2 ^ a + 1 := Nat.le_of_dvd hNpos hprod_dvd
  have hpow_le : (2 ^ k : ℕ) ^ S.card ≤ ∏ p ∈ S, p := by
    calc
      (2 ^ k : ℕ) ^ S.card = ∏ _p ∈ S, (2 ^ k : ℕ) := (Finset.prod_const (2 ^ k : ℕ)).symm
      _ ≤ ∏ p ∈ S, p := Finset.prod_le_prod' hlarge
  have h2pow : 2 ^ (k * S.card) ≤ ∏ p ∈ S, p := by
    calc
      2 ^ (k * S.card) = (2 ^ k : ℕ) ^ S.card := by rw [pow_mul]
      _ ≤ ∏ p ∈ S, p := hpow_le
  have hlt : 2 ^ a + 1 < 2 ^ (a + 1) := by
    rw [pow_succ']
    have hpowgt1 : 1 < 2 ^ a := by
      have hmono := Nat.pow_le_pow_right (by norm_num : 0 < 2) ha
      norm_num at hmono
      omega
    nlinarith
  have h2pow_lt : 2 ^ (k * S.card) < 2 ^ (a + 1) :=
    (h2pow.trans hprod_le).trans_lt hlt
  exact (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h2pow_lt

/-- `2^(s+1) | p-1` gives `2^(s+1) <= p`. -/
theorem prime_ge_pow_of_pow_dvd_pred {s p : ℕ} (hp : 2 ≤ p)
    (h : 2 ^ (s + 1) ∣ p - 1) : 2 ^ (s + 1) ≤ p := by
  have hpos : 0 < p - 1 := by omega
  have hle : 2 ^ (s + 1) ≤ p - 1 := Nat.le_of_dvd hpos h
  omega

/-- Growth restriction for every `t >= 1`. -/
theorem exponent_growth_restriction_general (S : Finset ℕ) (t a : ℕ) (j : ℕ → ℕ)
    (ht : 1 ≤ t)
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

end Erdos1052GeneralizedBounds

namespace Erdos1052Abundance216B511

private theorem log_bound : (27 / 125 : ℝ) <
    Real.log (1 + (507 / 2048 - 1 / 1000000 : ℝ)) := by
  have h := Real.le_log_one_add_of_nonneg
    (show (0 : ℝ) ≤ 507 / 2048 - 1 / 1000000 by norm_num)
  have hratio : (27 / 125 : ℝ) <
      2 * (507 / 2048 - 1 / 1000000) / ((507 / 2048 - 1 / 1000000) + 2) := by
    norm_num
  linarith

/-- `27/125 < sum_{p in S} 1/p` with the corrected product and the `1023`
    complement bound. -/
theorem seed_abundance_216_B511 (S T : Finset ℕ) (X : ℕ → ℝ) (B a : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (ha : 48 ≤ a) (hB : 511 ≤ B)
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
  have hbinv : (B : ℝ)⁻¹ ≤ (511 : ℝ)⁻¹ := by
    apply inv_anti₀ (by norm_num : (0 : ℝ) < 511)
    exact_mod_cast hB
  have hT' : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (4096 / 2555 : ℝ) := by
    calc
      ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹) := hT
      _ ≤ (8 / 5) * (1 + (511 : ℝ)⁻¹) := by nlinarith
      _ = 4096 / 2555 := by norm_num
  have hpow : (2 : ℝ) ^ 48 ≤ (2 : ℝ) ^ a := by
    exact pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (by exact_mod_cast ha)
  have hinv2a : ((2 : ℝ) ^ a)⁻¹ ≤ (1 / (2 : ℝ) ^ 48 : ℝ) := by
    have h := inv_anti₀ (by positivity : (0 : ℝ) < (2 : ℝ) ^ 48) hpow
    simpa using h
  rw [Finset.prod_union hdisj] at hprod
  have hA_lower : (2555 / 4096 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hdelta : (1 + (507 / 2048 - 1 / 1000000 : ℝ)) ≤
      (2555 / 4096 : ℝ) * ((2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹) := by
    nlinarith
  have hA_ge : (1 + (507 / 2048 - 1 / 1000000 : ℝ)) ≤
      ∏ p ∈ S, (1 + (X p)⁻¹) := hdelta.trans hA_lower
  have hlogA : (27 / 125 : ℝ) < Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) := by
    have hmono := Real.log_le_log
      (by norm_num : (0 : ℝ) < 1 + (507 / 2048 - 1 / 1000000)) hA_ge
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

end Erdos1052Abundance216B511

namespace Erdos1052GeneralChainK2

theorem growth_chain_k2 (S T : Finset ℕ) (s m a : ℕ) (X : ℕ → ℝ) (j : ℕ → ℕ)
    (hs : 1 ≤ s) (hm : Odd m) (ha_eq : a = 2 ^ s * m) (ha48 : 48 ≤ a)
    (hSprime : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ a + 1)
    (hSsize : 2 * S.card < a + 1)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hXge : ∀ p ∈ S ∪ T, (p : ℝ) ≤ X p)
    (hprod : (2 : ℝ) - 2 * ((2 : ℝ) ^ a)⁻¹ ≤ ∏ p ∈ S ∪ T, (1 + (X p)⁻¹))
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (511 : ℝ)⁻¹))
    (hinj : Set.InjOn j (S : Set ℕ))
    (hlower : ∀ p ∈ S, (2 * 2 ^ s) * (j p + 1) ≤ p) :
    (54 / 125 : ℝ) * ((2 ^ s : ℕ) : ℝ) - 1 < Real.log a := by
  have ht : 1 ≤ 2 ^ s := by
    have hpos := Nat.pow_pos (by norm_num : 0 < 2) (n := s)
    omega
  have hcard : S.card ≤ a := by omega
  have hSpos : ∀ p ∈ S, (0 : ℝ) < p := fun p hp => by
    exact_mod_cast (hSprime p hp).1.pos
  have hXgeS : ∀ p ∈ S, (p : ℝ) ≤ X p := fun p hp =>
    hXge p (Finset.mem_union.mpr (Or.inl hp))
  have hab := Erdos1052Abundance216B511.seed_abundance_216_B511
    S T X 511 a hdisj hXpos hSpos hXgeS ha48 (by norm_num) hprod hT
  exact Erdos1052GeneralizedBounds.exponent_growth_restriction_general
    S (2 ^ s) a j ht hcard hinj hlower hab

end Erdos1052GeneralChainK2

#print axioms Erdos1052GeneralChainK2.growth_chain_k2
