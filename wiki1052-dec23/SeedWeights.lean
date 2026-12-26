import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SeedWeights1052

theorem cheap (N x : ℕ) (h : 1 < x) (m : x % N = 1 ∨ x % N = N-1) :
    N-1 ≤ x := by
  by_contra! h'
  rw [Nat.mod_eq_of_lt (by omega : x < N)] at m
  omega

theorem forbidden (p h q u : ℕ) (hp : p % 3 ≠ 0)
    (row : p+1 = 2*h) (eq : h = q*u)
    (hq : q % 3 = 2) (hu : u % 3 = 1) : False := by
  have a : h % 3 = 2 := by rw [eq, Nat.mul_mod, hq, hu]
  omega

theorem oddCost (q : ℕ) (hq : 127 ≤ q) :
    25^3 * (q+1) ≤ q^3 := by
  have a := Nat.mul_le_mul_right q (show 127^2 ≤ q^2 by nlinarith)
  nlinarith

theorem evenCost (q : ℕ) (hq : 37 ≤ q) :
    25^2 * 2 ≤ q^2 := by nlinarith

#print axioms cheap
#print axioms forbidden
#print axioms oddCost
#print axioms evenCost
end SeedWeights1052
