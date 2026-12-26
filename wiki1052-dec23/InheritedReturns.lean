import Mathlib.Tactic
namespace InheritedReturns1052

theorem clip (initial actual extra : ℕ)
    (h : initial ∣ actual)  :
    initial * (actual / initial * extra) = actual * extra := by
  rw [← mul_assoc, Nat.mul_div_cancel' h]

theorem fourth_cost (x d c K : ℝ) (hx : 0 ≤ x) (hd : 0 < d)
    (hc : 1 ≤ c) (small : x ≤ 2*d)
    (bound : x ≤ K*(d^(3:ℕ)*c + (c:ℝ)^4) ^ (1/4:ℝ)) :
    x^4 ≤ (2*K^4+16)*d^3*c := by
  by_cases h : c ≤ d
  · have a : c^3 ≤ d^3 := pow_le_pow_left₀ (by linarith) h 3
    have b : c^4 ≤ d^3*c := by nlinarith [mul_le_mul_of_nonneg_right a (show 0 ≤ c by linarith)]
    have t := pow_le_pow_left₀ hx bound 4
    rw [mul_pow, ← Real.rpow_mul_natCast (by positivity : 0 ≤ d^3*c+c^4)] at t
    norm_num at t
    nlinarith [mul_le_mul_of_nonneg_left b (by positivity : 0 ≤ K^4),
      show 0 ≤ d^3*c by positivity]
  · have u := pow_le_pow_left₀ hx small 4
    have v := mul_le_mul_of_nonneg_left (le_of_not_ge h) (by positivity : 0 ≤ d^3)
    nlinarith [show 0 ≤ K^4*d^3*c by positivity]

#print axioms clip
#print axioms fourth_cost
end InheritedReturns1052
