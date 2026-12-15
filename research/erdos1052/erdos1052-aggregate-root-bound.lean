import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

open scoped BigOperators

namespace Erdos1052AggregateRootBound

/-- The elementary finite-product part of the charged-root argument.

The positivity assumption on `t i` is essential: without it, an arbitrarily
large `H i` divides `0`. -/
theorem aggregate_charged_root_bound {ι : Type*} (S : Finset ι)
    (H t M Q : ι → ℕ) (a B D : ℕ)
    (htpos : ∀ i ∈ S, 0 < t i)
    (hHt : ∀ i ∈ S, H i ∣ t i)
    (htQ : ∀ i ∈ S, t i + 1 ≤ 2 * M i * Q i)
    (hM : (∏ i ∈ S, M i) ≤ D)
    (ha : a ≤ B * ∏ i ∈ S, H i) :
    a ≤ B * 2 ^ S.card * D * ∏ i ∈ S, Q i := by
  have hfactor : ∀ i ∈ S, H i ≤ 2 * M i * Q i := by
    intro i hi
    have hle : H i ≤ t i := Nat.le_of_dvd (htpos i hi) (hHt i hi)
    have hnext := htQ i hi
    omega
  have hprod : (∏ i ∈ S, H i) ≤ ∏ i ∈ S, (2 * M i * Q i) := by
    apply Finset.prod_le_prod'
    intro i hi
    exact hfactor i hi
  have hsplit : (∏ i ∈ S, (2 * M i * Q i)) =
      2 ^ S.card * (∏ i ∈ S, M i) * ∏ i ∈ S, Q i := by
    simp [Finset.prod_mul_distrib, Nat.mul_left_comm, Nat.mul_comm]
  calc
    a ≤ B * ∏ i ∈ S, H i := ha
    _ ≤ B * ∏ i ∈ S, (2 * M i * Q i) := Nat.mul_le_mul_left B hprod
    _ = B * 2 ^ S.card * (∏ i ∈ S, M i) * ∏ i ∈ S, Q i := by rw [hsplit]; ac_rfl
    _ ≤ B * 2 ^ S.card * D * ∏ i ∈ S, Q i := by
      gcongr

end Erdos1052AggregateRootBound
