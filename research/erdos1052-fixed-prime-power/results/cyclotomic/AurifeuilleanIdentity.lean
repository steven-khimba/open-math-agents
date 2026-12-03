import Mathlib

namespace Erdos1052

/-- Sophie Germain factorization at the powers of two used by the binary seed. -/
theorem aurifeuillean_factorization (h : ℕ) :
    ((2 : ℤ) ^ (2 * h + 1) + 1 - 2 ^ (h + 1)) *
        (2 ^ (2 * h + 1) + 1 + 2 ^ (h + 1)) =
      2 ^ (2 * (2 * h + 1)) + 1 := by
  have h₁ : (2 : ℤ) ^ (2 * h + 1) = 2 * (2 ^ h) ^ 2 := by
    rw [pow_add, mul_comm 2 h, pow_mul, pow_one, mul_comm]
  have h₂ : (2 : ℤ) ^ (h + 1) = 2 * 2 ^ h := by
    rw [pow_add, pow_one, mul_comm]
  have h₃ : (2 : ℤ) ^ (2 * (2 * h + 1)) = (2 ^ (2 * h + 1)) ^ 2 := by
    rw [mul_comm 2 (2 * h + 1), pow_mul]
  rw [h₃, h₁, h₂]
  ring

/-- The four residue classes used to pass from the Aurifeuillean factors
at an odd exponent to the two factors at an odd multiple. -/
theorem aurifeuillean_four_residues {R : Type*} [CommRing R]
    (x : R) (hx : x ^ 2 = -1) (k : ℕ) :
    x ^ (8 * k + 1) + 1 = (x + 1) * x ^ (4 * k) ∧
    x ^ (8 * k + 3) + 1 = -(x + 1) * x ^ (4 * k + 1) ∧
    x ^ (8 * k + 5) + 1 = -(x + 1) * x ^ (4 * k + 2) ∧
    x ^ (8 * k + 7) + 1 = (x + 1) * x ^ (4 * k + 3) := by
  have hx4 : x ^ 4 = 1 := by rw [show (4 : ℕ) = 2 * 2 by decide, pow_mul, hx]; ring
  have hx8 : x ^ 8 = 1 := by rw [show (8 : ℕ) = 4 * 2 by decide, pow_mul, hx4, one_pow]
  have hx3 : x ^ 3 = -x := by rw [pow_succ, hx]; ring
  have hx5 : x ^ 5 = x := by rw [pow_succ, hx4, one_mul]
  have hx7 : x ^ 7 = -x := by
    rw [show (7 : ℕ) = 4 + 3 by decide, pow_add, hx4, hx3, one_mul]
  simp only [pow_add, pow_mul x 8, pow_mul x 4, hx8, hx4, one_pow, one_mul,
    pow_one, hx3, hx, hx5, hx7]
  constructor
  · ring
  constructor
  · calc
      -x + 1 = -(x + 1) * x + (x ^ 2 + 1) := by ring
      _ = -(x + 1) * x := by rw [hx]; ring
  constructor
  · ring
  · calc
      -x + 1 = (x + 1) * -x + (x ^ 2 + 1) := by ring
      _ = (x + 1) * -x := by rw [hx]; ring

end Erdos1052

#print axioms Erdos1052.aurifeuillean_factorization
#print axioms Erdos1052.aurifeuillean_four_residues
