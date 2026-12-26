import Mathlib.Tactic
namespace AllRows1052

-- y initial copies, k additional copies, w copies retained after removing
-- the seed or a first nonseed copy. An odd total costs one payment to 3.
theorem charge (y k w : ℕ) (pos : 0 < y+k)
    (hw : w = if y = 0 then k-1 else k) :
    y%2 + k ≤ (y+k)%2 + w + min w 1 := by
  split at hw <;> omega

theorem cost (r w : ℕ) (hr : 9 ≤ r) :
    3^(w + min w 1) ≤ r^w := by
  calc
    _ ≤ 3^(2*w) := Nat.pow_le_pow_right (by decide) (by omega)
    _ = 9^w := by rw [pow_mul]; norm_num
    _ ≤ _ := Nat.pow_le_pow_left hr w

theorem five (w : ℕ) :
    5 * 3^(w + min w 1) ≤ 9 * 5^w := by
  cases w with
  | zero => decide
  | succ w =>
    rw [show w+1+min (w+1) 1 = w+2 by omega, pow_add, pow_succ (5:ℕ)]
    have h := Nat.pow_le_pow_left (show 3 ≤ 5 by decide) w
    linarith

#print axioms charge
#print axioms cost
#print axioms five
end AllRows1052
