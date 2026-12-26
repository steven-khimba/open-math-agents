import Mathlib.Tactic
namespace AdjacentSquares1052

theorem common_modulus {K : Type*} [Field K] {a b q s : K}
    (hu : q+s ≠ 0) (hs : q^2=s^2) (hr : a*q=b) : a*s=b := by
  have he : q=s := by
    apply mul_right_cancel₀ hu
    linear_combination hs
  rwa [← he]

theorem square_collision {K : Type*} [Field K] [CharZero K] {x d a b t q s : K}
    (hx : x ≠ 0) (hl : x^2=t*a*(q+s))
    (hm : 2*x*d=t*(a*s+b)) (hb : a*s=b) :
    s*(x-d)=d*q := by
  rw [← hb] at hm
  apply mul_right_cancel₀ hx
  linear_combination s*hl - (q+s)/2*hm

theorem erased_factor {q c s d : ℕ} (hq : q.Prime)
    (hs : 0 < s) (hlt : s < q) (he : s*c=d*q) : q ∣ c := by
  have h : q ∣ s*c := by rw [he]; exact dvd_mul_left q d
  exact (hq.dvd_mul.mp h).resolve_left (Nat.not_dvd_of_pos_of_lt hs hlt)

theorem gap_residue {M b z y q : ℤ} (hy : q ∣ y+1)
    (hz : q ∣ z-1) (hm : z=M*y-b) : q ∣ M+b+1 := by
  have hd := dvd_sub (dvd_mul_of_dvd_right hy M) hz
  have he : M*(y+1)-(z-1)=M+b+1 := by rw [hm]; ring
  rw [he] at hd
  exact hd

theorem adjacent_positions {s d r pairs : ℕ}
    (hp : 2*s ≤ d+1+pairs) (hr : pairs ≤ r) :
    s ≤ (d+r+1)/2 := by omega

#print axioms common_modulus
#print axioms square_collision
#print axioms erased_factor
#print axioms gap_residue
#print axioms adjacent_positions
end AdjacentSquares1052
