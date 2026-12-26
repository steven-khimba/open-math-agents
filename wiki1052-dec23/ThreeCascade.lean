import Mathlib.Tactic
namespace ThreeCascade1052

-- A simple first power has to lift to avoid a second supplier of 5.
theorem force (p e d k : ℕ) (hd : e = d*k)
    (simple : ¬ p ∣ k → False) : p ∣ e := by
  have hk : p ∣ k := by by_contra h; exact simple h
  rw [hd]
  exact dvd_mul_of_dvd_right hk d

theorem separation (A R u : ℝ) (hu : 0 < u) (ha : 1 ≤ A)
    (hr : u < |R-1|) (he : |A-R| ≤ u/2) : u/2 < A-1 := by
  rw [abs_le] at he
  rcases lt_abs.mp hr with h|h <;> linarith

theorem count (n s : ℕ) (h : 2^1080 ≤ n+2161) (hs : s ≤ 2^538) :
    (2*s)^2 < n := by
  have hc : (2*s)^2 ≤ (2*2^538 : ℕ)^2 :=
    Nat.pow_le_pow_left (Nat.mul_le_mul_left 2 hs) 2
  have ht : (2*2^538 : ℕ)^2 + 2161 < 2^1080 := by decide +kernel
  omega

#print axioms force
#print axioms separation
#print axioms count
end ThreeCascade1052
