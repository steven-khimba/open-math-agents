import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

namespace Erdos1052RootOrderCoprime

/-- An odd factor of `z + 1` cannot share a factor with the half-step `t`
when `z` is `1` modulo `2 * t`. -/
theorem coprime_of_two_mul_dvd_sub_one {t z M : ℕ}
    (htz : 2 * t ∣ z - 1) (hz : 1 ≤ z) (hM : Odd M)
    (hMdiv : M ∣ z + 1) : Nat.Coprime M t := by
  rw [Nat.coprime_iff_gcd_eq_one]
  have hminus : Nat.gcd M t ∣ z - 1 := by
    exact (dvd_mul_of_dvd_right (Nat.gcd_dvd_right M t) 2).trans htz
  have hplus : Nat.gcd M t ∣ z + 1 :=
    (Nat.gcd_dvd_left M t).trans hMdiv
  have htwo : Nat.gcd M t ∣ 2 := by
    have hsub := Nat.dvd_sub hplus hminus
    convert hsub using 1 <;> omega
  rcases (Nat.dvd_prime Nat.prime_two).mp htwo with hone | htwo
  · exact hone
  · exact False.elim (hM.not_two_dvd_nat (htwo ▸ Nat.gcd_dvd_left M t))

end Erdos1052RootOrderCoprime
