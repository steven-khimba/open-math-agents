import Mathlib

namespace TernaryRotationPairSums

open Int

/-- A congruence between two sums in the same half-open interval of
length equal to the modulus is an equality. -/
theorem eq_of_congruent_sums {m a b : ℤ}
    (ha : 0 < a ∧ a ≤ m) (hb : 0 < b ∧ b ≤ m)
    (h : a ≡ b [ZMOD m]) : a = b := by
  rcases le_total a b with hab | hba
  · have hz := Int.eq_zero_of_dvd_of_nonneg_of_lt
      (show 0 ≤ b - a by omega) (show b - a < m by omega) h.dvd
    omega
  · have hz := Int.eq_zero_of_dvd_of_nonneg_of_lt
      (show 0 ≤ a - b by omega) (show a - b < m by omega) h.symm.dvd
    omega

/-- Congruent sums of powers of three give equal sums of the reduced
numerators in every rotation, when those numerators lie in the lower
half of the residue interval. -/
theorem rotation_pair_sums {m u : ℤ} {a b c d : ℕ}
    (lowerHalf : ∀ j : ℕ, 0 < (u * 3^j) % m ∧ 2 * ((u * 3^j) % m) ≤ m)
    (h : (3 : ℤ)^a + 3^b ≡ 3^c + 3^d [ZMOD m]) (j : ℕ) :
    (u * 3^(j+a)) % m + (u * 3^(j+b)) % m =
      (u * 3^(j+c)) % m + (u * 3^(j+d)) % m := by
  have hscaled :
      u * 3^(j+a) + u * 3^(j+b) ≡
        u * 3^(j+c) + u * 3^(j+d) [ZMOD m] := by
    simpa only [mul_add, pow_add, mul_assoc] using h.mul_left (u * 3^j)
  apply eq_of_congruent_sums (m := m)
  · have ha := lowerHalf (j+a)
    have hb := lowerHalf (j+b)
    omega
  · have hc := lowerHalf (j+c)
    have hd := lowerHalf (j+d)
    omega
  · have hleft := (Int.mod_modEq (u * 3^(j+a)) m).add (Int.mod_modEq (u * 3^(j+b)) m)
    have hright := (Int.mod_modEq (u * 3^(j+c)) m).add (Int.mod_modEq (u * 3^(j+d)) m)
    exact hleft.trans (hscaled.trans hright.symm)

/-- A binary rectangle with additive rows and columns can only vary in
one of the two coordinates. -/
theorem binary_rectangles {α β : Type*} (f : α → β → ℤ)
    (binary : ∀ i j, 0 ≤ f i j ∧ f i j ≤ 1)
    (rectangle : ∀ i i' j j', f i j + f i' j' = f i j' + f i' j) :
    (∀ i j j', f i j = f i j') ∨ (∀ i i' j, f i j = f i' j) := by
  classical
  by_cases rows : ∀ i j j', f i j = f i j'
  · exact Or.inl rows
  · right
    push Not at rows
    obtain ⟨i₀, j₀, j₁, hne⟩ := rows
    intro i i' j
    have hbase0 := binary i₀ j₀
    have hbase1 := binary i₀ j₁
    have hi0 := binary i j₀
    have hi1 := binary i j₁
    have hi'0 := binary i' j₀
    have hi'1 := binary i' j₁
    have hi := rectangle i₀ i j₀ j₁
    have hi' := rectangle i₀ i' j₀ j₁
    have hfinal := rectangle i i' j₀ j
    omega

#print axioms rotation_pair_sums
#print axioms binary_rectangles

end TernaryRotationPairSums
