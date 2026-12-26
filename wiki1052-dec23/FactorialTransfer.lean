import Mathlib.Tactic
namespace FactorialTransfer1052

-- A normalised layer near one after division by its cyclotomic factor.
theorem remove_factor (A F R K : ℝ) (hk : 1 ≤ K) (h : A = F*R)
    (ha : |A-1| ≤ 1/(16*K)) (hf : |F-1| ≤ 1/(16*K)) :
    |R-1| ≤ 1/(4*K) := by
  have hp : 0 < K := by linarith
  have hc : 1/(16*K) ≤ 1/2 := by rw [div_le_iff₀ (by positivity)]; linarith
  have hF : 1/2 ≤ F := by linarith [(abs_le.mp hf).1]
  have hw : F*|R-1| ≤ 1/(16*K) + 1/(16*K) := by
    rw [← abs_of_pos (show 0 < F by linarith), ← abs_mul, mul_sub, mul_one, ← h]
    have heu : |1-F| ≤ 1/(16*K) := by rw [abs_sub_comm]; exact hf
    exact (abs_sub_le A 1 F).trans (add_le_add ha heu)
  have hl := mul_le_mul_of_nonneg_right hF (abs_nonneg (R-1))
  have he : 1/(16*K)+1/(16*K) = (1:ℝ)/2*(1/(4*K)) := by field_simp; ring
  linarith

-- Width of the integer interval for J at centre x.
theorem interval (K J x : ℝ) (hk : 1 ≤ K) (hj : 0 < J)
    (h : |x/J-1| ≤ 1/(4*K)) : |x-J| ≤ x/(2*K) := by
  have hp : 0 < K := by linarith
  rw [div_sub_one (ne_of_gt hj), abs_div, abs_of_pos hj] at h
  have hx := (div_le_div_iff₀ hj (show 0 < 4*K by positivity)).mp h
  have hy := mul_le_mul_of_nonneg_left hk (abs_nonneg (x-J))
  rw [le_div_iff₀ (by positivity)]
  nlinarith [neg_le_abs (x-J)]

theorem distinct (i j : ℕ) (h : i.Coprime j) (hi : 1 < i) : i ≠ j := by
  rintro rfl
  simp [Nat.Coprime] at h
  omega

theorem cost (O J K : ℝ) (ho : 1 ≤ O) (hj : 1 ≤ J) (hk : 1 ≤ K)
    (alt : K ≤ O ∨ K^2 ≤ O*J) : K^2 ≤ O^2 * J := by
  rcases alt with a | b
  · nlinarith [mul_le_mul_of_nonneg_left hj (sq_nonneg O)]
  · have hp : 0 ≤ O*J := (sq_nonneg K).trans b
    nlinarith [mul_le_mul_of_nonneg_right ho hp]

#print axioms remove_factor
#print axioms interval
#print axioms distinct
#print axioms cost
end FactorialTransfer1052
