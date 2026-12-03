import Mathlib

namespace UnitaryBalance

/-- Halving a rounded-up integer quotient has the same effect as doubling
its denominator and rounding up once. -/
theorem exact_seed_ceil_halve (x d : ℕ) (hd : 0 < d) :
    ((x + d - 1) / d + 1) / 2 = (x + 2 * d - 1) / (2 * d) := by
  have hdiv : (x + d - 1) / d + 1 = (x + d - 1 + d) / d := by
    rw [Nat.add_div_right _ hd]
  rw [hdiv, Nat.div_div_eq_div_mul, Nat.mul_comm d 2]
  congr 1
  omega

/-- The first deficit crossing after a power near twice the denominator
gives a Mersenne quotient. The strict lower comparison in the crossing
rules out an exact multiple of the denominator. -/
theorem exact_seed_mersenne_quotient {x d y q : ℕ}
    (hd : 0 < d) (hq : 2 ≤ q) (hdy : d ≤ y) (hyd : y < 2 * d)
    (hxy : x + y = q * d) :
    (x + d - 1) / d = q - 1 := by
  apply Nat.div_eq_of_lt_le
  · have hlower : (q - 1) * d = q * d - d := by
      rw [Nat.sub_mul, Nat.one_mul]
    rw [hlower]
    omega
  · have hsucc : q - 1 + 1 = q := by omega
    rw [hsucc]
    omega

end UnitaryBalance

#print axioms UnitaryBalance.exact_seed_ceil_halve
#print axioms UnitaryBalance.exact_seed_mersenne_quotient
