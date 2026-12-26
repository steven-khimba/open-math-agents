import Mathlib.Tactic
namespace BinaryLifts1052

theorem residue_counts (even odd a b : ℕ) (h : odd ≤ even) (h' : b ≤ a) :
    even*b + odd*a ≤ even*a + odd*b := by
  nlinarith [Nat.mul_le_mul_right (a-b) h, Nat.mul_sub even a b, Nat.mul_sub odd a b,
    Nat.sub_add_cancel h']

theorem local_counts (j : ℕ) :
    j / 2 ≤ 1 + (j+1)/2 := by omega

theorem lower_bound (k : ℕ) (h : k%2=0) (h2 : k%4 ≠ 2)
    (h4 : k%8 ≠ 4) (h8 : k%16 ≠ 8) : 16 ∣ k := by omega

theorem q41 : 41^2+1 = 2*29^2 := by norm_num
theorem collisions : 10169^2 % 37 = 36 ∧ 10169^4 % 73 = 72 ∧
    10169^8 % 17 = 16 := by norm_num

theorem gap : 2^1999 > (4007 : ℕ) + (4*2^988)^2 := by decide +kernel

#print axioms residue_counts
#print axioms local_counts
#print axioms lower_bound
#print axioms q41
#print axioms collisions
#print axioms gap
end BinaryLifts1052
