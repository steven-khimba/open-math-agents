import Mathlib

namespace UnitaryBalance

open Finset

/-- Cancelling the anchoring terminal turns the other terminal's
power of two into a geometric sum in the normalized defect. -/
theorem terminal_pair_geometric_congruence {p q c d m : ℤ} {b s ell u : ℕ}
    (hbs : b + s = u * ell)
    (hm : (q * 2 ^ ell - 1) * m = 2 ^ s * q ^ u * d + c)
    (hp : p ∣ d + c * 2 ^ b)
    (hcop : Int.gcd p (q * 2 ^ ell - 1) = 1) :
    p ∣ m + c * ∑ i ∈ range u, (q * 2 ^ ell) ^ i := by
  have hpow : (q * (2 : ℤ) ^ ell) ^ u = ((2 : ℤ) ^ s * q ^ u) * 2 ^ b := by
    rw [mul_pow, ← pow_mul, Nat.mul_comm ell u, ← hbs, pow_add]
    ring
  have hgeom := mul_geom_sum (q * (2 : ℤ) ^ ell) u
  apply Int.dvd_of_dvd_mul_right_of_gcd_one _ hcop
  have hprod :
      (q * 2 ^ ell - 1) * (m + c * ∑ i ∈ range u, (q * 2 ^ ell) ^ i) =
        (2 ^ s * q ^ u) * (d + c * 2 ^ b) := by
    calc
      _ = (q * 2 ^ ell - 1) * m +
            c * ((q * 2 ^ ell - 1) * ∑ i ∈ range u, (q * 2 ^ ell) ^ i) := by ring
      _ = _ := by rw [hm, hgeom, hpow]; ring
  rw [hprod]
  exact dvd_mul_of_dvd_right hp _

/-- A positive fold preserves every other coprime terminal modulus.
The shifted form allows contracting a whole descendant subtree. -/
theorem terminal_positive_fold_congruence {p q r c d m : ℤ} {b k u s : ℕ}
    (hbs : b = k * u + s)
    (hm : (q * 2 ^ k - r) * m = q ^ u * d + c * r ^ u * 2 ^ s)
    (hp : p ∣ d + c * 2 ^ b)
    (hcop : Int.gcd p (q * 2 ^ k - r) = 1) :
    p ∣ m + c * 2 ^ s * ∑ i ∈ range u, (q * 2 ^ k) ^ i * r ^ (u - 1 - i) := by
  have hpow : (q * (2 : ℤ) ^ k) ^ u * 2 ^ s = q ^ u * 2 ^ b := by
    rw [hbs, mul_pow, ← pow_mul, pow_add]
    ring
  have hgeom := (Commute.all (q * (2 : ℤ) ^ k) r).mul_geom_sum₂ u
  apply Int.dvd_of_dvd_mul_right_of_gcd_one _ hcop
  have hprod :
      (q * 2 ^ k - r) *
          (m + c * 2 ^ s * ∑ i ∈ range u, (q * 2 ^ k) ^ i * r ^ (u - 1 - i)) =
        q ^ u * (d + c * 2 ^ b) := by
    calc
      _ = (q * 2 ^ k - r) * m +
            c * 2 ^ s * ((q * 2 ^ k - r) *
              ∑ i ∈ range u, (q * 2 ^ k) ^ i * r ^ (u - 1 - i)) := by ring
      _ = q ^ u * d + c * ((q * 2 ^ k) ^ u * 2 ^ s) := by rw [hm, hgeom]; ring
      _ = _ := by rw [hpow]; ring
  rw [hprod]
  exact dvd_mul_of_dvd_right hp _

end UnitaryBalance

#print axioms UnitaryBalance.terminal_pair_geometric_congruence
#print axioms UnitaryBalance.terminal_positive_fold_congruence
