import Mathlib

namespace TernaryRotationBinomial

open scoped BigOperators

private theorem sum_ignoring_zero_tail {R : Type*} [AddCommMonoid R]
    (f : ℕ → R) {m n : ℕ} (hmn : m ≤ n)
    (hzero : ∀ i, m ≤ i → f i = 0) :
    (∑ i ∈ Finset.range m, f i) = ∑ i ∈ Finset.range n, f i := by
  apply Finset.sum_subset (Finset.range_subset_range.mpr hmn)
  intro i _ hi
  exact hzero i (by simpa using hi)

/-- Once the step is nilpotent to order r, every power is given
by the binomial polynomial of degree less than r. -/
theorem binomial_of_nilpotent_step {R : Type*} [CommSemiring R]
    (w : R) {r : ℕ} (h : w^r = 0) (n : ℕ) :
    (w+1)^n = ∑ j ∈ Finset.range r, (n.choose j : R) * w^j := by
  let term (j : ℕ) : R := (n.choose j : R) * w^j
  have hfull : (w+1)^n = ∑ j ∈ Finset.range (n+1), term j := by
    rw [add_pow]
    simp [term, mul_comm]
  have hchoose : ∀ j, n+1 ≤ j → term j = 0 := by
    intro j hj
    simp [term, Nat.choose_eq_zero_of_lt (show n < j by omega)]
  have hpow : ∀ j, r ≤ j → term j = 0 := by
    intro j hj
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hj
    simp [term, pow_add, h]
  change (w+1)^n = ∑ j ∈ Finset.range r, term j
  calc
    (w+1)^n = ∑ j ∈ Finset.range (n+1), term j := hfull
    _ = ∑ j ∈ Finset.range (max (n+1) r), term j :=
      sum_ignoring_zero_tail term (le_max_left _ _) hchoose
    _ = ∑ j ∈ Finset.range r, term j :=
      (sum_ignoring_zero_tail term (le_max_right _ _) hpow).symm

theorem rotation_polynomial (D w r n : ℕ) (h : D ∣ w^r) :
    ((w : ZMod D)+1)^n = ∑ j ∈ Finset.range r, (n.choose j : ZMod D) * w^j := by
  apply binomial_of_nilpotent_step
  rw [← Nat.cast_pow]
  exact (ZMod.natCast_eq_zero_iff _ _).mpr h

#print axioms rotation_polynomial

end TernaryRotationBinomial
