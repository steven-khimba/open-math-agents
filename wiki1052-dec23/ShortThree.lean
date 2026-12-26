import Mathlib.Tactic
namespace ShortThree1052

theorem parity_gain (fresh : ℕ) (positive : 0 < fresh) (even : fresh % 2 = 0) :
    2 ≤ fresh := by omega

theorem no_return (child source : ℕ) (hlt : child < source)
    (hchild : 1 < child) (hp : source ∣ (child+1)/2) : False := by
  have := Nat.le_of_dvd (show 0 < (child+1)/2 by omega) hp
  omega

theorem spill (u s : ℕ) (h : 2^1194 ≤ 2389+u+4*s^2)
    (hs : s ≤ 2^588) : 2^1193 < u := by
  have hc : s^2 ≤ (2^588 : ℕ)^2 := Nat.pow_le_pow_left hs 2
  have ht : 2389+2^1193+4*(2^588 : ℕ)^2 < 2^1194 := by decide +kernel
  omega

#print axioms parity_gain
#print axioms no_return
#print axioms spill
end ShortThree1052
