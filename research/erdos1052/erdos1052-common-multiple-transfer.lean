import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic

namespace Erdos1052.CommonMultipleTransfer

open scoped BigOperators

/-- A common odd multiple of several exponents supplies their seed lcm. -/
theorem seed_lcm_dvd (exponents : Finset ℕ) (c : ℕ)
    (common : ∀ a ∈ exponents, ∃ m : ℕ, Odd m ∧ c = a * m) :
    exponents.lcm (fun a => (2 : ℕ) ^ a + 1) ∣ 2 ^ c + 1 := by
  apply Finset.lcm_dvd
  intro a ha
  obtain ⟨m, hm, rfl⟩ := common a ha
  simpa only [one_pow, pow_mul] using hm.nat_add_dvd_pow_add_pow (2 ^ a) 1

/-- The finite-product comparison when only the rows in `active` still supply copies. -/
theorem projection_identity {α : Type*} [DecidableEq α]
    (active omitted : Finset α) (input : ℚ) (row successor : α → ℚ)
    (disjoint : Disjoint active omitted)
    (row_pos : ∀ p ∈ active ∪ omitted, 0 < row p)
    (successor_pos : ∀ p ∈ omitted, 0 < successor p) :
    (input * (∏ p ∈ active ∪ omitted, successor p) /
        (∏ p ∈ active ∪ omitted, row p)) * (∏ p ∈ omitted, row p / successor p) =
      input * (∏ p ∈ active, successor p) / (∏ p ∈ active, row p) := by
  have active_pos : 0 < ∏ p ∈ active, row p :=
    Finset.prod_pos fun p hp => row_pos p (Finset.mem_union_left _ hp)
  have omitted_pos : 0 < ∏ p ∈ omitted, row p :=
    Finset.prod_pos fun p hp => row_pos p (Finset.mem_union_right _ hp)
  have output_pos : 0 < ∏ p ∈ omitted, successor p :=
    Finset.prod_pos successor_pos
  rw [Finset.prod_union disjoint, Finset.prod_union disjoint, Finset.prod_div_distrib]
  field_simp [active_pos.ne', omitted_pos.ne', output_pos.ne']

/-- Each omitted odd row contributes a factor of at least `3 / 2` when its
recorded odd output divides its successor. This theorem uses the size consequence
of that divisibility, `successor p ≤ (row p + 1) / 2`. -/
theorem projection_lower_bound {α : Type*} [DecidableEq α]
    (active omitted : Finset α) (input : ℚ) (row successor : α → ℚ)
    (disjoint : Disjoint active omitted) (input_nonneg : 0 ≤ input)
    (row_ge : ∀ p ∈ active ∪ omitted, 3 ≤ row p)
    (successor_pos : ∀ p ∈ active ∪ omitted, 0 < successor p)
    (successor_le : ∀ p ∈ omitted, successor p ≤ (row p + 1) / 2) :
    (input * (∏ p ∈ active ∪ omitted, successor p) /
        (∏ p ∈ active ∪ omitted, row p)) * (3 / 2 : ℚ) ^ omitted.card ≤
      input * (∏ p ∈ active, successor p) / (∏ p ∈ active, row p) := by
  have row_pos p hp : 0 < row p := lt_of_lt_of_le (by norm_num) (row_ge p hp)
  rw [← projection_identity active omitted input row successor disjoint row_pos
    (fun p hp => successor_pos p (Finset.mem_union_right _ hp))]
  apply mul_le_mul_of_nonneg_left
  · rw [← Finset.prod_const]
    exact Finset.prod_le_prod (fun _ _ => by norm_num) fun p hp => by
      apply (le_div_iff₀ (successor_pos p (Finset.mem_union_right _ hp))).2
      linarith [successor_le p hp, row_ge p (Finset.mem_union_right _ hp)]
  · exact div_nonneg (mul_nonneg input_nonneg (Finset.prod_pos successor_pos).le)
      (Finset.prod_pos row_pos).le

end Erdos1052.CommonMultipleTransfer

#print axioms Erdos1052.CommonMultipleTransfer.seed_lcm_dvd
#print axioms Erdos1052.CommonMultipleTransfer.projection_identity
#print axioms Erdos1052.CommonMultipleTransfer.projection_lower_bound
