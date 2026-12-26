import Mathlib.Tactic
namespace LayerFork1052

-- The old and new rational approximations along a path.
theorem transfer (C X A P I O y t : ℚ)
    (hi : I ≠ 0) (ha : A ≠ 0) (hy : y ≠ 0)
    (hx : X+1 = t*O*P) :
    C*O*(I*P)/(A*I*(y/t)) = C*X/(A*y) + C/(A*y) := by
  field_simp
  rw [show X = t*O*P-1 by linarith]
  ring

-- The interval of uncertainty has just one integral possibility except
-- at the lower end where C=1, or at its multiple.
theorem rounded (C x n : ℕ) (hc : 0 < C) (h1 : n ≤ C*x)
    (h2 : C*x ≤ n+C) : C*x=n ∨ x=n/C+1 := by
  by_cases h : C*x=n
  · exact Or.inl h
  right
  have lt : n/C < x := (Nat.div_lt_iff_lt_mul hc).2 (by rw [mul_comm]; omega)
  have lo : x ≤ n/C+1 := by
    by_contra! h'
    have hlt : n < (n/C+1)*C := (Nat.div_lt_iff_lt_mul hc).1 (by omega)
    have hle := Nat.mul_le_mul_right C (show n/C+1+1 ≤ x by omega)
    rw [Nat.add_mul, one_mul, mul_comm x C] at hle
    omega
  omega

theorem factor (a : ℤ) :
    a^8-a+1 = (a^2-a+1)*(1+a^2*(a^3-1)*(a+1)) := by ring

theorem witness (a : ℤ) :
    1+a^2*(a^3-1)*(a+1) = (a^2-a+1)*(a^4+2*a^3+a^2-2*a-4)+(5-2*a) := by ring

theorem resultant (a : ℤ) :
    4*(a^2-a+1)+(2*a+3)*(5-2*a) = 19 := by ring

theorem square_test (a : ZMod 19) : (a^2)^2-a^2+1 ≠ 0 := by
  revert a
  decide

theorem coverage (x : ZMod 29) (hx : x ≠ 0) :
    ∃ j : Fin 28, (1:ZMod 29)+2^(j.val+1)*x=0 := by
  revert x
  decide

#print axioms transfer
#print axioms rounded
#print axioms factor
#print axioms witness
#print axioms resultant
#print axioms square_test
#print axioms coverage
end LayerFork1052
