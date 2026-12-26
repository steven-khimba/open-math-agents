import Mathlib.Tactic

namespace RawTriple1052

-- Divide each endpoint's excess over 1 by two. The quadratic error
-- in the product is exact, with a multiple of k^2 when x,y,z are.
theorem divide_product {x y z k M : ℤ} (hx : k ∣ x) (hy : k ∣ y)
    (hz : k ∣ z) (hk : M ∣ k*k)
    (hp : 2*M ∣ (1+2*x)*(1+2*y)*(1+2*z)-1) :
    M ∣ (1+x)*(1+y)*(1+z)-1 := by
  obtain ⟨a, rfl⟩ := hx
  obtain ⟨b, rfl⟩ := hy
  obtain ⟨c, rfl⟩ := hz
  obtain ⟨d, hd⟩ := hk
  obtain ⟨f, hf⟩ := hp
  refine ⟨f - d*(a*b+a*c+b*c+3*k*a*b*c), ?_⟩
  apply mul_left_cancel₀ (show (2 : ℤ) ≠ 0 by decide)
  linear_combination hf - 2*(a*b+a*c+b*c+3*k*a*b*c)*hd

theorem shift_prefix {P V y : ℤ} {j : ℕ}
    (h : (2*P-1) + (2*V+1) = 2^(j+1)*y) :
    P+V = 2^j*y := by
  rw [pow_succ] at h
  linarith

theorem precision_step {n : ℕ} (h : 236 ≤ n) : n ≤ 2*(n-12) := by omega

theorem ratio_order {a b F : ℤ} {q : ℕ}
    (h : F*(a+1) = a*b+1) (hm : F ≡ 1 [ZMOD (q : ℤ)])
    (ha : IsCoprime a (q : ℤ)) : b ≡ 1 [ZMOD (q : ℤ)] := by
  rw [Int.modEq_iff_dvd] at hm ⊢
  apply ha.symm.dvd_of_dvd_mul_left
  convert dvd_mul_of_dvd_left hm (a+1) using 1
  linarith

#print axioms divide_product
#print axioms shift_prefix
#print axioms precision_step
#print axioms ratio_order
end RawTriple1052
