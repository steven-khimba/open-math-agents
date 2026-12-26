import Mathlib.Data.Int.ModEq
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace BinaryDensity1052

theorem gap (M x y : ℤ) (h : x ≡ y [ZMOD M])
    (lo : -M < x-y) (hi : x-y < M) : x = y := by
  have hd := Int.modEq_iff_dvd.mp h
  obtain ⟨k, hk⟩ := hd
  have hm : 0 < M := by linarith
  rcases lt_trichotomy k 0 with a|a|a
  · have t := mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) hm.le
    linarith
  · rw [a, mul_zero] at hk
    linarith
  · have t := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) hm.le
    linarith

theorem noCarry (M x y : ℤ) (h : x ≡ y [ZMOD M])
    (a : -M < 2*x) (c : 0 < y) (d : 2*y < M)
    (e : x < y) : False := by
  have t := gap M x y h (by linarith) (by linarith)
  linarith

theorem room (j : ℕ) (hj : 16 ≤ j) :
    4*(8*j+4) < 2^j := by
  induction j, hj using Nat.le_induction with
  | base => norm_num
  | succ j _ ih =>
    rw [pow_succ]
    omega

#print axioms gap
#print axioms noCarry
#print axioms room
end BinaryDensity1052
