import Mathlib.Tactic

namespace RawFour1052

theorem divide_product {x y z w k M : ℤ} (hx : k ∣ x) (hy : k ∣ y)
    (hz : k ∣ z) (hw : k ∣ w) (hk : M ∣ k*k)
    (hp : 2*M ∣ (1+2*x)*(1+2*y)*(1+2*z)*(1+2*w)-1) :
    M ∣ (1+x)*(1+y)*(1+z)*(1+w)-1 := by
  obtain ⟨a, rfl⟩ := hx
  obtain ⟨b, rfl⟩ := hy
  obtain ⟨c, rfl⟩ := hz
  obtain ⟨d, rfl⟩ := hw
  obtain ⟨v, hv⟩ := hk
  obtain ⟨f, hf⟩ := hp
  let h := a*b+a*c+a*d+b*c+b*d+c*d+3*k*(a*b*c+a*b*d+a*c*d+b*c*d)+7*k*k*a*b*c*d
  refine ⟨f-v*h, ?_⟩
  apply mul_left_cancel₀ (show (2 : ℤ) ≠ 0 by decide)
  dsimp [h]
  linear_combination hf - 2*(a*b+a*c+a*d+b*c+b*d+c*d+
    3*k*(a*b*c+a*b*d+a*c*d+b*c*d)+7*k*k*a*b*c*d)*hv

theorem precision_step {n : ℕ} (h : 200 ≤ n) : n ≤ 2*(n-32) := by omega

theorem shift_prefix {P V y : ℤ} {j : ℕ}
    (h : (2*P-1) + (2*V+1) = 2^(j+1)*y) :
    P+V = 2^j*y := by
  rw [pow_succ] at h
  linarith

theorem endpoint_bound {P x B : ℕ} {S : ℕ} (hs : 37 ≤ S)
    (hl : B * 2^(S-37) < P) (hu : P ≤ x * 2^S) :
    B < x * 2^37 := by
  apply lt_of_mul_lt_mul_right _ (Nat.zero_le (2^(S-37)))
  rw [mul_assoc, ← pow_add, Nat.add_sub_of_le hs]
  exact hl.trans_le hu

#print axioms divide_product
#print axioms precision_step
#print axioms shift_prefix
#print axioms endpoint_bound
end RawFour1052
