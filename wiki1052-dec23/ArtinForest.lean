import Mathlib.Tactic
import Mathlib.NumberTheory.Multiplicity

namespace ArtinForest1052

-- Squaring first treats both parities of the prime-power exponent.
theorem run_exception {p e j : ℕ} (hp : 1 < p) (hodd : ¬2 ∣ p)
    (he : 0 < e) (h : 2^j ∣ p^e - 1) :
    2^j ≤ (p+1)*(p-1)*(2*e) := by
  have hh : 2^j ∣ p^(2*e) - 1^(2*e) := by
    rw [Nat.mul_comm 2 e, pow_mul, pow_mul, one_pow, Nat.pow_two_sub_pow_two]
    exact dvd_mul_of_dvd_right h _
  have aux := Nat.two_pow_sub_pow (x := p) (y := 1) (n := 2*e)
    (by omega) hodd (even_two_mul e)
  apply Nat.le_of_dvd (Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega))
  rw [pow_dvd_iff_le_emultiplicity, emultiplicity_mul (Nat.prime_iff.mp Nat.prime_two),
      emultiplicity_mul (Nat.prime_iff.mp Nat.prime_two), ← aux]
  exact le_trans (pow_dvd_iff_le_emultiplicity.mp hh) (by simp)
#print axioms run_exception

theorem affine_step {A B C x y : ℕ} (hC : 2 ≤ C) (hy : 0 < y)
    (he : y + B = A * x) :
    (C*y-1) + (C*B+1) = C*A*x := by
  have hc : 1 ≤ C*y := Nat.mul_pos (by omega) hy
  rw [mul_assoc, ← he, mul_add]
  omega

theorem affine_gap {A B C : ℕ} (hB : B < A) (hC : 2 ≤ C) :
    C*B + 1 < C*A := by nlinarith

-- Both endpoints of the integral affine segment are 1 modulo Q.
theorem piece_cost {A B Q x y : ℕ} (h : y + B = A*x)
    (hx : x ≡ 1 [MOD Q]) (hy : y ≡ 1 [MOD Q]) (hgap : B+1 < A) :
    Q ≤ A - (B+1) := by
  have hmod : B+1 ≡ A [MOD Q] := by
    calc
      B+1 = 1+B := Nat.add_comm _ _
      _ ≡ y+B [MOD Q] := hy.symm.add_right B
      _ = A*x := h
      _ ≡ A*1 [MOD Q] := hx.mul_left A
      _ = A := mul_one A
  exact Nat.le_of_dvd (by omega) ((Nat.modEq_iff_dvd' hgap.le).mp hmod)

-- Logarithmic consequence of abc between two split vertices.
theorem pair_cost {h u v j c d ε C m : ℝ}
    (hm : c*h - v ≤ m)
    (habc : h+u+m ≤ (1+ε)*(h+u+u+j+1)+C)
    (hloss : ε*h + (1+ε) + C ≤ (c-d)*h) :
    d*h ≤ (1+2*ε)*u + v + (1+ε)*j := by
  linarith

-- When the child piece is a leaf, retain the small constant term instead.
theorem leaf_cost {h u j ε C m b : ℝ} (he : 0 ≤ ε)
    (hm : m ≤ b) (hlarge : (1+ε)+C ≤ h/4)
    (habc : h+u+m ≤ (1+ε)*(2*u+j+m+1)+C) :
    3*h/4 ≤ (1+2*ε)*u + ε*b + (1+ε)*j := by
  nlinarith

theorem pair_count {L U B S P : ℕ} (hb : B ≤ L) (hp : S ≤ P + U + B) :
    L+U+B+S ≤ 3*(L+U)+P := by omega

theorem whole_cost {N K t b : ℝ} (ht : 0 ≤ t) (hn : N ≤ 2*K)
    (hc : K*t ≤ b) : N*t ≤ 2*b := by nlinarith

theorem split_cost {N K P t b₁ b₂ ε : ℝ} (ht : 0 ≤ t) (hn : N ≤ 3*K+P)
    (hg : K*t ≤ b₁) (hs : P*t ≤ (3+4*ε)*b₂+ε*b₁)
    (he : 0 ≤ ε) (hb : 0 ≤ b₁) :
    N*t ≤ (3+4*ε)*(b₁+b₂) := by nlinarith

theorem scale_bound {T N c b F : ℝ} (hf : F = b + T*N)
    (hb : c*T*N ≤ b) : (1+c)*T*N ≤ F := by linarith

#print axioms affine_step
#print axioms affine_gap
#print axioms piece_cost
#print axioms pair_cost
#print axioms leaf_cost
#print axioms pair_count
#print axioms whole_cost
#print axioms split_cost
#print axioms scale_bound
end ArtinForest1052
