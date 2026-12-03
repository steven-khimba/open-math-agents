import Mathlib

open Filter

namespace Erdos1052

/-- Uniform tails let stabilized finite products recover the exact abundance.
If every finite witness is strictly below the target, no finite cutoff of
the limiting support can already carry the full product. -/
theorem stabilized_abundance_limit (truncated abundance error : ℕ → ℝ) (target : ℝ)
    (hAbundance : Tendsto abundance atTop (nhds target))
    (hError : Tendsto error atTop (nhds 0))
    (hStrict : ∀ n, abundance n < target)
    (hStable : ∀ k, ∀ᶠ n in atTop,
      truncated k ≤ abundance n ∧ abundance n ≤ truncated k + error k) :
    Tendsto truncated atTop (nhds target) ∧ ∀ k, truncated k < target := by
  have hUpper (k : ℕ) : truncated k < target := by
    obtain ⟨n, hn⟩ := (hStable k).exists
    exact hn.1.trans_lt (hStrict n)
  have hLower (k : ℕ) : target - error k ≤ truncated k := by
    have hh : target ≤ truncated k + error k :=
      le_of_tendsto hAbundance ((hStable k).mono (fun _ hn => hn.2))
    linarith
  have hLeft : Tendsto (fun k => target - error k) atTop (nhds target) := by
    simpa using (tendsto_const_nhds.sub hError :
      Tendsto (fun k => target - error k) atTop (nhds (target - 0)))
  exact ⟨tendsto_of_tendsto_of_tendsto_of_le_of_le hLeft tendsto_const_nhds
    hLower (fun k => (hUpper k).le), hUpper⟩

#print axioms stabilized_abundance_limit

end Erdos1052
