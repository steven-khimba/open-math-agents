import Consequences

open Filter
open scoped BigOperators

namespace E935

private lemma interval_product_le (l n : ℕ) (hn : l ≤ n) :
    ∏ m ∈ Finset.Icc n (n + l), m ≤ (2 * n) ^ (l + 1) := by
  calc
    ∏ m ∈ Finset.Icc n (n + l), m ≤ ∏ _m ∈ Finset.Icc n (n + l), (2 * n) := by
      gcongr with m hm
      have hm' := (Finset.mem_Icc.mp hm).2
      omega
    _ = (2 * n) ^ (l + 1) := by
      rw [Finset.prod_const, Nat.card_Icc]
      congr 1
      omega

theorem finish (l D t : ℕ) (hl : 1 ≤ l) (ht : t + l ≤ D)
    (h : ∀ δ : ℝ, 0 < δ → ∃ K : ℝ, 0 < K ∧ ∀ᶠ n : ℕ in atTop,
      (n : ℝ)^D ≤ K * (((∏ p ∈ (∏ m ∈ Finset.Icc n (n+l), m).primeFactors,
        p : ℕ) : ℝ) * (n : ℝ)^t) ^ (1+δ))
    (ε : ℝ) (he : 0 < ε) :
    ∀ᶠ n : ℕ in atTop,
      ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + l), m) : ℕ) : ℝ) <
        (n : ℝ) ^ (2 + ε) := by
  obtain ⟨N, hN⟩ := exists_nat_gt (2 * ((t : ℝ) + l) / ε)
  have hN0 : (0 : ℝ) < N + 1 := by positivity
  have hgap : 2 * ((t : ℝ) + l) < ε * (N + 1) := by
    apply (div_lt_iff₀ he).mp at hN
    linarith
  obtain ⟨K, hK, hABC⟩ := h (1 / (N + 1 : ℝ)) (by positivity)
  let A : ℕ := 2 * ((l + 1) * (N + 2))
  let C : ℝ := K ^ (2 * (N + 1)) * 2 ^ A
  let g : ℝ := ε * (N + 2) - 2 * ((t : ℝ) + l)
  have hg : 0 < g := by
    dsimp [g]
    have : ε * (N + 1) < ε * (N + 2) := by
      gcongr
      norm_num
    linarith
  have hC : 0 < C := by dsimp [C]; positivity
  let cutoff : ℕ := ⌈C ^ (1 / g)⌉₊ + 1
  filter_upwards [hABC, eventually_ge_atTop (max (max l 1) cutoff)] with n habc hn
  have hnbase : max l 1 ≤ n := le_trans (le_max_left _ _) hn
  have hncut : cutoff ≤ n := le_trans (le_max_right _ _) hn
  have hnl : l ≤ n := le_trans (le_max_left _ _) hnbase
  have hn1 : 1 ≤ n := le_trans (le_max_right _ _) hnbase
  have hroot : C ^ (1 / g) < (n : ℝ) := by
    have hceil : C ^ (1 / g) ≤ (⌈C ^ (1 / g)⌉₊ : ℝ) := Nat.le_ceil _
    have hcast : ((⌈C ^ (1 / g)⌉₊ : ℕ) : ℝ) < n := by
      exact_mod_cast (show ⌈C ^ (1 / g)⌉₊ < n by
        dsimp [cutoff] at hncut
        omega)
    exact hceil.trans_lt hcast
  have hCn : C < (n : ℝ) ^ g := by
    have hp := Real.rpow_lt_rpow (by positivity : 0 ≤ C ^ (1 / g)) hroot hg
    calc
      C = (C ^ (1 / g)) ^ g := by
        rw [← Real.rpow_mul hC.le]
        congr 1
        field_simp
        rw [Real.rpow_one]
      _ < (n : ℝ) ^ g := hp
  set M : ℕ := ∏ m ∈ Finset.Icc n (n + l), m with hM
  set R : ℕ := ∏ p ∈ M.primeFactors, p with hR
  set Q : ℕ := Erdos367.B 2 M with hQ
  have hM0 : 0 < M := by
    rw [hM]
    exact Finset.prod_pos fun m hm => lt_of_lt_of_le (by omega) (Finset.mem_Icc.mp hm).1
  have hR0 : 0 < R := by
    rw [hR]
    exact Finset.prod_pos fun p hp => (Nat.prime_of_mem_primeFactors hp).pos
  have hQR : Q * R ^ 2 ≤ M ^ 2 := by
    rw [hQ, hR]
    exact OMA.proved_Erdos935_erdos_935_parts_iii_R1_H2_R1_H2_R1_H2 M hM0
  have hMle : M ≤ (2 * n) ^ (l + 1) := by
    rw [hM]
    exact interval_product_le l n hnl
  change (n : ℝ)^D ≤ K * (((R : ℕ) : ℝ) * (n : ℝ)^t) ^
    (1 + 1 / ((N : ℝ) + 1)) at habc
  have hrbase : 0 ≤ (R : ℝ) * (n : ℝ)^t := by positivity
  have hrpow :
      ((((R : ℕ) : ℝ) * (n : ℝ)^t) ^ (1 + 1 / ((N : ℝ) + 1))) ^ (N + 1) =
        (((R : ℕ) : ℝ) * (n : ℝ)^t) ^ (N + 2) := by
    have hexp : (1 + 1 / ((N : ℝ) + 1)) * ((N + 1 : ℕ) : ℝ) = ((N + 2 : ℕ) : ℝ) := by
      push_cast
      field_simp
      ring
    rw [← Real.rpow_natCast, ← Real.rpow_mul hrbase]
    rw [hexp, Real.rpow_natCast]
  have habcpow :
      (n : ℝ) ^ (D * (N + 1)) ≤
        K ^ (N + 1) * (((R : ℕ) : ℝ) * (n : ℝ)^t) ^ (N + 2) := by
    have hp := pow_le_pow_left₀ (by positivity : 0 ≤ (n : ℝ)^D) habc (N + 1)
    rw [mul_pow, hrpow] at hp
    rwa [← pow_mul] at hp
  have hQRr : (Q : ℝ) * (R : ℝ) ^ 2 ≤ (M : ℝ) ^ 2 := by exact_mod_cast hQR
  have hQRpow :
      (Q : ℝ) ^ (N + 2) * (R : ℝ) ^ (2 * (N + 2)) ≤
        (M : ℝ) ^ (2 * (N + 2)) := by
    have hp := pow_le_pow_left₀ (by positivity : 0 ≤ (Q : ℝ) * (R : ℝ)^2) hQRr (N + 2)
    calc
      (Q : ℝ) ^ (N + 2) * (R : ℝ) ^ (2 * (N + 2)) =
          ((Q : ℝ) * (R : ℝ)^2) ^ (N + 2) := by
            rw [mul_pow, ← pow_mul]
      _ ≤ ((M : ℝ)^2) ^ (N + 2) := hp
      _ = (M : ℝ) ^ (2 * (N + 2)) := by rw [pow_mul]
  have habc2 :
      (n : ℝ) ^ (2 * (D * (N + 1))) ≤
        K ^ (2 * (N + 1)) * (R : ℝ) ^ (2 * (N + 2)) *
          (n : ℝ) ^ (2 * (t * (N + 2))) := by
    have hp := pow_le_pow_left₀ (by positivity : 0 ≤ (n : ℝ) ^ (D * (N + 1))) habcpow 2
    calc
      (n : ℝ) ^ (2 * (D * (N + 1))) = ((n : ℝ) ^ (D * (N + 1)))^2 := by
        rw [mul_comm 2, pow_mul]
      _ ≤ (K ^ (N + 1) * (((R : ℕ) : ℝ) * (n : ℝ)^t) ^ (N + 2))^2 := hp
      _ = K ^ (2 * (N + 1)) * (R : ℝ) ^ (2 * (N + 2)) *
          (n : ℝ) ^ (2 * (t * (N + 2))) := by
        simp only [mul_pow, pow_mul]
        ring
  have hcombo :
      (Q : ℝ) ^ (N + 2) * (n : ℝ) ^ (2 * (D * (N + 1))) ≤
        K ^ (2 * (N + 1)) * (M : ℝ) ^ (2 * (N + 2)) *
          (n : ℝ) ^ (2 * (t * (N + 2))) := by
    calc
      (Q : ℝ) ^ (N + 2) * (n : ℝ) ^ (2 * (D * (N + 1))) ≤
          (Q : ℝ) ^ (N + 2) *
            (K ^ (2 * (N + 1)) * (R : ℝ) ^ (2 * (N + 2)) *
              (n : ℝ) ^ (2 * (t * (N + 2)))) := by gcongr
      _ = K ^ (2 * (N + 1)) *
          ((Q : ℝ) ^ (N + 2) * (R : ℝ) ^ (2 * (N + 2))) *
            (n : ℝ) ^ (2 * (t * (N + 2))) := by ring
      _ ≤ K ^ (2 * (N + 1)) * (M : ℝ) ^ (2 * (N + 2)) *
          (n : ℝ) ^ (2 * (t * (N + 2))) := by gcongr
  have hMler : (M : ℝ) ≤ (2 * (n : ℝ)) ^ (l + 1) := by
    exact_mod_cast hMle
  have htwo :
      (((2 : ℝ) * n) ^ (l + 1)) ^ (2 * (N + 2)) =
        2 ^ A * (n : ℝ) ^ A := by
    have hexp : (l + 1) * (2 * (N + 2)) = A := by
      dsimp [A]
      ring
    rw [← pow_mul, hexp, mul_pow]
  have hcombobound :
      (Q : ℝ) ^ (N + 2) * (n : ℝ) ^ (2 * (D * (N + 1))) ≤
        C * (n : ℝ) ^ (A + 2 * (t * (N + 2))) := by
    calc
      (Q : ℝ) ^ (N + 2) * (n : ℝ) ^ (2 * (D * (N + 1))) ≤
          K ^ (2 * (N + 1)) * (M : ℝ) ^ (2 * (N + 2)) *
            (n : ℝ) ^ (2 * (t * (N + 2))) := hcombo
      _ ≤ K ^ (2 * (N + 1)) *
          (((2 : ℝ) * n) ^ (l + 1)) ^ (2 * (N + 2)) *
            (n : ℝ) ^ (2 * (t * (N + 2))) := by gcongr
      _ = C * (n : ℝ) ^ (A + 2 * (t * (N + 2))) := by
        rw [htwo, pow_add]
        dsimp [C]
        ring
  change (Q : ℝ) < (n : ℝ) ^ (2 + ε)
  by_contra hc
  push Not at hc
  have hcpow :
      (n : ℝ) ^ ((2 + ε) * (N + 2 : ℝ)) ≤ (Q : ℝ) ^ (N + 2) := by
    have hxpow : 0 ≤ (n : ℝ) ^ (2 + ε) := Real.rpow_nonneg (by positivity) _
    have hp := pow_le_pow_left₀ hxpow hc (N + 2)
    calc
      (n : ℝ) ^ ((2 + ε) * (N + 2 : ℝ)) =
          ((n : ℝ) ^ (2 + ε)) ^ (N + 2) := by
            simpa using Real.rpow_mul_natCast (show 0 ≤ (n : ℝ) by positivity) (2 + ε) (N + 2)
      _ ≤ (Q : ℝ) ^ (N + 2) := hp
  have hlower :
      (n : ℝ) ^ ((2 + ε) * (N + 2 : ℝ) + (2 * (D * (N + 1)) : ℕ)) ≤
        (Q : ℝ) ^ (N + 2) * (n : ℝ) ^ (2 * (D * (N + 1))) := by
    rw [Real.rpow_add (by positivity), Real.rpow_natCast]
    exact mul_le_mul_of_nonneg_right hcpow (by positivity)
  have hexp :
      ((A + 2 * (t * (N + 2)) : ℕ) : ℝ) + g ≤
        (2 + ε) * (N + 2 : ℝ) + (2 * (D * (N + 1)) : ℕ) := by
    have ht' : (t : ℝ) + l ≤ D := by exact_mod_cast ht
    dsimp [A, g]
    push_cast
    nlinarith [mul_nonneg (show (0 : ℝ) ≤ D - (t + l) by linarith)
      (show (0 : ℝ) ≤ N + 1 by positivity)]
  have hbase : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hpower :
      (n : ℝ) ^ (((A + 2 * (t * (N + 2)) : ℕ) : ℝ) + g) ≤
        (n : ℝ) ^ ((2 + ε) * (N + 2 : ℝ) + (2 * (D * (N + 1)) : ℕ)) :=
    Real.rpow_le_rpow_of_exponent_le hbase hexp
  have hbad :
      (n : ℝ) ^ (A + 2 * (t * (N + 2))) * (n : ℝ) ^ g ≤
        C * (n : ℝ) ^ (A + 2 * (t * (N + 2))) := by
    calc
      (n : ℝ) ^ (A + 2 * (t * (N + 2))) * (n : ℝ) ^ g =
          (n : ℝ) ^ (((A + 2 * (t * (N + 2)) : ℕ) : ℝ) + g) := by
            rw [Real.rpow_add (by positivity), Real.rpow_natCast]
      _ ≤ (n : ℝ) ^ ((2 + ε) * (N + 2 : ℝ) + (2 * (D * (N + 1)) : ℕ)) := hpower
      _ ≤ (Q : ℝ) ^ (N + 2) * (n : ℝ) ^ (2 * (D * (N + 1))) := hlower
      _ ≤ C * (n : ℝ) ^ (A + 2 * (t * (N + 2))) := hcombobound
  have hcancel : (n : ℝ) ^ g ≤ C := by
    have hfac : 0 < (n : ℝ) ^ (A + 2 * (t * (N + 2))) := by positivity
    apply (mul_le_mul_iff_left₀ hfac).mp
    simpa [mul_comm] using hbad
  exact (not_le_of_gt hCn) hcancel

end E935
