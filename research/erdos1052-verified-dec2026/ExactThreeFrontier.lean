import Mathlib
import FormalConjectures.ErdosProblems.«1052»
import OMAReductions.R_Erdos1052_erdos_1052_R2_H1_R1_H1_R1_H1_R1

/-!
# The exact remaining input for the power-of-two odd-part subcase

Assembles all verified pieces: `SeedLayerFinal`, `SeedAbundance` and
`ComplementBound`. The structural contradiction lists every hypothesis still
needed to instantiate the exact-card-three argument from
`Erdos1052.IsUnitaryPerfect`: identification of `S`, `T`, `X`, `|T| <= 3`,
the reciprocal product identity, and one large prime from the v2 budget.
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

namespace Erdos1052AbundanceBridge

/-- `1/5 ≤ log(5/4)` from `log x ≤ x - 1` at `x = 4/5`. -/
theorem log_five_four_ge_one_fifth : (1 / 5 : ℝ) ≤ Real.log (5 / 4) := by
  have h := Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < (4 / 5 : ℝ))
  rw [show (4 / 5 : ℝ) = (5 / 4 : ℝ)⁻¹ by norm_num, Real.log_inv] at h
  linarith

/-- If the full reciprocal product is 2 and the complement product is at most
`8/5`, the seed part exceeds the `93/500` abundance threshold. -/
theorem seed_abundance_of_complement
    (S T : Finset ℕ) (X : ℕ → ℝ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2)
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ 8 / 5) :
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
  rw [Finset.prod_union hdisj] at hprod
  have hSge : (5 / 4 : ℝ) ≤ ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hlog_lower : Real.log (5 / 4) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (5 / 4) ≤ Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) :=
        Real.log_le_log (by norm_num) hSge
      _ = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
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
  have hsumX : (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := by
    linarith [log_five_four_ge_one_fifth, hlog_lower]
  calc
    (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

/-- `93/500 < log(155/128)` from the second-order logarithm bound
`2x/(x+2) <= log(1+x)` at `x = 27/128`. -/
theorem log_155_div_128_gt : (93 / 500 : ℝ) < Real.log (155 / 128) := by
  have h := Real.le_log_one_add_of_nonneg (show (0 : ℝ) ≤ 27 / 128 by norm_num)
  norm_num at h
  have hnum : (93 / 500 : ℝ) < 54 / 283 := by norm_num
  linarith

/-- Version matching the paper's `1/B` correction: the complement product may
be as large as `(8/5)*(1 + 1/B)` with `B >= 31`. -/
theorem seed_abundance_of_complement_with_large
    (S T : Finset ℕ) (X : ℕ → ℝ) (B : ℕ)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2)
    (hB : 31 ≤ B)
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
  rw [Finset.prod_union hdisj] at hprod
  have hSge : (155 / 128 : ℝ) ≤ ∏ p ∈ S, (1 + (X p)⁻¹) := by
    nlinarith
  have hlog_lower : Real.log (155 / 128) ≤ ∑ p ∈ S, (X p)⁻¹ := by
    calc
      Real.log (155 / 128) ≤ Real.log (∏ p ∈ S, (1 + (X p)⁻¹)) :=
        Real.log_le_log (by norm_num) hSge
      _ = ∑ p ∈ S, Real.log (1 + (X p)⁻¹) := by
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
  have hsumX : (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := by
    linarith [log_155_div_128_gt, hlog_lower]
  calc
    (93 / 500 : ℝ) < ∑ p ∈ S, (X p)⁻¹ := hsumX
    _ ≤ ∑ p ∈ S, ((p : ℝ)⁻¹) := by
      apply Finset.sum_le_sum
      intro p hp
      exact inv_anti₀ (hSpos p hp) (hXge p hp)

end Erdos1052AbundanceBridge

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

namespace Erdos1052ExactThreeFrontier

/-- Conditional contradiction with the strict `8/5` complement bound. -/
theorem power_of_two_seed_contradiction (S T : Finset ℕ) (s : ℕ) (X : ℕ → ℝ)
    (hs : 4 ≤ s)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2)
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ 8 / 5) : False := by
  have hab := Erdos1052AbundanceBridge.seed_abundance_of_complement
    S T X hdisj hXpos hSpos hXge hprod hT
  exact Erdos1052SeedLayerFinal.power_of_two_seed_abundance_impossible S s hs hS hab

/-- Conditional contradiction with the paper's `(8/5)*(1+1/B)` bound (`B >= 31`). -/
theorem power_of_two_seed_contradiction_with_large
    (S T : Finset ℕ) (s B : ℕ) (X : ℕ → ℝ)
    (hs : 4 ≤ s) (hB : 31 ≤ B)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXge : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2)
    (hT : ∏ p ∈ T, (1 + (X p)⁻¹) ≤ (8 / 5) * (1 + (B : ℝ)⁻¹)) : False := by
  have hab := Erdos1052AbundanceBridge.seed_abundance_of_complement_with_large
    S T X B hdisj hXpos hSpos hXge hprod hB hT
  exact Erdos1052SeedLayerFinal.power_of_two_seed_abundance_impossible S s hs hS hab


/-- Structural version: the complement bound is derived from `|T| <= 3`, odd
    primes, `X_p >= p`, and one large prime `X_q >= B`. -/
theorem power_of_two_seed_contradiction_structural
    (S T : Finset ℕ) (s B : ℕ) (X : ℕ → ℝ)
    (hs : 4 ≤ s) (hB31 : 31 ≤ B) (hB0 : 0 < B)
    (hS : ∀ p ∈ S, p.Prime ∧ p ≠ 2 ∧ p ∣ 2 ^ (2 ^ s) + 1)
    (hTcard : T.card ≤ 3)
    (hTprime : ∀ p ∈ T, p.Prime ∧ p ≠ 2)
    (hdisj : Disjoint S T)
    (hXpos : ∀ p ∈ S ∪ T, 0 < X p)
    (hSpos : ∀ p ∈ S, (0 : ℝ) < p)
    (hXgeS : ∀ p ∈ S, (p : ℝ) ≤ X p)
    (hXgeT : ∀ p ∈ T, (p : ℝ) ≤ X p)
    (hlarge : ∃ q ∈ T, (B : ℝ) ≤ X q)
    (hprod : ∏ p ∈ S ∪ T, (1 + (X p)⁻¹) = 2) : False := by
  have hT := Erdos1052ComplementBound.three_odd_primes_complement_le
    T X B hTcard hTprime hXgeT
    (fun p hp => hXpos p (Finset.mem_union.mpr (Or.inr hp))) hlarge hB0
  have hab := Erdos1052AbundanceBridge.seed_abundance_of_complement_with_large
    S T X B hdisj hXpos hSpos hXgeS hprod hB31 hT
  exact Erdos1052SeedLayerFinal.power_of_two_seed_abundance_impossible S s hs hS hab

end Erdos1052ExactThreeFrontier

#print axioms Erdos1052ExactThreeFrontier.power_of_two_seed_contradiction
#print axioms Erdos1052ExactThreeFrontier.power_of_two_seed_contradiction_with_large
#print axioms Erdos1052ExactThreeFrontier.power_of_two_seed_contradiction_structural

