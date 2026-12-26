import Mathlib.Tactic
namespace MersenneLift1052

theorem flip (w x u d : ℤ) (hw : w % 2 = 1) (hu : u % 2 = 1)
    (n : ℤ) (h : w - (1+x) = d*n) :
    ∃ m : ℤ, w*(1+d*u) - (1+x) = d*m ∧ m % 2 ≠ n % 2 := by
  refine ⟨n+w*u, ?_, ?_⟩
  · linear_combination h
  · rw [Int.add_emod, Int.mul_emod w, hw, hu]
    omega

theorem squareStep (u d : ℤ) (hu : u%2=1) (hd : d%2=0) :
    ∃ v : ℤ, (1+2*d*u)^2 = 1+4*d*v ∧ v%2=1 := by
  refine ⟨u+d*u^2, by ring, ?_⟩
  rw [Int.add_emod, Int.mul_emod d, hd, hu]
  norm_num

theorem exception (u : ℤ) (h : u%16=5)
    (c : u%16=1 ∨ u%16=15 ∨ u%16=3 ∨ u%16=13) : False := by omega

theorem twice (p q F : ℕ) (h : q ∣ p+1) (h' : q ∣ F)
    (prod : (p+1)*F = p^q+1) : q^2 ∣ p^q+1 := by
  rw [← prod, pow_two]
  exact Nat.mul_dvd_mul h h'

#print axioms flip
#print axioms squareStep
#print axioms exception
#print axioms twice
end MersenneLift1052
