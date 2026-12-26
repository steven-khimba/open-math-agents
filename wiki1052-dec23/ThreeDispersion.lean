import Mathlib.Tactic
namespace ThreeDispersion1052

-- Recovery of the power of 3 from the order congruence.
theorem recover (u k d H t : ℕ) (hk : 0 < k)
    (hu' : u ≤ 3*(2*k+1)) (ht : t ≤ 2)
    (eq : t*H*u = 1+k*d) : d ≤ 18*H := by
  have bound : u ≤ 9*k := by omega
  have h := Nat.mul_le_mul (Nat.mul_le_mul_right H ht) bound
  rw [eq] at h
  have le : k*d ≤ k*(18*H) := by nlinarith
  exact Nat.le_of_mul_le_mul_left le hk

-- Dropping one index above 1 costs at most two thirds of the weight.
theorem one_loss (J j : ℕ) (hj : 2 ≤ j) (h : j ≤ J) :
    6*j ≤ 2*(J*(J+1)) := by nlinarith

-- Combine a bound on the first index with the summed bound.
theorem block (a b c d : ℝ) (ha : b ≤ a+c) (hb : d ≤ a+c) :
    max b d ≤ a+c := max_le ha hb

#print axioms recover
#print axioms one_loss
end ThreeDispersion1052
