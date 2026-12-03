import Mathlib

namespace UnitaryBalance

/-- Two nested carries give a quadratic identity after the first
coefficient comparison has been divided by the inner dyadic shift. -/
theorem fermat_nested_carry_quadratic {F H G X Y m n z : ℤ}
    (hF : F ≠ 0) (hA : G * F = X * Y + n)
    (hfirst : H * Y = F * n - z) (hsecond : H * n + F * m = z * X) :
    n ^ 2 + m * Y = z * G := by
  apply mul_left_cancel₀ hF
  linear_combination Y * hsecond - n * hfirst - z * hA

/-- A fixed power of the outer carry compares with a power of two
modulo every complementary Fermat divisor. -/
theorem fermat_outer_carry_seventh {R : Type*} [CommRing R] {x m : R} {b E : ℕ}
    (hcarry : m * x ^ b = 1) (hseed : x ^ E = -1) :
    m ^ 7 * x ^ (7 * b) = x ^ (2 * E) := by
  calc
    m ^ 7 * x ^ (7 * b) = (m * x ^ b) ^ 7 := by
      rw [mul_pow, ← pow_mul, Nat.mul_comm b 7]
    _ = 1 := by rw [hcarry, one_pow]
    _ = x ^ (2 * E) := by rw [Nat.mul_comm, pow_mul, hseed]; norm_num

/-- The two divisibility comparisons bound the sum of the marked shifts
after splitting at the possible orderings of the exponents. -/
theorem fermat_nested_shift_linear_budget {E a b beta : ℤ}
    (_hE : 16 ≤ E) (ha : 2*a < E) (hside : a+2*b ≤ E+1)
    (hfirst : 4*a+3*b ≤ 2*E+8)
    (hsmall : beta<a → b≤5)
    (hbig : 2*a≤beta → 6*a+5*b≤3*E+9)
    (hmiddle : a≤beta → beta≤2*a → 3*b≤E+9) :
    12*(a+b) ≤ 7*E+36 := by
  by_cases h : beta < a
  · have := hsmall h
    omega
  by_cases h' : 2*a ≤ beta
  · have := hbig h'
    omega
  · have := hmiddle (by omega) (by omega)
    omega

end UnitaryBalance

#print axioms UnitaryBalance.fermat_nested_carry_quadratic
#print axioms UnitaryBalance.fermat_outer_carry_seventh

#print axioms UnitaryBalance.fermat_nested_shift_linear_budget
