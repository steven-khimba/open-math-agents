import Anchor

/-! Arithmetic of the frontier estimate, assuming the graph counts. -/
namespace Uniform1052
open Finset

theorem leaf_multiplier (s : ℕ) :
    s + 1 ≤ 3^(s/2) * 2^(s%2) := by
  have aux (k : ℕ) : 2*k+1 ≤ 3^k := by
    induction k with
    | zero => norm_num
    | succ k ih => rw [pow_succ]; omega
  have h := aux (s/2)
  rcases Nat.mod_two_eq_zero_or_one s with h0 | h1
  · rw [h0, pow_zero, mul_one]
    omega
  · rw [h1, pow_one]
    omega

theorem crossing_count {ι : Type*} (S : Finset ι) (d : ι → ℕ)
    (hd : ∀ i ∈ S, 2 ≤ d i) (s : ℕ) :
    (∑ i ∈ S, d i) + s ≤ (∏ i ∈ S, d i) * (3^(s/2)*2^(s%2)) := by
  have h := sum_le_product S d hd
  have hp : 1 ≤ ∏ i ∈ S, d i := by
    exact Finset.one_le_prod' (fun i hi => (by have := hd i hi; omega))
  calc
    _ ≤ (∏ i ∈ S, d i) * (s+1) := by
      rw [mul_add, mul_one]
      have ht := Nat.mul_le_mul_right s hp
      omega
    _ ≤ _ := Nat.mul_le_mul_left _ (leaf_multiplier s)

theorem direct_supplier_choice {ι : Type*} (S : Finset ι) (m b : ι → ℕ) (u : ℕ)
    (h : (∑ i ∈ S, m i) < (1+u) * ∑ i ∈ S, b i) :
    ∃ i ∈ S, m i < (1+u)*b i := by
  by_contra! hno
  rw [mul_sum] at h
  exact (not_le_of_gt h) (sum_le_sum hno)

#print axioms leaf_multiplier
#print axioms crossing_count
#print axioms direct_supplier_choice
end Uniform1052
