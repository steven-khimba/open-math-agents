import Mathlib

open Filter
open scoped BigOperators Topology

namespace Erdos1052

/-- A single subsequence stabilizes all finite colors on all bounded cutoffs.
The limit inherits disjointness and each finite-subset charge bound. -/
theorem colored_forest_limit {ι : Type*} [Fintype ι]
    (S : ℕ → ι → Finset ℕ) (cost : ℕ → ℕ) (e : ℕ)
    (hDisjoint : ∀ n i j, i ≠ j → Disjoint (S n i) (S n j))
    (hBudget : ∀ n i, (∑ p ∈ S n i, cost p) ≤ e) :
    ∃ (T : ι → Set ℕ) (φ : ℕ → ℕ), StrictMono φ ∧
      (∀ N : ℕ, ∀ᶠ n in atTop, ∀ i p, p < N → (p ∈ S (φ n) i ↔ p ∈ T i)) ∧
      (∀ i j, i ≠ j → Disjoint (T i) (T j)) ∧
      (∀ i (F : Finset ℕ), (↑F : Set ℕ) ⊆ T i → (∑ p ∈ F, cost p) ≤ e) := by
  let bits (n : ℕ) (ip : ι × ℕ) : Fin 2 := if ip.2 ∈ S n ip.1 then 1 else 0
  obtain ⟨v, φ, hφ, ht⟩ := CompactSpace.tendsto_subseq bits
  let T (i : ι) : Set ℕ := {p | v (i, p) = 1}
  have hStable (N : ℕ) :
      ∀ᶠ n in atTop, ∀ i p, p < N → (p ∈ S (φ n) i ↔ p ∈ T i) := by
    have he (ip : ι × Fin N) : ∀ᶠ n in atTop, bits (φ n) (ip.1, ip.2.val) =
        v (ip.1, ip.2.val) := by
      have hc := (tendsto_pi_nhds.mp ht) (ip.1, ip.2.val)
      exact hc.eventually ((isOpen_discrete ({v (ip.1, ip.2.val)} : Set (Fin 2))).mem_nhds
        (Set.mem_singleton _))
    filter_upwards [eventually_all.mpr he] with n hn
    intro i p hp
    have heq := hn (i, (⟨p, hp⟩ : Fin N))
    change p ∈ S (φ n) i ↔ v (i, p) = 1
    change bits (φ n) (i, p) = v (i, p) at heq
    rw [← heq]
    simp [bits]
  refine ⟨T, φ, hφ, hStable, ?_, ?_⟩
  · intro i j hij
    apply Set.disjoint_left.mpr
    intro p hpi hpj
    obtain ⟨n, hn⟩ := (hStable (p + 1)).exists
    exact (Finset.disjoint_left.mp (hDisjoint (φ n) i j hij))
      ((hn i p (by omega)).2 hpi) ((hn j p (by omega)).2 hpj)
  · intro i F hFT
    obtain ⟨n, hn⟩ := (hStable (F.sup id + 1)).exists
    have hsub : F ⊆ S (φ n) i := by
      intro p hp
      have hle : p ≤ F.sup id := Finset.le_sup (f := id) hp
      exact (hn i p (by omega)).2 (hFT hp)
    exact (Finset.sum_le_sum_of_subset_of_nonneg hsub
      (fun _ _ _ => Nat.zero_le _)).trans (hBudget (φ n) i)

end Erdos1052

#print axioms Erdos1052.colored_forest_limit
