import Mathlib.Tactic

namespace ThreeFives1052

theorem constellation (p q r u : ℤ)
    (hq : q = 32*p-1) (hr : r = 32*q-1) (hu : u = 2*r-1) :
    r = 1024*p-33 ∧ u = 2048*p-67 := by
  constructor <;> linarith

theorem residues (p q r u : ℤ) (hp : p % 480 = 31)
    (hq : q = 32*p-1) (hr : r = 32*q-1) (hu : u = 2*r-1) :
    q % 480 = 31 ∧ r % 480 = 31 ∧ u % 480 = 61 := by omega

theorem peel_bound (a b k : ℕ) (hk : k ≤ 210)
    (ha : a ≤ b + 2*k) (hb : b ≤ 59) : a < 480 := by omega

theorem block_cap (x y r : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hr : 0 ≤ r) :
    min (x+y) r ≤ min x r + min y r := by
  rcases le_total x r with a|a
  · rw [min_eq_left a]
    rcases le_total y r with b|b
    · rw [min_eq_left b]
      exact min_le_left _ _
    · rw [min_eq_right b]
      linarith [min_le_right (x+y) r]
  · rw [min_eq_right a]
    linarith [min_le_right (x+y) r, le_min hy hr]

#print axioms constellation
#print axioms residues
#print axioms peel_bound
#print axioms block_cap
end ThreeFives1052
