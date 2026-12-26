import Mathlib.Tactic
namespace PrimeReturn1052

-- The exceptional seed forces 6 to be a square modulo the index.
theorem square_six {R : Type*} [CommRing R] (z : R) (u : ℕ)
    (h : 2 * z^(2*u+1) = 1) :
    (2*z^(u+1))^2 = 2*z := by
  calc
    _ = (2 * z^(2*u+1)) * (2*z) := by
      rw [mul_pow, ← pow_mul, show (u+1)*2 = 2*u+1+1 by omega, pow_succ z (2*u+1)]
      ring
    _ = _ := by rw [h, one_mul]

-- The even-exponent candidate for t=2 is never prime.
theorem even_factor (u : ℕ) :
    (4:ℤ)*3^(2*u)-1 = (2*3^u-1)*(2*3^u+1) := by
  rw [mul_comm 2 u, pow_mul]
  ring

-- If 2 * 3^h = 1 in the residue field and 3^D=1,
-- the multiplicative order of 2 also divides D.
theorem common_period {R : Type*} [CommMonoid R] (x y : R) (h D : ℕ)
    (hxy : x * y^h = 1) (hy : y^D = 1) : x^D = 1 := by
  have he := congrArg (fun z : R => z^D) hxy
  simp only [mul_pow, ← pow_mul, mul_comm h D, pow_mul y D h, hy, one_pow, mul_one] at he
  exact he

-- Every exceptional root has the same exponent class.
theorem same_class (d i j : ℕ) (h : i < j)
    (hi : 2 * 3^i % d = 1 % d) (hj : 2 * 3^j % d = 1 % d) :
    3^(j-i) % d = 1 % d := by
  have eq : 2 * 3^j = (2 * 3^i) * 3^(j-i) := by
    rw [mul_assoc, ← pow_add, Nat.add_sub_of_le h.le]
  rw [eq, Nat.mul_mod, hi, ← Nat.mul_mod, one_mul] at hj
  exact hj

-- Counting distinct (binary exponent, ternary exponent) pairs.
theorem endpoint_bound {ι : Type} (s : Finset ι) (T : ℕ)
    (f : ι → Fin T × Fin T) (h : Set.InjOn f s) :
    s.card ≤ T^2 := by
  classical
  simpa [Finset.card_image_of_injOn h, sq] using Finset.card_le_univ (s.image f)

#print axioms square_six
#print axioms even_factor
#print axioms common_period
#print axioms same_class
#print axioms endpoint_bound
end PrimeReturn1052
