import Mathlib.Tactic
namespace EndpointSupply1052

theorem terminal_simple (q e h u : ℕ) (hq : 3 ≤ q) (he : 1 ≤ e)
    (ht : 2^h ≤ q+1) (hu : 2*u ≤ 2^h)
    (eq : q^e + 1 = u*2^h) : e=1 := by
  by_contra hn
  have hh : q^2 ≤ q^e := Nat.pow_le_pow_right (by omega) (by omega)
  have hh' : 2*(u*2^h) ≤ (q+1)*(q+1) := by
    rw [← mul_assoc]
    exact Nat.mul_le_mul (by omega) ht
  nlinarith

theorem distinct_endpoint (x y u h : ℕ)
    (a : x+1=u*2^h) (b : y+1=u*2^h) : x=y := by omega

theorem same_class (h j m : ℕ) (A B S T : ℕ)
    (pos : 0 < A*T) (bd : B*S ≤ 2^m)
    (eq : A*T*2^h=B*S*2^j) : h ≤ m+j := by
  have h1 : 2^h ≤ A*T*2^h := Nat.le_mul_of_pos_left _ pos
  have h2 : 2^h ≤ 2^(m+j) := by
    rw [pow_add]
    exact h1.trans (eq.le.trans (Nat.mul_le_mul_right _ bd))
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp h2

theorem frequency (M L K w : ℝ) (hw : 0 < w)
    (mass : M ≤ L + K*w) (loss : 2*L ≤ M) :
    M/(2*w) ≤ K := by
  apply (div_le_iff₀ (by positivity : 0 < 2*w)).mpr
  linarith

#print axioms terminal_simple
#print axioms distinct_endpoint
#print axioms same_class
#print axioms frequency
end EndpointSupply1052
