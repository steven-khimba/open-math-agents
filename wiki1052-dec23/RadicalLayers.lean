import Mathlib.Tactic
namespace RadicalLayers1052

theorem derivativeCost (num den arch target loss base : ℝ)
    (height : num ≤ arch + den)
    (size : arch ≤ base + loss)
    (finite : den ≤ loss)
    (payments : target ≤ num + loss) :
    target ≤ base + 3*loss := by linarith

theorem ledger (seeds children returns omitted J total : ℝ)
    (first : 1 ≤ seeds) (second : J ≤ children) (third : J ≤ returns)
    (all : seeds + children + returns + omitted ≤ total) :
    1 + 2*J + omitted ≤ total := by linarith

theorem equalityCase (seeds children returns omitted J total : ℝ)
    (first : 1 ≤ seeds) (second : J ≤ children) (third : J ≤ returns)
    (all : seeds + children + returns + omitted ≤ total)
    (cut : 1 ≤ J) (rest : 0 ≤ omitted) (cap : total ≤ 3) :
    J = 1 ∧ omitted = 0 ∧ returns = J := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem terminal (b binary other slack : ℝ)
    (paid : binary + other ≤ b)
    (budget : b - (binary + other) ≤ slack)
    (tight : slack = 0) (odd : other = 0) :
    binary = b := by linarith

theorem rationalHeight (d t m a cofactor : ℝ) (rate : d*t = m*a)
    (small : cofactor = 0) : d*cofactor + |d*t-m*a| = 0 := by
  rw [small, rate, sub_self, abs_zero, mul_zero, add_zero]

#print axioms derivativeCost
#print axioms ledger
#print axioms equalityCase
#print axioms terminal
#print axioms rationalHeight
end RadicalLayers1052
