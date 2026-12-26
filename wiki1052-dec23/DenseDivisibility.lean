import Mathlib.Tactic
namespace DenseDivisibility1052

theorem power_residue (R : Type) [Field R] (b d c : R) (k l r m : ℕ)
    (hl : 1 ≤ l) (hk : k = r + m*l) (hb : b ≠ 0) (hd : b^k*d = c) :
    b^r * d * c^(l-1) = (c / b^m)^l := by
  rw [div_pow, eq_div_iff (pow_ne_zero _ (pow_ne_zero _ hb))]
  rw [hk, pow_add, pow_mul] at hd
  calc
    _ = (b^r * (b^m)^l * d) * c^(l-1) := by ring
    _ = c^l := by rw [hd, ← pow_succ', Nat.sub_add_cancel hl]

theorem variance_bound (w z mu : ℝ) (hm : 0 < mu) (he : z*mu^2 ≤ w) :
    z ≤ w / mu^2 := (le_div_iff₀ (by positivity)).mpr he

theorem path_start (x d a b t : ℕ) (hx : x+1=2^t*d) :
    2^a*x + (2^a+b+1) = 2^(a+t)*d + b+1 := by
  rw [pow_add, mul_assoc, ← hx]
  ring

theorem step_update (p x b r s : ℕ) (h : p+b=2^s*x) :
    2^r*p + 2^r*b = 2^(s+r)*x := by
  rw [← mul_add, h, pow_add]; ring

theorem price_bound (w s z c b : ℝ) (hc : 0 ≤ c)
    (hz : z ≤ b) (hs : s ≤ c*z) :
    b + s + w ≤ (1+c)*b + w := by nlinarith
#print axioms power_residue
#print axioms variance_bound
#print axioms path_start
#print axioms step_update
#print axioms price_bound
end DenseDivisibility1052
