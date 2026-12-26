import Mathlib.Tactic
namespace FourInputs1052

theorem slot (k : ℕ) : 2^(k+2) - 1 + 1 = 4 * (2:ℕ)^k := by
  rw [Nat.sub_add_cancel (by exact Nat.one_le_iff_ne_zero.mpr (by positivity) : 1 ≤ (2:ℕ)^(k+2)), pow_add]
  ring

theorem visits (m root exit : ℝ) (drift : exit = root / 2)
    (tail : exit = m + 2) : root = 2*(m+2) := by linarith

theorem powers (u left mid right : ℝ) (hu : 0 < u)
    (a : left ≤ mid) (b : mid ≤ right) (gap : right-left ≤ u^2*4) :
    (right-mid)/u ≤ 4*u ∧ (mid-left)/u ≤ 4*u := by
  constructor <;> apply (div_le_iff₀ hu).mpr <;> nlinarith

theorem amount (hs hr w : ℝ) (hs0 : 0 < hs)
    (outgoing : 49*hs ≤ 100*w) (incoming : 100*w ≤ 26*hr) :
    hs < hr := by linarith

#print axioms slot
#print axioms visits
#print axioms powers
#print axioms amount
end FourInputs1052
