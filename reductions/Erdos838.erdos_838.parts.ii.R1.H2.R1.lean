import OMAReductions.R_Erdos838_erdos_838_parts_ii_R1

/-! The integer bounds for Erdős 838(ii) need only be shown at powers of two.
The interpolation adapts the monotone subsequence argument from the Erdős 704(ii)
reduction (PR #110809) to @Oceanswave's integer pinching condition (PR #91177).
-/

-- Credit: @steven-khimba

open EuclideanGeometry

namespace OMA.R_Erdos838_erdos_838_parts_ii_R1_H2_R1

/-- The number of convex subsets is monotone under inclusion of point sets. -/
def H1 : Prop := Monotone Erdos838.numConvexSubsets

/-- Pinch the extremal count only at point counts of the form `2 ^ j`. -/
def H2 : Prop :=
  ∀ k : ℕ, 1 ≤ k → ∃ p q J : ℕ, 1 ≤ q ∧ ∀ j ≥ J,
    (∀ P : Finset ℝ², P.card = 2 ^ j → NonTrilinear (P : Set ℝ²) →
      2 ^ (p * j ^ 2) ≤ (Erdos838.numConvexSubsets P) ^ q) ∧
    (∃ P : Finset ℝ², P.card = 2 ^ j ∧ NonTrilinear (P : Set ℝ²) ∧
      (Erdos838.numConvexSubsets P) ^ (k * q) ≤ 2 ^ ((k * p + q) * j ^ 2))

/-- Restriction to powers of two also follows from the original integer bounds. -/
theorem dyadic_of_general (h : OMA.R_Erdos838_erdos_838_parts_ii_R1.H2) : H2 := by
  intro k hk
  obtain ⟨p, q, N, hq, _, bounds⟩ := h k hk
  refine ⟨p, q, N, hq, fun j hj => ?_⟩
  simpa only [Nat.log_pow (by decide : 1 < 2)] using bounds (2 ^ j) (hj.trans j.lt_two_pow_self.le)

private lemma nonTrilinear_subset {P Q : Finset ℝ²} (hPQ : P ⊆ Q)
    (hQ : NonTrilinear (Q : Set ℝ²)) : NonTrilinear (P : Set ℝ²) := by
  intro x hx y hy z hz
  exact hQ (hPQ hx) (hPQ hy) (hPQ hz)

/-- Using twice the requested precision absorbs the move to the next power of two. -/
private lemma upper_exponent (k p q j : ℕ) (hq : 1 ≤ q) (hj : 1 ≤ j)
    (hlarge : 3 * (2 * k * p + q) ≤ j) :
    (2 * k * p + q) * (j + 1) ^ 2 ≤ ((k * p + q) * j ^ 2) * 2 := by
  let a := 2 * k * p + q
  calc
    a * (j + 1) ^ 2 = a * j ^ 2 + a * (2 * j + 1) := by ring
    _ ≤ a * j ^ 2 + a * (3 * j) :=
      Nat.add_le_add_left (Nat.mul_le_mul_left a (by omega)) _
    _ = a * j ^ 2 + (3 * a) * j := by ring
    _ ≤ a * j ^ 2 + j * j := Nat.add_le_add_left (Nat.mul_le_mul_right j hlarge) _
    _ ≤ a * j ^ 2 + q * j ^ 2 := by
      rw [← pow_two j]
      apply Nat.add_le_add_left
      simpa only [one_mul] using Nat.mul_le_mul_right (j ^ 2) hq
    _ = ((k * p + q) * j ^ 2) * 2 := by dsimp [a]; ring

theorem main : H1 → H2 → OMA.R_Erdos838_erdos_838_parts_ii_R1.H2 := by
  intro count_mono pinching k hk
  obtain ⟨p, q, J, hq, bounds⟩ := pinching (2 * k) (by omega)
  let cutoff := max J (max 2 (3 * (2 * k * p + q)))
  have cutoff_ge_two : 2 ≤ cutoff := by dsimp [cutoff]; omega
  refine ⟨p, q, 2 ^ cutoff, hq, ?_, ?_⟩
  · exact Nat.pow_le_pow_right (by decide : 0 < 2) cutoff_ge_two
  intro n hn
  let j := Nat.log 2 n
  have hn_pos : 0 < n := (Nat.two_pow_pos cutoff).trans_le hn
  have hj : cutoff ≤ j := Nat.le_log_of_pow_le (by decide) hn
  have lower_card : 2 ^ j ≤ n := Nat.pow_log_le_self 2 hn_pos.ne'
  have upper_card : n ≤ 2 ^ (j + 1) := (Nat.lt_pow_succ_log_self (by decide) n).le
  have lower_bound := (bounds j ((le_max_left _ _).trans hj)).1
  have upper_bound := (bounds (j + 1) ((le_max_left _ _).trans (hj.trans (Nat.le_succ j)))).2
  constructor
  · intro P hPcard hP
    obtain ⟨Q, hQP, hQcard⟩ := Finset.exists_subset_card_eq (lower_card.trans hPcard.ge)
    exact (lower_bound Q hQcard (nonTrilinear_subset hQP hP)).trans
      (Nat.pow_le_pow_left (count_mono hQP) q)
  · obtain ⟨P, hPcard, hP, hbound⟩ := upper_bound
    obtain ⟨Q, hQP, hQcard⟩ := Finset.exists_subset_card_eq (upper_card.trans hPcard.ge)
    refine ⟨Q, hQcard, nonTrilinear_subset hQP hP, ?_⟩
    have exponents := upper_exponent k p q j hq (by omega) (by
      exact (le_max_right 2 _).trans ((le_max_right J _).trans hj))
    apply (pow_le_pow_iff_left₀ (Nat.zero_le _) (Nat.zero_le _) (by decide : 2 ≠ 0)).mp
    rw [← pow_mul, ← pow_mul, show k * q * 2 = 2 * k * q by ring]
    exact (Nat.pow_le_pow_left (count_mono hQP) _).trans
      (hbound.trans (Nat.pow_le_pow_right (by decide) exponents))

end OMA.R_Erdos838_erdos_838_parts_ii_R1_H2_R1
