import Mathlib.Tactic
namespace PathDivisors1052

theorem reduced_divisor (P O S A R U V num den : ℕ)
    (tail : S = R + P*O*U) (total : A = P*O*V)
    (ratio : den*S = num*A) : P*O ∣ den*R := by
  rw [tail, total, mul_add] at ratio
  have h : P*O ∣ den*R + den*(P*O*U) := by
    rw [ratio]; exact dvd_mul_of_dvd_right (dvd_mul_right _ _) _
  exact (Nat.dvd_add_iff_left (dvd_mul_of_dvd_right (dvd_mul_right (P*O) U) den)).mpr h

theorem terminal_unique (P den S num x y : ℕ)
    (hp : 0 < P) (hn : 0 < num)
    (hx : den*S=num*(P*x)) (hy : den*S=num*(P*y)) : x=y := by
  exact Nat.eq_of_mul_eq_mul_left hp (Nat.eq_of_mul_eq_mul_left hn (hx.symm.trans hy))

theorem prefix_next (R P O : ℕ) (h : R ≤ 2*P) (ho : 2 ≤ O) :
    R + P*O ≤ 2*(P*O) := by nlinarith

#print axioms reduced_divisor
#print axioms terminal_unique
#print axioms prefix_next
end PathDivisors1052

theorem PathDivisors1052.transition (P O den R M : ℕ)
    (h : den*R = P*O*M) : den*(R+P*O) = P*O*(den+M) := by
  rw [mul_add, h]; ring
#print axioms PathDivisors1052.transition
