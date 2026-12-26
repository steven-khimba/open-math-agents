import Mathlib.Tactic
namespace DefectCarry1052

open Finset

-- Positive coefficients whose sum is below 2^D cannot jump D places.
theorem no_gap {ι : Type} [Fintype ι] (e c : ι → ℕ) (D a k : ℕ)
    (pos : ∀ i, 0 < c i)
    (small : ∑ i, c i < 2 ^ D)
    (eq : ∑ i, c i * 2 ^ e i = 2 ^ a)
    (seed : ∃ i, e i ≤ k) (high : k+D ≤ a) :
    ∃ i, k < e i ∧ e i < k+D := by
  classical
  by_contra! h
  let S := univ.filter (fun i => e i ≤ k)
  obtain ⟨i,hi⟩ := seed
  have mem : i ∈ S := mem_filter.mpr ⟨mem_univ _,hi⟩
  have hp : 0 < ∑ j ∈ S, c j * 2 ^ e j := by
    apply lt_of_lt_of_le (Nat.mul_pos (pos i) (by positivity : 0 < 2 ^ e i))
    exact single_le_sum (f := fun j => c j * 2 ^ e j) (fun _ _ => Nat.zero_le _) mem
  have upper : ∑ j ∈ S, c j * 2 ^ e j < 2 ^ (k+D) := by
    calc
      _ ≤ ∑ j ∈ S, c j * 2 ^ k := by
        apply sum_le_sum
        intro j hj
        exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (mem_filter.mp hj).2)
      _ = (∑ j ∈ S, c j) * 2 ^ k := (sum_mul _ _ _).symm
      _ < 2 ^ D * 2 ^ k := by
        exact Nat.mul_lt_mul_of_pos_right (lt_of_le_of_lt
          (sum_le_sum_of_subset_of_nonneg (subset_univ S) (fun _ _ _ => Nat.zero_le _)) small)
          (by positivity)
      _ = _ := by rw [← pow_add, Nat.add_comm]
  have sub : 2^(k+D) ∣ ∑ j ∈ univ \ S, c j * 2 ^ e j := by
    apply dvd_sum
    intro j hj
    have hj' : k < e j := by
      by_contra! hle
      exact (mem_sdiff.mp hj).2 (mem_filter.mpr ⟨mem_univ _,hle⟩)
    exact dvd_mul_of_dvd_right (pow_dvd_pow _ (h j hj')) _
  have both : 2^(k+D) ∣ (∑ j ∈ univ \ S, c j * 2 ^ e j) + ∑ j ∈ S, c j * 2 ^ e j := by
    rw [sum_sdiff (subset_univ S),eq]
    exact pow_dvd_pow _ high
  exact (not_le.mpr upper) (Nat.le_of_dvd hp ((Nat.dvd_add_right sub).mp both))

theorem carry_bound {ι : Type} [Fintype ι] (e c : ι → ℕ) (D a k : ℕ) (hd : 0 < D)
    (pos : ∀ i, 0 < c i)
    (small : ∑ i, c i < 2 ^ D)
    (eq : ∑ i, c i * 2 ^ e i = 2 ^ a)
    (seed : ∃ i, e i ≤ k) :
    a ≤ k + Fintype.card ι * (D-1) := by
  classical
  by_contra! bad
  let S := fun j : ℕ => univ.filter (fun i => e i ≤ k+j*(D-1))
  have more : ∀ j ≤ Fintype.card ι, j < (S j).card := by
    intro j
    induction j with
    | zero =>
      intro _
      obtain ⟨i,hi⟩ := seed
      exact card_pos.mpr ⟨i, by simp [S,hi]⟩
    | succ j ih =>
      intro hj
      have hh := Nat.mul_le_mul_right (D-1) hj
      rw [Nat.succ_mul] at hh
      obtain ⟨i,lo,hi⟩ := no_gap e c D a (k+j*(D-1)) pos small eq
        (by obtain ⟨i,hi⟩ := seed; exact ⟨i, by omega⟩) (by omega)
      have hsub : S j ⊂ S (j+1) := by
        constructor
        · intro x hx
          simp only [S,mem_filter,mem_univ,true_and,Nat.succ_mul] at hx ⊢
          omega
        · intro back
          have hmem : i ∈ S (j+1) := by simp only [S,mem_filter,mem_univ,true_and,Nat.succ_mul]; omega
          exact (not_le.mpr lo) (mem_filter.mp (back hmem)).2
      have := card_lt_card hsub
      specialize ih (by omega)
      omega
  exact (not_le.mpr (more _ le_rfl)) (card_le_univ _)

theorem residue_child (x y : ℕ) (eq : x+1=2*y) (hx : x%3=2) : y%3=0 := by omega
theorem residue_three (x y : ℕ) (eq : x+1=2*y) (hx : x%3=0) : y%3=2 := by omega

#print axioms no_gap
#print axioms carry_bound
#print axioms residue_child
#print axioms residue_three
end DefectCarry1052
