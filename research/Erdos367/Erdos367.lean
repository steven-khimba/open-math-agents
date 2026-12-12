import Input935
import Transfer367
import Bridge367

/-! Erdős problem 367, part (i). The power bound uses the proved part (i)
of #935. The final asymptotic conversion is @Oceanswave's R2.H1. -/
open Filter Asymptotics
namespace Erdos367

theorem integer_bound : OMA.R_Erdos367_erdos_367_parts_i_R2.H2 :=
  power_bound Erdos935.erdos_935.parts.i

theorem erdos_367.parts.i : ∀ k : ℕ, 1 ≤ k →
    ∃ e : ℕ → ℝ, e =o[atTop] (1 : ℕ → ℝ) ∧
      ∀ᶠ n in atTop, ((∏ m ∈ Finset.Ico n (n + k), B 2 m : ℕ) : ℝ) ≤
        (n : ℝ) ^ (2 + e n) :=
  OMA.bridge367 integer_bound

#print axioms Erdos935.erdos_935.parts.i
#print axioms product_bound
#print axioms integer_bound
#print axioms erdos_367.parts.i
end Erdos367
