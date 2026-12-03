import Mathlib

open Polynomial Matrix

namespace UnitaryBalance

/-- A left kernel vector with a coordinate equal to one forces the determinant
to vanish, including over a residue ring that is not a field. -/
theorem det_eq_zero_of_left_kernel_one {R ι : Type*} [CommRing R] [Fintype ι]
    [DecidableEq ι] (A : Matrix ι ι R) (v : ι → R) (i : ι)
    (hi : v i = 1) (h : v ᵥ* A = 0) : A.det = 0 := by
  have h' : v ᵥ* (A * A.adjugate) = 0 := by
    rw [← Matrix.vecMul_vecMul, h, Matrix.zero_vecMul]
  rw [Matrix.mul_adjugate, Matrix.vecMul_smul, Matrix.vecMul_one] at h'
  simpa [hi] using congrFun h' i

/-- A common root modulo an integer forces that integer to divide the
resultant. No primality assumption on the modulus is required. -/
theorem dvd_resultant_of_dvd_evals (f g : ℤ[X]) {m n : ℕ} {r x : ℤ}
    (hf : f.natDegree ≤ m) (hg : g.natDegree ≤ n) (hdeg : m ≠ 0 ∨ n ≠ 0)
    (hfx : r ∣ f.eval x) (hgx : r ∣ g.eval x) :
    r ∣ f.resultant g m n := by
  obtain ⟨p, q, -, -, h⟩ := Polynomial.exists_mul_add_mul_eq_C_resultant f g hf hg hdeg
  have heval := congrArg (fun P : ℤ[X] => P.eval x) h
  simp only [eval_add, eval_mul, eval_C] at heval
  rw [← heval]
  exact dvd_add (dvd_mul_of_dvd_left hfx _) (dvd_mul_of_dvd_left hgx _)

end UnitaryBalance

#print axioms UnitaryBalance.det_eq_zero_of_left_kernel_one
#print axioms UnitaryBalance.dvd_resultant_of_dvd_evals
