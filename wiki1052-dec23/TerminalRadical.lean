import Mathlib.Tactic
namespace TerminalRadical1052

theorem independent (y z e ty tz : ℝ)
    (bound : e*y+z ≤ y+e*y-ty+z-tz) : tz ≤ y-ty := by linarith

theorem onePole (g p l cost : ℝ)
    (genus : 0 ≤ g) (poles : 1 ≤ p) (pos : 0 < l) (pay : 0 < cost)
    (vojta : (2*g-2+p)*l + cost ≤ 0) :
    2*g+p < 2 ∧ cost ≤ l := by
  constructor
  · by_contra! h
    have := mul_nonneg (show 0 ≤ 2*g-2+p by linarith) pos.le
    linarith
  · have := mul_nonneg (show 0 ≤ 2*g-1+p by linarith) pos.le
    linarith

theorem rationalPoint (deg m q : ℕ) (l c : ℝ)
    (pos : 0 < l) (charge : c ≤ m*l) (half : deg*l < 2*c)
    (degree : m*q ≤ deg) (ge : 1 ≤ q) : q = 1 := by
  by_contra bad
  have large : 2 ≤ q := by omega
  have h : m*2 ≤ deg := (Nat.mul_le_mul_left m large).trans degree
  have r : (m:ℝ)*2 ≤ deg := by exact_mod_cast h
  nlinarith [mul_le_mul_of_nonneg_right r pos.le]

theorem exhaust (b c s : ℝ) (nonneg : c ≤ b) (other : 0 ≤ s)
    (total : b-c+s ≤ c) (small : b < 2*c → c ≤ s) :
    (b = 2*c ∧ s = 0) ∨ (b = c ∧ s = c) := by
  by_cases h : b < 2*c
  · have := small h
    right
    constructor <;> linarith
  · left
    constructor <;> linarith

theorem third (c y r : ℝ) (full : y = c) (cost : y+r ≤ c)
    (pos : 0 < r) : False := by linarith

#print axioms independent
#print axioms onePole
#print axioms rationalPoint
#print axioms exhaust
#print axioms third
end TerminalRadical1052
