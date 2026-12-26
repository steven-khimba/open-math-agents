import Mathlib.Tactic
namespace SharedTerminals1052

theorem productCharge (height b c paid : ℝ)
    (bound : height ≤ b+height-c-paid) : paid ≤ b-c := by linarith

theorem shares {α β : Type} (Y : Finset α) (Z : Finset β)
    (w : α → β → ℝ) (s : α → ℝ) (H : β → ℝ)
    (rows : ∀ i ∈ Y, ∑ j ∈ Z, w i j ≤ s i)
    (cols : ∀ j ∈ Z, ∑ i ∈ Y, w i j = H j) :
    ∑ j ∈ Z, H j ≤ ∑ i ∈ Y, s i := by
  calc
    _ = ∑ j ∈ Z, ∑ i ∈ Y, w i j := Finset.sum_congr rfl fun j hj => (cols j hj).symm
    _ = ∑ i ∈ Y, ∑ j ∈ Z, w i j := Finset.sum_comm
    _ ≤ _ := Finset.sum_le_sum rows

theorem allTight {α : Type} (Z : Finset α) (H c : α → ℝ)
    (term : ∀ i ∈ Z, c i ≤ H i)
    (budget : ∑ i ∈ Z, H i ≤ ∑ i ∈ Z, c i) :
    ∀ i ∈ Z, H i = c i := by
  intro i hi
  by_contra neq
  have lt : c i < H i := lt_of_le_of_ne (term i hi) (Ne.symm neq)
  exact (not_lt_of_ge budget) (Finset.sum_lt_sum term ⟨i,hi,lt⟩)

theorem exponent (e b c : ℝ) (pos : 0 < b) (one : 1 ≤ e)
    (share : c ≤ b) (tight : e*b = c) : e = 1 ∧ b = c := by
  have eq : e = 1 := by nlinarith
  rw [eq,one_mul] at tight
  exact ⟨eq,tight⟩

theorem closed (internal outflow height : ℝ)
    (balance : internal = height) (exitPos : 0 < outflow)
    (budget : internal + outflow ≤ height) : False := by linarith

theorem deficientColumn {α : Type} (B : Finset α) (m x : α → ℝ)
    (e M : ℝ) (pos : 0 < M) (weights : ∀ i ∈ B, 0 ≤ m i)
    (bounded : ∀ i ∈ B, |x i| ≤ M)
    (budget : ∑ i ∈ B, m i ≤ e)
    (loss : (∑ i ∈ B, m i) < e ∨ ∃ i ∈ B, 0 < m i ∧ |x i| < M) :
    |∑ i ∈ B, m i * x i| < e * M := by
  have cmp : ∀ i ∈ B, |m i * x i| ≤ m i * M := by
    intro i hi
    rw [abs_mul, abs_of_nonneg (weights i hi)]
    exact mul_le_mul_of_nonneg_left (bounded i hi) (weights i hi)
  apply lt_of_le_of_lt (Finset.abs_sum_le_sum_abs _ _)
  rcases loss with h | ⟨i,hi,hm,hx⟩
  · apply lt_of_le_of_lt (Finset.sum_le_sum cmp)
    rw [← Finset.sum_mul]
    exact mul_lt_mul_of_pos_right h pos
  · have strict : |m i * x i| < m i * M := by
      rw [abs_mul, abs_of_pos hm]
      exact mul_lt_mul_of_pos_left hx hm
    apply lt_of_lt_of_le (Finset.sum_lt_sum cmp ⟨i,hi,strict⟩)
    rw [← Finset.sum_mul]
    exact mul_le_mul_of_nonneg_right budget pos.le

#print axioms deficientColumn
#print axioms productCharge
#print axioms shares
#print axioms allTight
#print axioms exponent
#print axioms closed
end SharedTerminals1052
