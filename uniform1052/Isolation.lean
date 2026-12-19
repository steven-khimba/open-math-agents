import Mathlib
/-! An incoming edge reassigned to the boundary increases the squared
multiplicity by at most four, covered by the original prime weight. -/
namespace Uniform1052

theorem packet (d i q : ℕ) (hd : 1 ≤ d) (hq : 4 ≤ q) :
    (d+i)^2 ≤ d^2 * q^i := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [pow_succ q, ← Nat.mul_assoc]
    have h : d+i+1 ≤ 2*(d+i) := by omega
    calc
      _ ≤ (2*(d+i))^2 := Nat.pow_le_pow_left h 2
      _ = (d+i)^2 * 4 := by ring
      _ ≤ _ := Nat.mul_le_mul ih hq

theorem uncross {d e i j q r a b x y : ℕ}
    (hd : 1 ≤ d) (he : 1 ≤ e) (hq : 4 ≤ q) (hr : 4 ≤ r)
    (cut : x*y ≤ a*b) :
    (x*(d+i)^2)*(y*(e+j)^2) ≤ (a*r^j*d^2)*(b*q^i*e^2) := by
  calc
    _ = x*y*((d+i)^2*(e+j)^2) := by ring
    _ ≤ a*b*((d^2*q^i)*(e^2*r^j)) :=
      Nat.mul_le_mul cut (Nat.mul_le_mul (packet d i q hd hq) (packet e j r he hr))
    _ = _ := by ring

#print axioms packet
#print axioms uncross
end Uniform1052
