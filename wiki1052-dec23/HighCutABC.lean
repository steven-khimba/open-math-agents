import OAI.NumberTheory.ABC.Main

-- Arithmetic input for HighCut.md from OpenAI's classical abc theorem.
open Finset
theorem highCutABC :
    ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ b : ℕ, 0 < b →
      ((b + 1 : ℕ) : ℝ) <
        K * ((∏ p ∈ (b * (b + 1)).primeFactors, p : ℕ) : ℝ) ^ (1 + ε) := by
  intro ε hε
  obtain ⟨K, hK⟩ := OAI.NumberTheory.ABC.abc.variants.lt_constant_mul ε hε
  refine ⟨K, fun b hb => ?_⟩
  have hc : ({1, b, b + 1} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hne
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hne rfl).elim | simp [Nat.coprime_self_add_right, Nat.coprime_self_add_left, Nat.coprime_add_self_right]
  simpa only [one_mul, OAI.NumberTheory.ABC.radical, id_eq] using hK 1 b (b + 1) (by decide) hb (by omega) hc (Nat.add_comm 1 b)

#print axioms highCutABC
