import Mathlib.Tactic
namespace VojtaJoint1052

-- The two divisibilities of the root field degree suffice.
theorem degree_eq (a b n : ℕ) (hcop : Nat.Coprime a b) (ha : a ∣ n)
    (hb : b ∣ n) (hn : 0 < n) (hle : n ≤ a*b) : n = a*b := by
  exact Nat.le_antisymm hle (Nat.le_of_dvd hn (hcop.mul_dvd_of_dvd_of_dvd ha hb))

-- The norm gives the odd part of the degree.
theorem odd_factor (u d n : ℕ) (h : Nat.Coprime u d) (hd : u ∣ d*n) :
    u ∣ n := h.dvd_of_dvd_mul_left hd

-- Evaluated coprime polynomials after clearing denominators.
theorem cancel_value (a b e f : ℕ) (h : Nat.Coprime a b)
    (hdiv : a*f ∣ b*e) : a ∣ e :=
  h.dvd_of_dvd_mul_left (dvd_trans (dvd_mul_right a f) hdiv)

-- One copy of a prime is free, all additional copies are bounded
-- by the number of unordered pairs of different occurrences.
theorem pair_charge (n : ℕ) : 2*(n-1) ≤ n*(n-1) := by
  by_cases hn : 2 ≤ n
  · exact Nat.mul_le_mul_right _ hn
  · have hh : n-1 = 0 := by omega
    simp [hh]

theorem two_levels {a seed first second loss : ℝ}
    (h : a-loss ≤ seed) (h1 : a-loss ≤ first) (h2 : seed-loss ≤ second) :
    2*a-3*loss ≤ first+second := by linarith

#print axioms degree_eq
#print axioms odd_factor
#print axioms cancel_value
#print axioms pair_charge
#print axioms two_levels
end VojtaJoint1052
