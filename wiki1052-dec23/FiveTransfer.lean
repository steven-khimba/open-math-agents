import Mathlib.Tactic
namespace FiveTransfer1052

theorem leftover (r n : ℕ) (hr : r%5=2 ∨ r%5=3)
    (h : r*n%5=1 ∨ r*n%5=4) : n%5=2 ∨ n%5=3 := by
  rw [Nat.mul_mod] at h
  rcases hr with a|a <;> rw [a] at h <;> omega

theorem quadratic_identity (x y s : ℤ) :
    (x^2+2*s*x+2)-(y^2+2*s*y+2)=(x-y)*(x+y+2*s) := by ring

theorem derivative_unit (x y s : ℤ) (hs : s=1 ∨ s= -1)
    (hxy : x%5=y%5) (hy : y%5=2 ∨ y%5=3) :
    (x+y+2*s)%5 ≠ 0 := by omega

theorem cost (d k z h : ℕ) (hk : 0 < k)
    (hu : z ∣ k+1) (he : 1+k*d ≤ 10*z*h) :
    d ≤ 20*h := by
  have ht := Nat.le_of_dvd (by omega : 0 < k+1) hu
  by_contra hn
  have h1 : 20*h < d := by omega
  have h2 := Nat.mul_lt_mul_of_pos_left h1 hk
  nlinarith [Nat.mul_le_mul_right h (show z ≤ 2*k by omega)]

#print axioms leftover
#print axioms quadratic_identity
#print axioms derivative_unit
#print axioms cost
end FiveTransfer1052
