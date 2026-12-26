import Mathlib.Tactic

namespace AllRuns1052

-- Two squares linked by an even displacement cannot both be large.
theorem square_gap (u v d : ℤ) (hv : 0 ≤ v) (hd : 1 < d)
    (hu : d ≤ u) (he : v^2 = 1+d^2*(u^2-1)) : False := by
  have hp : d^2 ≤ d*u := by nlinarith
  have hl : v < d*u := by
    by_contra! h
    nlinarith [mul_self_le_mul_self (show 0 ≤ d*u by nlinarith) h]
  have hl' : v ≤ d*u-1 := by omega
  nlinarith [mul_self_le_mul_self hv hl']

-- Bounds on the numerator of an iterated affine substitution.
theorem compose {A B D c j : ℤ} (ha : 0 < A) (hd : 1 ≤ D)
    (hc : 2 ≤ c) (hj : 1 ≤ j) (hb : B+D ≤ A*D) :
    c*B+D+j*D ≤ (c*A)*(j*D) := by
  have h1 := mul_le_mul_of_nonneg_left hb (show 0 ≤ c by omega)
  have h2 := mul_le_mul_of_nonneg_right hc (show 0 ≤ D by omega)
  have h3 := mul_le_mul_of_nonneg_left (show 0 ≤ j*D-D by nlinarith)
      (show 0 ≤ c*A-1 by nlinarith)
  linarith

theorem fixed_point {A B D Q X Y : ℤ}
    (hq : A*D < Q) (ha : 1 ≤ A) (hd : 1 ≤ D)
    (hb : 0 ≤ B) (hbd : B+D ≤ A*D)
    (hxy : D*X = A*Y-B) (hx : Q ∣ X-1) (hy : Q ∣ Y-1) :
    A-B = D := by
  have hw : Q ∣ A-B-D := by
    rw [show A-B-D = D*(X-1)-A*(Y-1) by linarith]
    exact dvd_sub (dvd_mul_of_dvd_right hx D) (dvd_mul_of_dvd_right hy A)
  have hp : 0 < Q := by nlinarith
  have hl : -Q < A-B-D := by omega
  have hu : A-B-D < Q := by nlinarith
  obtain ⟨k,hk⟩ := hw
  have hk0 : k = 0 := by
    by_cases h : k ≥ 1
    · exfalso
      nlinarith
    by_cases he : k ≤ -1
    · exfalso
      nlinarith
    omega
  subst k
  linarith

theorem down_bound {x y j c R : ℚ} (h : c*y = j*x+1)
    (hj : 1 ≤ j) (hc : 2 ≤ c) (hr : 1 ≤ R)
    (hx : 0 < x ∧ x ≤ R) : 0 < y ∧ y ≤ j*R := by
  have hy : 0 < y := by nlinarith [hx.1]
  constructor
  · exact hy
  · nlinarith [hx.2, mul_le_mul_of_nonneg_left hx.2 (show 0 ≤ j by linarith)]

#print axioms square_gap
#print axioms compose
#print axioms fixed_point
#print axioms down_bound
end AllRuns1052
