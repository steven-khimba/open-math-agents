import Row6Main
import Erdos1052HargraveBridge

/-! Locally compose Hargrave's reconstructed cube theorem with the exact
factorisation hypotheses of the exponent-three subset of H2. -/

namespace Erdos1052CubeArchiveIntegration

theorem no_unitary_perfect_cube {n : ℕ} (hn : Erdos1052.IsUnitaryPerfect n)
    (hunique : ∃ z : ℕ, z < 1269 ∧
      (∀ p : ℕ, p.Prime ∧ p ≠ 2 ∧ p ^ 2 ∣ n ↔ p = z) ∧
      n.factorization z = 3) : False := by
  obtain ⟨a, z, m, hz, hz2, heq, ho, hs, hzm⟩ :=
    Erdos1052H1HargraveBridge.cubeShape_of_unique_repeated hn hunique
  exact Row6.theoremP3_unconditional hz hz2 n a m hn heq ho hs hzm

#print axioms no_unitary_perfect_cube

end Erdos1052CubeArchiveIntegration
