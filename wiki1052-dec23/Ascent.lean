import Mathlib.Tactic
namespace Ascent1052

-- Residue of a prime-index quotient, with the factor of three cancelled.
theorem quotient (p : ℕ) (hp : p % 6 = 5) :
    ((2:ℕ)^p + 1) / 3 % 3 = 2 := by
  have he : p = 6 * (p / 6) + 5 := by omega
  have h : ∀ k : ℕ, (2:ℕ)^(6*k+5) % 9 = 5 := by
    intro k
    induction k with
    | zero => norm_num
    | succ k ih =>
      rw [show 6*(k+1)+5 = 6*k+5+6 by omega, pow_add, Nat.mul_mod, ih]
      norm_num
  have h' : (2:ℕ)^p % 9 = 5 := he.symm ▸ h (p/6)
  omega

theorem terminal_count (layers internal exits support : ℕ)
    (h : layers ≤ internal + exits)
    (hi : internal + 1 ≤ support) :
    layers + 1 ≤ support + exits := by omega

theorem five_residue (r : ℕ) (h3 : r % 3 = 1) (h8 : r % 8 = 3)
    (h5 : r % 5 = 4) : r % 120 = 19 := by omega

theorem single_base (r m : ℕ) (h5 : r % 5 = 4)
    (u : (r^(2*m+1)) % 5 = 1 ∨ (r^(2*m+1)) % 5 = 3) : False := by
  have h : ∀ k : ℕ, r^(2*k+1) % 5 = 4 := by
    intro k
    induction k with
    | zero => simpa using h5
    | succ k ih =>
      rw [show 2*(k+1)+1 = 2*k+1+2 by omega, pow_add, Nat.mul_mod, ih,
        pow_two, Nat.mul_mod r r, h5]
  have := h m
  omega
#print axioms quotient
#print axioms terminal_count
#print axioms five_residue
#print axioms single_base
end Ascent1052
