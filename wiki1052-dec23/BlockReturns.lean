import Mathlib.Tactic
namespace BlockReturns1052

theorem fork (x y : ℤ) :
    2*(x-1)*(y-1)-1-1 = 2*(x*y-x-y) := by ring

theorem chain (x y : ℤ) :
    2*(2*y*(x-1)-1)-1-1 = 4*(x*y-y-1) := by ring

theorem power_lift (z r : ℤ) (n : ℕ) :
    r^2 ∣ (1+z*r)^n - 1 - n*z*r := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    obtain ⟨k,h⟩ := ih
    refine ⟨k*(1+z*r)+n*z^2, ?_⟩
    linear_combination (1+z*r)*h

theorem sum_lift (z r : ℤ) (u v : ℕ)
    (h : r^2 ∣ (1+z*r)^u+(1+z*r)^v-2) :
    r^2 ∣ z*r*(u+v : ℤ) := by
  have a := dvd_sub (dvd_sub h (power_lift z r u)) (power_lift z r v)
  obtain ⟨k,hk⟩ := a
  refine ⟨k, ?_⟩
  linear_combination hk
#print axioms fork
#print axioms chain
#print axioms power_lift
#print axioms sum_lift
end BlockReturns1052
