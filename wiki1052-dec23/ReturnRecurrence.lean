import Mathlib

namespace Return1052

theorem path {P D R D' T : ℝ} (hP : 0 < P)
    (h : D*T-D' = (P+D)*R) :
    D*T/P - R = (D'+D*R)/P := by
  field_simp
  linarith

theorem step {a b d e c : ℝ} (g : 0 ≤ 2*b-d+c)
    (g' : 0 ≤ 2*d-e+c)
    (h : b-a ≤ (2*b-d+c) + max (2*b-d+c) (2*d-e+c) + 3) :
    e+c+1 ≤ 3*(b+c+1)+(a+c+1) := by
  have aux : max (2*b-d+c) (2*d-e+c) ≤ (2*b-d+c)+(2*d-e+c) :=
    max_le (by linarith) (by linarith)
  linarith

theorem growth (z : ℕ → ℝ) (r : ℝ)
    (hr : r^3 = 3*r + 1)
    (base : ∀ i : ℕ, i < 3 → z i ≤ 2*r^i*z 0)
    (stepBound : ∀ i : ℕ, z (i+3) ≤ 3*z (i+1) + z i) (n : ℕ) :
    z n ≤ 2*r^n*z 0 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases small : n < 3
    · exact base n small
    obtain ⟨i, hi⟩ : ∃ i : ℕ, n = i+3 := ⟨n-3, by omega⟩
    subst n
    calc
      z (i+3) ≤ 3*z (i+1) + z i := stepBound i
      _ ≤ 3*(2*r^(i+1)*z 0) + 2*r^i*z 0 := by
        linarith [ih (i+1) (by omega), ih i (by omega)]
      _ = 2*r^(i+3)*z 0 := by rw [pow_add r i 3, hr, pow_succ]; ring

#print axioms path
#print axioms step
#print axioms growth
end Return1052
