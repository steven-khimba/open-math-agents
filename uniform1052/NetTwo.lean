import Mathlib
namespace Uniform1052

theorem two_children {u v : ℕ} (hu : 2 ≤ u) (hv : 4 ≤ v) :
    4*(u+v) ≤ 3*(u*v) := by
  have a : (0:ℤ) ≤ ((u:ℤ)-2)*((v:ℤ)-4) := mul_nonneg (by omega) (by omega)
  zify
  nlinarith

theorem add_child {u v s : ℕ} (hu : 4 ≤ u) (hv : 2 ≤ v) (hs : s ≤ u) :
    4*(s+v) ≤ 3*(u*v) := by
  have h := two_children hv hu
  rw [Nat.mul_comm v u] at h
  omega

theorem size_cut (s : ℕ) (hs : 6 ≤ s) : 6*s+2 ≤ 2^s := by
  induction s, hs using Nat.le_induction with
  | base => decide
  | succ n hn ih => rw [pow_succ]; omega

theorem derivative_gap {s q u d : ℕ} (hq : 17 ≤ q) (hs : 2^s ≤ u)
    (hu : u < 2*q) (hw : u < q+s) (hd : 4*d ≤ 3*u) : d+1 < q := by
  by_cases h : s < 6
  · omega
  · have := size_cut s (by omega)
    omega

#print axioms two_children
#print axioms add_child
#print axioms derivative_gap
end Uniform1052
