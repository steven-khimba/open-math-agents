import Mathlib.Tactic
namespace ReturnLayers1052

-- A rational prefix strictly below the target has an integer numerator gap.
theorem gap (a b c d : ℕ) (h : a*d < b*c) :
    a*d + 1 ≤ b*c := by omega

-- Even if the prefix lies on the other side the gap is still nonzero.
theorem two_sided (x y : ℕ) (h : x ≠ y) :
    x + 1 ≤ y ∨ y + 1 ≤ x := by omega

-- The cost of reaching a scale doubles at most once per retained vertex.
theorem reach (S : ℕ → ℝ) (L : ℝ)
    (init : S 0 = 0) (step : ∀ i, S (i+1) ≤ 2*S i + L) (n : ℕ) :
    S n + L ≤ 2^n * L := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    rw [pow_succ]
    linarith [step n]

-- A sign-independent separation after an odd denominator is cleared.
theorem parity_gap (x y u v : ℕ) (hu : Odd u)
    (h : x < y) : 2^x*u ≠ 2^y*v := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.succ_le_of_lt h)
  rw [hk, show x.succ + k = x + (1+k) by omega, pow_add, mul_assoc]
  intro eq
  have he := Nat.eq_of_mul_eq_mul_left (by positivity : 0 < 2^x) eq
  rw [pow_add, pow_one, mul_assoc] at he
  obtain ⟨j,hj⟩ := hu
  omega

#print axioms reach
#print axioms parity_gap
end ReturnLayers1052
