import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic

namespace TwoModuli1052

theorem deficit (x y z c g u δ : ℝ)
    (hy : 0 ≤ y) (hz : 0 ≤ z)
    (hc : 0 ≤ c) (hd : 0 ≤ δ) (hg : u ≤ 2*g)
    (hprev : y+z ≤ x+c)
    (hnear : u-x+2*y-z ≤ δ ∨ g+x-3*y+2*z ≤ δ) :
    u/2 - 2*c ≤ x+y+δ := by
  rcases hnear with h | h <;> linarith

theorem rate (s : ℝ) (hs : s^2 = 5) :
    (5+5*s)/4 < (1594/1000 : ℝ)^3 := by
  have b : s < 2237/1000 := by
    by_contra! h
    nlinarith
  linarith

theorem cube (s : ℝ) (hs : s^2 = 5) :
    ((1+s)/2)^3 - ((s-1)/2)^2/2 = (5+5*s)/4 := by
  have h : s^3 = 5*s := by rw [pow_succ, hs]
  linarith

#print axioms deficit
#print axioms rate
#print axioms cube
end TwoModuli1052
