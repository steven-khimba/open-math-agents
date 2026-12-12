import HallReduction
import OAI.NumberTheory.ABC.Main
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-!
# Weak Hall and a uniform bound for large inputs

Standalone integration and corollary by Steven Kearney with OpenAI Codex.
The abc theorem is due to OpenAI. The reduction and coprime triple proof
are due to @tox5tox5. See NOTICE and the links in HallReduction.lean.
-/

namespace Hall

/-- Weak Hall for all integer pairs, in the form used by Formal Conjectures. -/
theorem weak_hall_conjecture (ε : ℝ) (hε : 0 < ε) : HallConjectureExp (2⁻¹ - ε) :=
  OMA.R_Hall_weak_hall_conjecture_R2.main
    OAI.NumberTheory.ABC.abc.variants.lt_constant_mul
    OMA.proved_Hall_weak_hall_conjecture_R2_H2 ε hε

open Filter

/-- Beyond a threshold depending only on ε and A, any prescribed factor A
works simultaneously for all integer y with y² ≠ x³. -/
theorem eventual_gap (ε : ℝ) (hε : 0 < ε) (A : ℝ) :
    ∃ X : ℝ, ∀ x y : ℤ, X ≤ (|x| : ℝ) → y ^ 2 ≠ x ^ 3 →
      |y ^ 2 - x ^ 3| > A * (|x| : ℝ) ^ (2⁻¹ - ε) := by
  obtain ⟨C, hC, bound⟩ := weak_hall_conjecture (ε / 2) (by positivity)
  obtain ⟨B, hB⟩ := eventually_atTop.1
    ((tendsto_rpow_atTop (show 0 < ε / 2 by positivity)).eventually
      (eventually_ge_atTop (A / C)))
  refine ⟨max 1 B, ?_⟩
  intro x y hx hne
  obtain ⟨hx1, hxB⟩ := max_le_iff.mp hx
  have hx0 : 0 < (|x| : ℝ) := lt_of_lt_of_le zero_lt_one hx1
  have hA := (div_le_iff₀ hC).mp (hB _ hxB)
  calc
    A * (|x| : ℝ) ^ (2⁻¹ - ε)
        ≤ ((|x| : ℝ) ^ (ε / 2) * C) * (|x| : ℝ) ^ (2⁻¹ - ε) :=
      mul_le_mul_of_nonneg_right hA (by positivity)
    _ = C * (|x| : ℝ) ^ (2⁻¹ - ε / 2) := by
      rw [mul_comm _ C, mul_assoc, ← Real.rpow_add hx0]
      congr 2
      ring
    _ < _ := bound x y hne

end Hall
