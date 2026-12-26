import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Data.Nat.Basic

namespace PureExponent1052

-- x = p, a = p^(l-1), b = p^(m-1), c = p^((l-1)(m-1)).
theorem mixed (x a b c : ℤ) :
    (x*a*b*c+1)*(x+1) - (x*a+1)*(x*b+1) =
    x*a*b*(x+1)*(c-1) + x*(a-1)*(b-1) := by ring

theorem squareStep (l : ℕ) :
    (l+1)^2 - (l+1) = (l+1)*l := by
  have h : (l+1)^2 = (l+1)*l+(l+1) := by ring
  omega

theorem exactBit (u v d k : ℤ) (hu : u % 2 = 1) (hv : v % 2 = 0)
    (h : u + v = d*k) : k % 2 = 1 := by
  have e : (d*k)%2 = 1 := by rw [← h]; omega
  by_contra hn
  have z : k % 2 = 0 := by omega
  rw [Int.mul_emod, z] at e
  norm_num at e

theorem impossible (l m h : ℕ) (hm : m ≤ l)
    (hpow : 2^h ≤ m-1) (hdiv : l ∣ 2^h-1) (hp : 0 < h) : False := by
  have ht := Nat.lt_two_pow_self (n := h)
  have he := Nat.le_of_dvd (show 0 < 2^h-1 by omega) hdiv
  omega

#print axioms mixed
#print axioms squareStep
#print axioms exactBit
#print axioms impossible
end PureExponent1052
