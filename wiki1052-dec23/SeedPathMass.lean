import Mathlib.Tactic
namespace SeedPathMass1052

theorem coefficient (x t s d p c g : ℕ) (h : p + c = 2^(t+s)*d)
    (hx : x+1=2^g*p) : x+(2^g*c+1) = 2^(t+(s+g))*d := by
  calc
    _ = 2^g * (p+c) := by rw [mul_add]; omega
    _ = _ := by rw [h, ← Nat.add_assoc, pow_add _ (t+s) g]; ring

theorem odd_spacing {A : Type} [Field A] (x d f c : A) (i j : ℕ)
    (hx : x ≠ 0) (h : x^i*d = c) (h' : x^(i+j)*f = c) :
    x^j*f = d := by
  apply mul_left_cancel₀ (pow_ne_zero i hx)
  rw [← mul_assoc, ← pow_add, h, h']

theorem order_power {A : Type} [CommMonoid A] (p : A) (e : ℕ)
    (hp : p=1) : p^e=1 := by simp [hp]

theorem payment_cut (t f a h : ℝ) (hf : 0 < f) (ht : t ≤ a+1)
    (hs : f*h ≤ t) : h ≤ (a+1)/f :=
  (le_div_iff₀ hf).mpr (by rw [mul_comm]; exact hs.trans ht)

#print axioms coefficient
#print axioms odd_spacing
#print axioms order_power
#print axioms payment_cut
end SeedPathMass1052
