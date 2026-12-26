import Mathlib.Tactic
namespace SkipPayments1052

theorem forward (σ l σ' l' b w h bin : ℝ)
    (count : σ' ≤ σ + (h + b - w - bin) - h)
    (localBound : l' ≤ l + bin) :
    σ' + l' ≤ σ + l + (b - w) := by linarith

theorem reverseSum (n : ℕ) (σ b D : ℕ → ℝ)
    (step : ∀ i < n, σ (i+1) ≤ σ i + b (i+1) - (b i - D i + D (i+1))) :
    σ n ≤ σ 0 + b n - b 0 + D 0 - D n := by
  induction n with
  | zero => simp
  | succ n ih =>
    linarith [ih (fun i hi => step i (by omega)), step n (by omega)]

theorem positiveTail (s j last l Dt Dj Dn : ℝ)
    (forwardBound : s ≤ j - l + Dt - Dj)
    (reverseBound : 0 ≤ s + last - j + Dj - Dn)
    (small : last - Dn < l) : 0 < Dt := by linarith

theorem gap (b e r : ℝ) (whole : r ≤ e*b) :
    r - (e-1)*b = b - (e*b-r) ∧ r - (e-1)*b ≤ b := by
  constructor <;> linarith

theorem exceptions (m rank d : ℕ) (independent : m ≤ rank + d)
    : m - rank ≤ d := by omega

#print axioms forward
#print axioms reverseSum
#print axioms positiveTail
#print axioms gap
#print axioms exceptions
end SkipPayments1052
