import Mathlib.Tactic

namespace MixedNine1052

theorem inverse_update (x z b k y t : ℕ)
    (hx : 2^k * x = z+b) (hy : 2^t*y = x+1) :
    2^(k+t)*y = z+(b+2^k) := by
  rw [pow_add, mul_assoc, hy, mul_add, hx]
  ring

theorem gap (n pre run m short : ℕ) (hn : n = pre + run + m + short)
    (hr : run < 1000000) (hs : short ≤ 59*(m+1))
    (h : (pre ≤ 142 ∧ m ≤ 132416) ∨ (pre ≤ 6 ∧ m ≤ 9451) ∨
         (pre ≤ 76 ∧ m ≤ 11566)) : n < 9000000 := by omega

theorem adjacent (n pre run m short : ℕ) (hn : n = pre + run + m + short)
    (hr : run < 1000000) (hs : short ≤ 59*(m+1))
    (hp : pre ≤ 76) (hm : m ≤ 11566) : n + 8661 < 1710000 := by omega

theorem triple (p q r t : ℕ) (hq : q+1 = 2^t*p) (hr : r+1 = 2*q) :
    r+3 = 2^(t+1)*p := by
  rw [pow_succ, mul_right_comm, ← hq]
  omega

theorem triple_mod (p q r : ℕ) (hp : p % 15 = 1)
    (hq : q+1 = 32*p ∨ q+1 = 512*p) (hr : r+1 = 2*q) :
    (q % 480 = 31 ∧ r % 960 = 61) ∨
    (q % 7680 = 511 ∧ r % 15360 = 1021) := by omega

#print axioms inverse_update
#print axioms gap
#print axioms adjacent
#print axioms triple
#print axioms triple_mod
end MixedNine1052
