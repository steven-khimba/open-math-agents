import OMAReductions.R_Erdos1052_erdos_1052_R49_H2_R1
import Mathlib.Data.Nat.Squarefree

/-!
# Bridge from the merged H1 hypotheses to Hargrave's square-shape theorem

This file deliberately restates only the small interface used by Hargrave's
`Row6.theoremP2_unconditional`.  The external theorem itself is not imported
by the OMA repository.  The theorem `h1_of_square_classification` below shows
that the exact classification statement is sufficient for the H1 leaf.
-/

namespace Erdos1052H1HargraveBridge

/-- The odd part is squarefree apart from one odd prime occurring to exponent
`e`.  Hargrave's `ShapeP2` and `ShapeP3` use the cases `e = 2` and `e = 3`. -/
def PowerShape (e n : ℕ) : Prop :=
  ∃ a z m : ℕ, z.Prime ∧ z ≠ 2 ∧
    n = 2 ^ a * z ^ e * m ∧ Odd m ∧ Squarefree m ∧ ¬ z ∣ m

/-- The second disjunct of Hargrave's `P2.ShapeP2`. -/
abbrev SquareShape (n : ℕ) : Prop := PowerShape 2 n

/-- The exact set occurring in the merged H1 child, restated while the new
child module is not yet present in the pinned local OMA checkout. -/
def H1Set : Set ℕ :=
  {n : ℕ | Erdos1052.IsUnitaryPerfect n ∧
    ∃ z : ℕ, z < 1269 ∧
      (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      n.factorization z = 2}

/-- Removing the complete `2`- and `z`-parts leaves a squarefree odd
cofactor whenever `z` is the unique odd prime whose square divides `n`.
The exponent is abstract so the same checked bridge covers the square and
cube shapes. -/
theorem powerShape_of_unique_repeated {e n z : ℕ}
    (he : 2 ≤ e) (hn0 : n ≠ 0) (hz : z.Prime) (hz2 : z ≠ 2)
    (honly : ∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z)
    (hze : n.factorization z = e) : PowerShape e n := by
  let m₁ := ordCompl[2] n
  let m := ordCompl[z] m₁
  have hm₁0 : m₁ ≠ 0 := (Nat.ordCompl_pos 2 hn0).ne'
  have hm0 : m ≠ 0 := (Nat.ordCompl_pos z hm₁0).ne'
  have hm₁z : m₁.factorization z = e := by
    rw [show m₁.factorization = n.factorization.erase 2 by
      simpa [m₁] using Nat.factorization_ordCompl n 2]
    simpa [Finsupp.erase_ne hz2]
  have hn_split : n = 2 ^ n.factorization 2 * z ^ e * m := by
    have hn_two : 2 ^ n.factorization 2 * m₁ = n := by
      simpa [m₁] using Nat.ordProj_mul_ordCompl_eq_self n 2
    have hm₁_split : z ^ e * m = m₁ := by
      simpa [m, hm₁z] using
        Nat.ordProj_mul_ordCompl_eq_self m₁ z
    calc
      n = 2 ^ n.factorization 2 * m₁ := hn_two.symm
      _ = 2 ^ n.factorization 2 * (z ^ e * m) := by rw [hm₁_split]
      _ = 2 ^ n.factorization 2 * z ^ e * m := by simp [mul_assoc]
  have hm_dvd_n : m ∣ n :=
    (Nat.ordCompl_dvd m₁ z).trans (Nat.ordCompl_dvd n 2)
  have h2m : ¬ 2 ∣ m := by
    intro h2m
    exact Nat.not_dvd_ordCompl Nat.prime_two hn0
      (h2m.trans (Nat.ordCompl_dvd m₁ z))
  have hm_odd : Odd m := by
    rw [← Nat.not_even_iff_odd]
    exact mt Even.two_dvd h2m
  have hm_sq : Squarefree m := by
    rw [Nat.squarefree_iff_factorization_le_one hm0]
    intro p
    by_cases hp : p.Prime
    · by_cases hpz : p = z
      · subst p
        simp [m, Nat.factorization_ordCompl]
      by_cases hp2 : p = 2
      · subst p
        rw [Nat.factorization_eq_zero_of_not_dvd h2m]
        omega
      have hp_not_sq : ¬ p ^ 2 ∣ n := by
        intro hp2n
        exact hpz ((honly p).mp ⟨hp, hp2, hp2n⟩)
      have hlt : n.factorization p < 2 := by
        exact lt_of_not_ge (fun h => hp_not_sq ((hp.pow_dvd_iff_le_factorization hn0).mpr h))
      rw [show m.factorization = m₁.factorization.erase z by
        simpa [m] using Nat.factorization_ordCompl m₁ z]
      rw [Finsupp.erase_ne hpz]
      rw [show m₁.factorization = n.factorization.erase 2 by
        simpa [m₁] using Nat.factorization_ordCompl n 2]
      rw [Finsupp.erase_ne hp2]
      omega
    · rw [Nat.factorization_eq_zero_of_not_prime m hp]
      omega
  refine ⟨n.factorization 2, z, m, hz, hz2, hn_split, hm_odd, hm_sq, ?_⟩
  exact Nat.not_dvd_ordCompl hz hm₁0

theorem squareShape_of_mem_h1 {n : ℕ} (hn : n ∈ H1Set) : SquareShape n := by
  rcases hn with ⟨hn, z, -, honly, hze⟩
  obtain ⟨hz, hz2, -⟩ := (honly z).mpr rfl
  exact powerShape_of_unique_repeated (by omega) hn.2.ne' hz hz2 honly hze

/-- Checked `e = 3` specialisation, matching the repeated-prime component of
Hargrave's cube shape.  A cube exclusion theorem can consume this result
without duplicating the factorisation proof. -/
theorem cubeShape_of_unique_repeated_at {n z : ℕ}
    (hn0 : n ≠ 0) (hz : z.Prime) (hz2 : z ≠ 2)
    (honly : ∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z)
    (hz3 : n.factorization z = 3) : PowerShape 3 n :=
  powerShape_of_unique_repeated (by omega) hn0 hz hz2 honly hz3

/-- Exact exponent-three subset used by the merged H2 leaf.  The numerical
bound belongs to that subset's definition but is not needed to construct the
cube shape. -/
theorem cubeShape_of_unique_repeated {n : ℕ}
    (hn : Erdos1052.IsUnitaryPerfect n)
    (hunique : ∃ z : ℕ, z < 1269 ∧
      (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      n.factorization z = 3) : PowerShape 3 n := by
  rcases hunique with ⟨z, -, honly, hz3⟩
  obtain ⟨hz, hz2, -⟩ := (honly z).mpr rfl
  exact cubeShape_of_unique_repeated_at hn.2.ne' hz hz2 honly hz3

/-- Hargrave's unconditional square classification implies the exact H1
finiteness leaf.  Supplying the archive's theorem at `classify` is the only
remaining dependency after `squareShape_of_mem_h1`. -/
theorem h1_of_square_classification
    (classify : ∀ n : ℕ, Erdos1052.IsUnitaryPerfect n → SquareShape n →
      n = 6 ∨ n = 60 ∨ n = 90 ∨ n = 87360) : H1Set.Finite := by
  refine (show (({6, 60, 90, 87360} : Finset ℕ) : Set ℕ).Finite from
    Finset.finite_toSet _).subset ?_
  intro n hn
  rcases classify n hn.1 (squareShape_of_mem_h1 hn) with rfl | rfl | rfl | rfl <;> simp

#print axioms squareShape_of_mem_h1
#print axioms powerShape_of_unique_repeated
#print axioms cubeShape_of_unique_repeated_at
#print axioms cubeShape_of_unique_repeated
#print axioms h1_of_square_classification

end Erdos1052H1HargraveBridge
