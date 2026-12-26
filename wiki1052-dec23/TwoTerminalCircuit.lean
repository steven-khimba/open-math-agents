import Mathlib.Tactic
namespace TwoTerminalCircuit1052

theorem separate (x z u v : ℝ) (budget : u+v < x+z)
    (first : x ≤ u) (second : z ≤ v) : False := by linarith

theorem collision (m M S y : ℝ) (budget : S+y < m+M)
    (larger : M ≤ y) : S < m := by linarith

theorem single (m M x z i j y : ℝ) (pos : 0 < m)
    (bx : m ≤ x) (bz : m ≤ z) (first : 1 ≤ i) (second : 1 ≤ j)
    (loss : M+(i-1)*x+(j-1)*z ≤ y) (cap : y < M+m) :
    i < 2 ∧ j < 2 := by
  have a := mul_nonneg (sub_nonneg.mpr first) (show 0 ≤ x by linarith)
  have b := mul_nonneg (sub_nonneg.mpr second) (show 0 ≤ z by linarith)
  constructor
  · by_contra! h
    nlinarith
  · by_contra! h
    nlinarith

theorem parent (m M y s c b k : ℝ) (budget : y+s < M+m)
    (small : m ≤ M) (charged : M ≤ y) (base : y ≤ b)
    (nonneg : 0 ≤ c) (pos : 0 < m)
    (cost : c+(k-1)*b ≤ s) : k < 2 := by
  by_contra! h
  nlinarith

theorem commonInput (a b y m M : ℝ) (budget : a+b+y < m+M)
    (small : m ≤ M) (charged : M ≤ y)
    (overlap : y ≤ a+b) : False := by linarith

#print axioms separate
#print axioms collision
#print axioms single
#print axioms parent
#print axioms commonInput
end TwoTerminalCircuit1052
