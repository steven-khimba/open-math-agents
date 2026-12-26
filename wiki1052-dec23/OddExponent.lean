import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace OddExponent1052

theorem difference (a b u v : ℤ) :
    (a*u-b*v) = (a-b)*u + b*(u-v) := by ring

theorem odd_step (x y u v : ℤ) (hx : x % 2 = 1) (hy : y % 2 = 1)
    (hu : u % 2 = 1) (hv : v % 2 = 0) : (x*u+y*v)%2=1 := by
  rw [Int.add_emod, Int.mul_emod, Int.mul_emod y, hx, hy, hu, hv]
  norm_num

theorem bound (l B K : ℕ) (hl : 1 < l) (hk : l+1 ≤ K)
    (hb : B ∣ l+1) (h : K ≤ B) : l+1 = B := by
  have t := Nat.le_of_dvd (by omega : 0 < l+1) hb
  omega

theorem exceptional : (3^9+1:ℕ) = 4*7*19*37 ∧ (3^3+1:ℕ) = 4*7 := by
  norm_num

#print axioms difference
#print axioms odd_step
#print axioms bound
#print axioms exceptional
end OddExponent1052
