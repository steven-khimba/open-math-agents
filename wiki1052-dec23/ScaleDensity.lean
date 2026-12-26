import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
namespace ScaleDensity1052

theorem powBound (d : ℕ) (hd : 32 ≤ d) :
    1024 * (d+2) ≤ 2^d := by
  induction d, hd using Nat.le_induction with
  | base => norm_num
  | succ d _ ih =>
    rw [pow_succ]
    omega

theorem scale (B J d : ℝ) (hj : 1 ≤ J) (hd : 32 ≤ d)
    (hb : 1024*(d+2)*J ≤ B) :
    (d+1)*J - 5*B/16 + 5*d/8 < -3 ∧
    (d+2)*J + 3*B/16 + d/8 + 1 < B := by
  constructor <;> nlinarith [mul_nonneg (show 0 ≤ d by linarith) (show 0 ≤ J-1 by linarith)]

theorem count (l D : ℝ) (hl : 0 ≤ l) (hd : 0 ≤ D)
    (hc : D*(D+1)-31*32 ≤ 192*l) :
    D ≤ 32 + 14*Real.sqrt l := by
  nlinarith [Real.sq_sqrt hl, Real.sqrt_nonneg l]


#print axioms powBound
#print axioms scale
#print axioms count
end ScaleDensity1052
