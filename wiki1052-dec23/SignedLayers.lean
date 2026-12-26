import Mathlib.Tactic
namespace SignedLayers1052

-- After rotating a gap to the top, 2^(N-B) = T and 2^B = X.
theorem long_gap (X T F z : ℤ) (hx : 2 ≤ X) (ht : 0 < T)
    (hf : F*(X+1)=X*T+1) (hz : F ≤ |z|) (hgap : 2*|z| ≤ T) : False := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) ht.le,
    mul_le_mul_of_nonneg_right (show 2*F ≤ T by omega) (show 0 ≤ X+1 by omega)]

theorem missing_second (X T F z : ℤ) (hx : 4 ≤ X) (ht : 0 < T)
    (hf : F*(X+1)=X*T+1) (hz : F ≤ |z|) (hgap : 4*|z| ≤ 3*T) : False := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) ht.le,
    mul_le_mul_of_nonneg_right (show 4*F ≤ 3*T by omega) (show 0 ≤ X+1 by omega)]

-- Index the distances between cyclically consecutive occupied positions.
theorem gap_count {ι : Type} [Fintype ι] (g : ι → ℕ) (next : Equiv.Perm ι)
    (B : ℕ) (hb : 2 ≤ B) (upper : ∀ i, g i ≤ B+1)
    (follow : ∀ i, g i = B+1 → g (next i) = 1) :
    ∑ i, g i ≤ Fintype.card ι * B := by
  let c : ι → ℕ := fun i => if g i = B+1 then 1 else 0
  have point : ∀ i, g (next i) + c i ≤ B + c (next i) := by
    intro i
    have := upper (next i)
    specialize follow i
    unfold c
    split_ifs <;> omega
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => point i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Equiv.sum_comp next g,
    Equiv.sum_comp next c, Finset.sum_const, Finset.card_univ, smul_eq_mul] at h
  omega

-- Clearing denominators at a selected payment.
theorem expand (M J E P A : ℤ) (row : J*M+1 = 2*E*P) :
    A*J*(M-1) = A*(2*E-1-J) + 2*E*A*(P-1) := by
  linear_combination A * row

theorem coefficient (E J : ℤ) (he : 1 ≤ E) (hj : 1 ≤ J) :
    |2*E-1-J| ≤ 2*E*J := by
  rw [abs_le]
  constructor <;> nlinarith [mul_nonneg (sub_nonneg.mpr he) (sub_nonneg.mpr hj)]

#print axioms long_gap
#print axioms missing_second
#print axioms gap_count
#print axioms expand
#print axioms coefficient
end SignedLayers1052
