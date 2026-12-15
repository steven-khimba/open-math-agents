import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Escape
-- If a further full row x fits the remaining abundance, E/V ≥ 1/(x+1).
theorem fits (U V E x : ℕ) (h : U+E=V)
    (fit : U*(x+1) ≤ V*x) : V ≤ E*(x+1) := by
  rw [← h] at fit ⊢
  nlinarith

-- Bound the index of the r-th escape, or the end when there are fewer.
theorem index (k i b g runs heavy picked r : ℕ)
    (hr : runs ≤ b+1) (hg : g+b=k)
    (hp : i ≤ 2*picked+b+8*runs)
    (hh : 3*heavy ≤ g+6*runs)
    (hc : picked ≤ heavy+b+r) :
    3*i ≤ 2*k+43*b+36+6*r := by omega

-- Logarithmic interpolation using the exact 43/3 coefficient.
theorem interpolate (k i b r L C w : ℚ)
    (hi : 3*i ≤ 2*k+43*b+36+6*r)
    (hd : L ≤ i+w+C)
    (hs : 720*(L-k-C) ≤ -b) :
    10321*L ≤ 10320*k + 2*k/3 + 12 + 2*r + w + 10321*C := by
  linarith
#print axioms fits
#print axioms index
#print axioms interpolate
end Escape

namespace Escape
-- A simple ancestor x=C*p-K cannot divide the incoming denominator
-- when the initial prime is larger than 2*s+2*d (s here denotes 2^s).
theorem external (x C p K s d m : ℕ) (hk : K < C)
    (hx : x+K=C*p) (ho : m*x=s*p+d) (hd : 0 < d)
    (hp : 2*s+2*d < p) : False := by
  have h1 : m*C*p = s*p+d+m*K := by
    calc
      _ = m*(x+K) := by rw [hx]; ring
      _ = _ := by rw [mul_add, ho]
  have h2 : s+1 ≤ m*C := by
    by_contra! h
    have := Nat.mul_le_mul_right p (show m*C ≤ s by omega)
    omega
  have h3 := Nat.mul_le_mul_right p h2
  rw [add_mul, one_mul] at h3
  have h4 : 2 ≤ p := by omega
  have h5 := Nat.mul_le_mul_left (m*C) h4
  have h6 := Nat.mul_le_mul_left m (show K ≤ C by omega)
  have h7 : 2*m*C ≤ m*C*p := by nlinarith
  have h8 : s*p+d+m*K ≤ s*p+d+m*C := by omega
  have h9 := Nat.mul_le_mul_right (p-1) h2
  rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib, add_mul, one_mul,
      mul_one, mul_one] at h9
  omega
#print axioms external
end Escape

namespace Escape
-- B*p+d is either the open denominator or D times the binary successor.
theorem repayment (p x A K m Q B d g : ℕ)
    (hx : x+K=A*p) (hq : Q+1=m*x)
    (hg : g ∣ Q) (ho : g ∣ B*p+d) :
    g ∣ m*(A*d+B*K)+B := by
  have hid : B*Q + (m*(A*d+B*K)+B) = m*A*(B*p+d) := by
    calc
      _ = B*(Q+1) + m*(A*d+B*K) := by ring
      _ = m*B*(x+K)+m*A*d := by rw [hq]; ring
      _ = _ := by rw [hx]; ring
  exact (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right hg B)).mpr
    (hid.symm ▸ dvd_mul_of_dvd_right ho (m*A) : g ∣ B*Q + (m*(A*d+B*K)+B))
end Escape
#print axioms Escape.repayment
