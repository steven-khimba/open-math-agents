import Mathlib

namespace UnitaryBalance

/-- On the bounded positive branch of the core-root quadratic, a positive
polynomial residual gives a strict lower estimate and at most doubles. -/
theorem rootChargeCatalanComparison {z W P ε : ℝ} (hz : 0 ≤ z)
    (hzsmall : z ≤ 1 / 7) (hW : 0 ≤ W) (hWmax : W ≤ 5)
    (hP : 0 ≤ P) (hPmax : P ≤ 5) (hε : 0 ≤ ε)
    (heq : W = (1 + z * W) ^ 2 + ε)
    (hres : 0 < (1 + z * P) ^ 2 - P) :
    0 < W - P ∧ W - P ≤ 2 * ((1 + z * P) ^ 2 - P + ε) := by
  let c := z * (2 + z * (W + P))
  have hc : c ≤ 1 / 2 := by
    calc
      c ≤ (1 / 7 : ℝ) * (2 + (1 / 7 : ℝ) * (5 + 5)) := by
        dsimp [c]
        gcongr
      _ ≤ 1 / 2 := by norm_num
  have he : (W - P) * (1 - c) = (1 + z * P) ^ 2 - P + ε := by
    calc
      (W - P) * (1 - c) = W - (1 + z * W) ^ 2 + ((1 + z * P) ^ 2 - P) := by
        dsimp [c]
        ring
      _ = (1 + z * P) ^ 2 - P + ε := by linarith
  have hpos : 0 < W - P := by
    have := show 0 < (W - P) * (1 - c) by rw [he]; linarith
    exact pos_of_mul_pos_left this (by linarith)
  refine ⟨hpos, ?_⟩
  have hle := mul_le_mul_of_nonneg_left (show 1 / 2 ≤ 1 - c by linarith) hpos.le
  linarith

/-- The fourth-order Catalan approximation, with an explicit positive error. -/
theorem rootChargeCatalanFourth {z W ε : ℝ} (hz : 0 < z)
    (hzsmall : z ≤ 1 / 7) (hW : 0 ≤ W) (hWmax : W ≤ 5) (hε : 0 ≤ ε)
    (heq : W = (1 + z * W) ^ 2 + ε) :
    let P := 1 + 2*z + 5*z^2 + 14*z^3
    0 < W - P ∧ W - P ≤ 1014*z^4 + 2*ε := by
  dsimp only
  let P := 1 + 2*z + 5*z^2 + 14*z^3
  change 0 < W - P ∧ W - P ≤ _
  have hP : 0 ≤ P := by dsimp [P]; positivity
  have hPmax : P ≤ 5 := by
    dsimp [P]
    have h2 := pow_le_pow_left₀ hz.le hzsmall 2
    have h3 := pow_le_pow_left₀ hz.le hzsmall 3
    nlinarith
  have hpoly : (1 + z * P) ^ 2 - P =
      z^4 * (42 + 48*z + 81*z^2 + 140*z^3 + 196*z^4) := by
    dsimp [P]
    ring
  have hres : 0 < (1 + z * P) ^ 2 - P := by
    rw [hpoly]
    positivity
  obtain ⟨hpos, hupper⟩ :=
    rootChargeCatalanComparison hz.le hzsmall hW hWmax hP hPmax hε heq hres
  refine ⟨hpos, hupper.trans ?_⟩
  have h1 : z ≤ 1 := by linarith
  have hp (n : ℕ) : z ^ n ≤ 1 := by
    simpa using pow_le_pow_left₀ hz.le h1 n
  have hcoeff : 42 + 48*z + 81*z^2 + 140*z^3 + 196*z^4 ≤ 507 := by
    linarith [hp 2, hp 3, hp 4]
  have hle := mul_le_mul_of_nonneg_left hcoeff (pow_nonneg hz.le 4)
  rw [hpoly]
  linarith

/-- The fifth-order Catalan approximation, with an explicit positive error. -/
theorem rootChargeCatalanFifth {z W ε : ℝ} (hz : 0 < z)
    (hzsmall : z ≤ 1 / 7) (hW : 0 ≤ W) (hWmax : W ≤ 5) (hε : 0 ≤ ε)
    (heq : W = (1 + z * W) ^ 2 + ε) :
    let P := 1 + 2*z + 5*z^2 + 14*z^3 + 42*z^4
    0 < W - P ∧ W - P ≤ 8322*z^5 + 2*ε := by
  dsimp only
  let P := 1 + 2*z + 5*z^2 + 14*z^3 + 42*z^4
  change 0 < W - P ∧ W - P ≤ _
  have hP : 0 ≤ P := by dsimp [P]; positivity
  have hPmax : P ≤ 5 := by
    dsimp [P]
    have h2 := pow_le_pow_left₀ hz.le hzsmall 2
    have h3 := pow_le_pow_left₀ hz.le hzsmall 3
    have h4 := pow_le_pow_left₀ hz.le hzsmall 4
    nlinarith
  have hpoly : (1 + z * P) ^ 2 - P =
      z^5 * (132 + 165*z + 308*z^2 + 616*z^3 + 1176*z^4 + 1764*z^5) := by
    dsimp [P]
    ring
  have hres : 0 < (1 + z * P) ^ 2 - P := by
    rw [hpoly]
    positivity
  obtain ⟨hpos, hupper⟩ :=
    rootChargeCatalanComparison hz.le hzsmall hW hWmax hP hPmax hε heq hres
  refine ⟨hpos, hupper.trans ?_⟩
  have h1 : z ≤ 1 := by linarith
  have hp (n : ℕ) : z ^ n ≤ 1 := by
    simpa using pow_le_pow_left₀ hz.le h1 n
  have hcoeff : 132 + 165*z + 308*z^2 + 616*z^3 + 1176*z^4 + 1764*z^5 ≤ 4161 := by
    linarith [hp 2, hp 3, hp 4, hp 5]
  have hle := mul_le_mul_of_nonneg_left hcoeff (pow_nonneg hz.le 5)
  rw [hpoly]
  linarith

/-- The two fifth-order spacings restore one or two terms of the remainder. -/
theorem rootChargeFifthCorrections (K L A B C D E : ℤ) :
    let R := K^10*L - K^8*A - 2*K^6*B - 5*K^4*C - 14*K^2*D - 42*E
    (K^2 ∣ R + 42*E) ∧ (K^4 ∣ R + 42*E + 14*K^2*D) := by
  dsimp only
  constructor
  · refine ⟨K^8*L - K^6*A - 2*K^4*B - 5*K^2*C - 14*D, ?_⟩
    ring
  · refine ⟨K^6*L - K^4*A - 2*K^2*B - 5*C, ?_⟩
    ring

end UnitaryBalance

#print axioms UnitaryBalance.rootChargeCatalanComparison
#print axioms UnitaryBalance.rootChargeCatalanFourth
#print axioms UnitaryBalance.rootChargeCatalanFifth
#print axioms UnitaryBalance.rootChargeFifthCorrections
