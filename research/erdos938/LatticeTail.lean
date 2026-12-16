import Mathlib.Data.Nat.Squarefree
import Mathlib.Tactic.Ring

namespace E938.Lattice
-- Source: https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/oeis-a119242.lean#L140-L150 (via LTS Wiki)
private lemma squarefree_part_unique {a b u v : ℕ} (ha : 0 < a) (hb : 0 < b)
    (hu : Squarefree u) (hv : Squarefree v) (h : a ^ 2 * u = b ^ 2 * v) : u = v := by
  apply Nat.eq_of_factorization_eq hu.ne_zero hv.ne_zero
  intro p
  have he := congrArg (fun m : ℕ => m.factorization p) h
  simp only [Nat.factorization_mul (pow_ne_zero _ ha.ne') hu.ne_zero,
    Nat.factorization_mul (pow_ne_zero _ hb.ne') hv.ne_zero, Nat.factorization_pow,
    Finsupp.add_apply, Finsupp.smul_apply, nsmul_eq_mul] at he
  have hu1 := hu.natFactorization_le_one p
  have hv1 := hv.natFactorization_le_one p
  omega

/-- Distinct squarefree denominators give distinct dual frequencies after squaring.
Use the absolute values of the last coordinates of the plane normals. -/
theorem dual_separation {b c k j : ℕ} (hb : Squarefree b) (hc : Squarefree c)
    (hd : b ≠ c) (hk : 0 < k) (hj : 0 < j) :
    1 ≤ (k^2*c^3 - j^2*b^3) + (j^2*b^3 - k^2*c^3) := by
  have he : k^2*c^3 ≠ j^2*b^3 := by
    intro eq
    apply hd
    apply squarefree_part_unique (Nat.mul_pos hj (Nat.pos_of_ne_zero hb.ne_zero))
      (Nat.mul_pos hk (Nat.pos_of_ne_zero hc.ne_zero)) hb hc
    calc
      _ = j^2*b^3 := by ring
      _ = k^2*c^3 := eq.symm
      _ = _ := by ring
  omega

/-- Product of the two cleared conjugates, with r representing √D. -/
theorem norm_identity {K : Type*} [CommRing K] (b k p h D r : K)
    (hr : r^2 = D) :
    (b^3*(p*D^2+h*r)^2-k^2*D^4) * (b^3*(p*D^2-h*r)^2-k^2*D^4) =
    (b^3*(p^2*D^4+h^2*D)-k^2*D^4)^2 - (2*b^3*p*D^2*h)^2*D := by
  calc
    _ = (b^3*(p^2*D^4+h^2*r^2)-k^2*D^4)^2 - (2*b^3*p*D^2*h)^2*r^2 := by ring
    _ = _ := by rw [hr]

#print axioms dual_separation
#print axioms norm_identity
end E938.Lattice

namespace E938.Lattice
/-- In the cleared quadratic integer the irrational coefficient carries b³. -/
theorem coefficient {K : Type*} [CommRing K] (b k p h D r : K)
    (hr : r^2 = D) :
    b^3*(p*D^2+h*r)^2-k^2*D^4 =
    (b^3*(p^2*D^4+h^2*D)-k^2*D^4) + (2*D^2*b^3*p*h)*r := by
  calc
    _ = (b^3*(p^2*D^4+h^2*r^2)-k^2*D^4) + (2*D^2*b^3*p*h)*r := by ring
    _ = _ := by rw [hr]

theorem cube_divisor (b p h D : ℤ)
    (hb : b ≠ 0) (hp : p ≠ 0) (hh : h ≠ 0) (hD : D ≠ 0) :
    b^3 ∣ 2*D^2*b^3*p*h ∧ 2*D^2*b^3*p*h ≠ 0 := by
  constructor
  · exact ⟨2*D^2*p*h, by ring⟩
  · exact mul_ne_zero (mul_ne_zero (mul_ne_zero
      (mul_ne_zero (by decide) (pow_ne_zero 2 hD)) (pow_ne_zero 3 hb)) hp) hh

#print axioms coefficient
#print axioms cube_divisor
end E938.Lattice
