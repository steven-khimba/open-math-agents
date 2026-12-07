import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Tactic

/-!
Erdős 1052, per-column arithmetic core.

These are the elementary facts behind Lemma 2.1 of
`erdos1052-per-column-arithmetic.md`:

* a prime divisor `r` of `p^e + 1` (with `e >= 1`) is never `p`;
* if `r` is prime and the multiplicative order of `p` modulo `r` is `2 * e`,
  then `2 * e` divides `r - 1`.

Both are stated for natural numbers; the second uses `ZMod r` and Fermat's
little theorem.  There is no `sorry`.
-/

namespace OMA

/-- If `r` divides `p^e + 1` with `e >= 1`, then `r` is not `p`. -/
lemma prime_ne_of_dvd_pow_add_one {p r e : ℕ} (hp : p.Prime) (he : 1 ≤ e)
    (h : r ∣ p ^ e + 1) : r ≠ p := by
  intro hEq
  have hpe : p ∣ p ^ e := dvd_pow_self p (by omega)
  have h' : p ∣ 1 + p ^ e := by
    rw [Nat.add_comm]
    exact hEq ▸ h
  have h1 : p ∣ 1 := (Nat.dvd_add_iff_left hpe).mpr h'
  exact hp.not_dvd_one h1

/-- `-1` is nonzero in `ZMod r` for `r >= 2`. -/
lemma zmod_neg_one_ne_zero {r : ℕ} (hr : 2 ≤ r) : (-1 : ZMod r) ≠ 0 := by
  intro h
  have h1 : (1 : ZMod r) = 0 := by
    have := congrArg Neg.neg h
    simpa using this
  have h1' : ((1 : ℕ) : ZMod r) = 0 := by simpa using h1
  have hd : r ∣ 1 := (ZMod.natCast_eq_zero_iff 1 r).mp h1'
  rw [Nat.dvd_one] at hd
  omega

/-- If `r >= 2`, `e >= 1` and `p^e = -1` in `ZMod r`, then `p` is nonzero. -/
lemma zmod_ne_zero_of_pow_eq_neg_one {p r e : ℕ} (hr : 2 ≤ r) (he : 1 ≤ e)
    (h : (p : ZMod r) ^ e = -1) : (p : ZMod r) ≠ 0 := by
  intro h0
  rw [h0, zero_pow (by omega)] at h
  exact zmod_neg_one_ne_zero hr h.symm

/-- If `r` divides `p^e + 1`, then `p^e = -1` in `ZMod r`. -/
lemma zmod_pow_eq_neg_one_of_dvd {p r e : ℕ} (h : r ∣ p ^ e + 1) :
    (p : ZMod r) ^ e = -1 := by
  have h2 : ((p ^ e + 1 : ℕ) : ZMod r) = 0 := by
    rw [ZMod.natCast_eq_zero_iff]
    exact h
  push_cast at h2
  linear_combination h2

/-- At a primitive prime (`orderOf` of `p` modulo `r` equal to `2 * e`), the
order congruence `2 * e ∣ r - 1` holds. -/
lemma dvd_sub_one_of_orderOf_eq {r p e : ℕ} [Fact r.Prime]
    (hp : (p : ZMod r) ≠ 0) (h : orderOf (p : ZMod r) = 2 * e) :
    2 * e ∣ r - 1 := by
  rw [← h]
  exact ZMod.orderOf_dvd_card_sub_one hp

/-- Combined form: if `r` is an odd prime dividing `p^e + 1` with `e >= 1`
and the order of `p` modulo `r` is exactly `2 * e`, then `2 * e ∣ r - 1`. -/
lemma primitive_prime_order_congruence {p r e : ℕ} (hr : r.Prime) (hr2 : 2 ≤ r)
    (he : 1 ≤ e) (hdiv : r ∣ p ^ e + 1)
    (hord : orderOf (p : ZMod r) = 2 * e) : 2 * e ∣ r - 1 := by
  have hne : (p : ZMod r) ≠ 0 :=
    zmod_ne_zero_of_pow_eq_neg_one hr2 he (zmod_pow_eq_neg_one_of_dvd hdiv)
  exact @dvd_sub_one_of_orderOf_eq r p e ⟨hr⟩ hne hord

end OMA
