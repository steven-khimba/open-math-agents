import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Nat.Prime.Basic

namespace SeedSuppliers1052

theorem residual_prime (p W K J e : ℕ) (hp : Nat.Prime p) (hW : 0 < W)
    (h : K*J = W*p^e) (hj : W < J) : p ∣ J := by
  induction e generalizing K with
  | zero =>
    simp at h
    have hk : 1 ≤ K := by
      by_contra! hzero
      have : K = 0 := by omega
      simp [this] at h
      omega
    nlinarith
  | succ e ih =>
    rw [pow_succ, ← mul_assoc] at h
    have hd : p ∣ K*J := by rw [h]; exact dvd_mul_left _ _
    rcases hp.dvd_mul.mp hd with hK|hJ
    · obtain ⟨b,hb⟩ := hK
      apply ih b
      apply Nat.mul_left_cancel hp.pos
      rw [← mul_assoc, ← hb, h, mul_comm p]
    · exact hJ

theorem survives (T D M f w g k j e : ℝ)
    (hd : 0 < D) (hf : f ≤ M-1)
    (ht : D*M-e ≤ T) (hg : T-1 < g) (hk : k ≤ D*f+1)
    (hj : g = k+j) (gap : w+e+2 ≤ D) : w < j := by
  nlinarith

theorem resultant_cost (P C R d tail : ℝ)
    (h : P ≤ d*(C+R)+d*R+1)
    (small : d*C+1 ≤ tail) (error : 4*(d*R) < P)
    (budget : 2*tail ≤ P) : False := by
  linarith

theorem count_trees (m k b t : ℝ) (hk : 0 < k)
    (sum : k*b ≤ m) (small : 4*m ≤ k*t) :
    t/4 ≥ b := by nlinarith

#print axioms residual_prime
#print axioms survives
#print axioms resultant_cost
#print axioms count_trees
end SeedSuppliers1052
