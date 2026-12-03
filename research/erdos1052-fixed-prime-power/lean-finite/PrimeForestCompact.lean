import Mathlib.Topology.Instances.Nat
import Mathlib.Topology.Sequences
import Mathlib.Topology.Instances.Discrete

open Filter
open scoped Topology

namespace Erdos1052

/-- Characteristic functions of finite prime forests have a subsequence
that stabilizes on every bounded initial segment of the primes. -/
theorem forest_subsequence_stabilizes (S : ℕ → Finset ℕ) :
    ∃ (T : Set ℕ) (φ : ℕ → ℕ), StrictMono φ ∧
      ∀ N : ℕ, ∀ᶠ n in atTop, ∀ p < N, p ∈ S (φ n) ↔ p ∈ T := by
  let bits (n p : ℕ) : Fin 2 := if p ∈ S n then 1 else 0
  obtain ⟨v, φ, hφ, ht⟩ := CompactSpace.tendsto_subseq bits
  refine ⟨{p | v p = 1}, φ, hφ, ?_⟩
  intro N
  have he (i : Fin N) : ∀ᶠ n in atTop, bits (φ n) i.val = v i.val := by
    have hc := (tendsto_pi_nhds.mp ht) i.val
    exact hc.eventually ((isOpen_discrete ({v i.val} : Set (Fin 2))).mem_nhds
      (Set.mem_singleton _))
  filter_upwards [eventually_all.mpr he] with n hn
  intro p hp
  have eq := hn (⟨p, hp⟩ : Fin N)
  change p ∈ S (φ n) ↔ v p = 1
  change bits (φ n) p = v p at eq
  rw [← eq]
  simp [bits]

end Erdos1052

#print axioms Erdos1052.forest_subsequence_stabilizes
