import Mathlib

open scoped BigOperators

namespace Erdos1052

/-- Erasing the ordinary root `(2^(a+2)+1)/3` preserves the balance
    at the smaller binary exponent `a`. The core and its seed stay fixed. -/
theorem erase_odd_seed_quotient {a p c u : ℕ} {S : Finset ℕ}
    (hp : 0 < p) (hmem : p ∈ S) (hseed : 2 ^ (a + 2) + 1 = 3 * p)
    (hbalance : (2 ^ (a + 2) + 1) * u * (∏ r ∈ S, (r + 1)) =
      2 ^ (a + 3) * c * (∏ r ∈ S, r)) :
    (2 ^ a + 1) * u * (∏ r ∈ S.erase p, (r + 1)) =
      2 ^ (a + 1) * c * (∏ r ∈ S.erase p, r) := by
  have hshift : 3 * (p + 1) = 4 * (2 ^ a + 1) := by
    rw [pow_add] at hseed
    norm_num at hseed
    omega
  have hpow : (2 : ℕ) ^ (a + 3) = 4 * 2 ^ (a + 1) := by
    rw [show a + 3 = (a + 1) + 2 by omega, pow_add]
    norm_num [mul_comm]
  rw [← Finset.mul_prod_erase S (fun r => r + 1) hmem,
      ← Finset.mul_prod_erase S (fun r => r) hmem] at hbalance
  apply Nat.eq_of_mul_eq_mul_left (by omega : 0 < 4 * p)
  calc
    _ = (3 * (p + 1)) * (p * u * (∏ r ∈ S.erase p, (r + 1))) := by
      rw [hshift]
      ac_rfl
    _ = (2 ^ (a + 2) + 1) * u * ((p + 1) * (∏ r ∈ S.erase p, (r + 1))) := by
      rw [hseed]
      ac_rfl
    _ = 2 ^ (a + 3) * c * (p * (∏ r ∈ S.erase p, r)) := hbalance
    _ = _ := by
      rw [hpow]
      ac_rfl

end Erdos1052

#print axioms Erdos1052.erase_odd_seed_quotient
