import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Growth

-- D is the unreduced shortfall numerator, U the unreduced abundance numerator.
theorem defect_update (x U V E E' : ℕ) (h : U + E = V)
    (h' : U*(x+1) + E' = V*x) : E*x = U+E' := by
  rw [← h] at h'
  nlinarith

theorem overlap (x U E E' g : ℕ) (h : E*x = U+E')
    (hu : g ∣ U) (hx : g ∣ x+1) : g ∣ E+E' := by
  have hd : g ∣ E*(x+1) := dvd_mul_of_dvd_right hx E
  rw [mul_add,mul_one,h,add_assoc] at hd
  rw [add_comm]
  exact (Nat.dvd_add_iff_right hu).mpr hd

theorem internal (x U V E' g : ℕ) (h : U*(x+1) + E' = V*x)
    (hv : g ∣ V) (hx : g ∣ x+1) : g ∣ E' := by
  have hd : g ∣ U*(x+1)+E' := h.symm ▸ (dvd_mul_of_dvd_left hv x)
  exact (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hx U)).mpr hd

theorem overlap_cap (x U E E' g : ℕ) (h : E*x = U+E')
    (hu : g ∣ U) (hx : g ∣ x+1) (he : 0 < E) : g ≤ E+E' :=
  Nat.le_of_dvd (by omega) (overlap x U E E' g h hu hx)

theorem group_slow (i : ℕ) (hi : 2 ≤ i) :
    4*(i+1) ≤ 3*2^i ∧ 4*(i*(i+1)+8) ≤ 24*2^i := by
  induction i, hi using Nat.le_induction with
  | base => decide
  | succ i hi ih =>
    rw [pow_succ]
    constructor
    · omega
    · nlinarith [ih.1, ih.2]

#print axioms defect_update
#print axioms overlap
#print axioms internal
#print axioms overlap_cap
#print axioms group_slow
end Growth

namespace Growth
theorem reuse (m : ℕ) : (m+1)*2^m ≤ 2*3^m := by
  induction m with
  | zero => decide
  | succ m ih =>
    by_cases h : m = 0
    · subst m; decide
    rw [pow_succ, pow_succ]
    have hm : 2^m ≤ m * 2^m := by
      simpa using Nat.mul_le_mul_right (2^m) (show 1 ≤ m by omega)
    nlinarith

theorem charge (m h e : ℕ) (hpay : h*3^m ≤ e*2^m) :
    (m+1)*h ≤ 2*e := by
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^m by positivity)
  calc
    _ = h*((m+1)*2^m) := by ring
    _ ≤ h*(2*3^m) := Nat.mul_le_mul_left h (reuse m)
    _ = 2*(h*3^m) := by ring
    _ ≤ 2*(e*2^m) := Nat.mul_le_mul_left 2 hpay
    _ = _ := by ring

theorem collision (U V x E E' g : ℕ)
    (h : U + E = V) (h' : U*(x+1) + E' = V*x)
    (he : 0 < E) (hu : g ∣ U) (hx : g ∣ x+1)
    (large : E+E' < g) : False :=
  (Nat.not_lt_of_ge (overlap_cap x U E E' g (defect_update x U V E E' h h') hu hx he)) large

#print axioms reuse
#print axioms charge
#print axioms collision
end Growth

namespace Growth
theorem overhead (i : ℕ) (hi : 2 ≤ i) :
    4*((i+1)*(i+2)+8) ≤ 7*(i*(i+1)+8) := by
  nlinarith [Nat.mul_le_mul_right i hi]

theorem slowdown (i : ℕ) (hi : 2 ≤ i) :
    (i+1)*4^i ≤ 7^i ∧ (i*(i+1)+8)*4^i ≤ 8*7^i := by
  induction i, hi using Nat.le_induction with
  | base => decide
  | succ i hi ih =>
    rw [pow_succ,pow_succ]
    constructor
    · have h := Nat.mul_le_mul_right (4^i) (show 4*(i+2) ≤ 7*(i+1) by omega)
      nlinarith [ih.1]
    · have h := Nat.mul_le_mul_right (4^i) (overhead i hi)
      nlinarith [ih.2]
#print axioms slowdown
end Growth
