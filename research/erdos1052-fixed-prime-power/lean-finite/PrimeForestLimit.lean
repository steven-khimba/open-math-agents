import PrimeForestCompact
import Balance

open Filter
open scoped BigOperators

namespace UnitaryBalance

theorem limit_prime_forest {q e : ℕ} (hq : q.Prime) (hq2 : q ≠ 2)
    (a : ℕ → ℕ) (S : ℕ → Finset ℕ)
    (hS : ∀ n p, p ∈ S n → p.Prime ∧ p ≠ 2 ∧ p ≠ q)
    (hB : ∀ n, (2 ^ a n + 1) * (q ^ e + 1) * ∏ p ∈ S n, (p + 1) =
      2 ^ (a n + 1) * q ^ e * ∏ p ∈ S n, p) :
    ∃ (T : Set ℕ) (φ : ℕ → ℕ),
      StrictMono φ ∧
      (∀ N : ℕ, ∀ᶠ n in atTop, ∀ p < N, p ∈ S (φ n) ↔ p ∈ T) ∧
      (∀ p ∈ T, p.Prime ∧ p ≠ 2 ∧ p ≠ q) ∧
      (∀ p ∈ T, ∀ r : ℕ, r.Prime → r ≠ 2 → r ≠ q → r ∣ p + 1 → r ∈ T) ∧
      (∀ p ∈ T, ∀ t ∈ T, ∀ r : ℕ, r.Prime → r ≠ 2 → r ≠ q →
        r ∣ p + 1 → r ∣ t + 1 → p = t) ∧
      (∀ F : Finset ℕ, (↑F : Set ℕ) ⊆ T → ∑ p ∈ F, (p + 1).factorization q ≤ e) := by
  obtain ⟨T, φ, hφ, hprefix⟩ := Erdos1052.forest_subsequence_stabilizes S
  refine ⟨T, φ, hφ, hprefix, ?_, ?_, ?_, ?_⟩
  · intro p hp
    obtain ⟨N, hN⟩ := eventually_atTop.mp (hprefix (p + 1))
    have hmem : p ∈ S (φ N) := (hN N le_rfl p (by omega)).2 hp
    exact hS (φ N) p hmem
  · intro p hp r hr hr2 hrq hd
    obtain ⟨N, hN⟩ := eventually_atTop.mp (hprefix (p + r + 1))
    have hmem : p ∈ S (φ N) := (hN N le_rfl p (by omega)).2 hp
    apply (hN N le_rfl r (by omega)).1
    exact ordinaryPrimeIsForced hq hr hr2 hrq (fun u hu => (hS (φ N) u hu).1) (hB (φ N)) hmem hd
  · intro p hp t ht r hr hr2 hrq hdp hdt
    obtain ⟨N, hN⟩ := eventually_atTop.mp (hprefix (p + t + 1))
    have hpmem : p ∈ S (φ N) := (hN N le_rfl p (by omega)).2 hp
    have htmem : t ∈ S (φ N) := (hN N le_rfl t (by omega)).2 ht
    exact ordinaryPrimeSupplierUnique hq hr hr2 hrq (fun u hu => (hS (φ N) u hu).1)
      (hB (φ N)) hpmem htmem hdp hdt
  · intro F hFT
    obtain ⟨N, hN⟩ := eventually_atTop.mp (hprefix (F.sup id + 1))
    have hsub : F ⊆ S (φ N) := by
      intro p hp
      have hle : p ≤ F.sup id := Finset.le_sup (f := id) hp
      exact (hN N le_rfl p (by omega)).2 (hFT hp)
    have hnot : q ∉ S (φ N) := fun hmem => (hS (φ N) q hmem).2.2 rfl
    have hQ := corePrimeBudget hq hq2 hnot (fun p hp => (hS (φ N) p hp).1) (hB (φ N))
    have hSum : (∑ p ∈ F, (p + 1).factorization q) ≤
        ∑ p ∈ S (φ N), (p + 1).factorization q :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => Nat.zero_le _)
    omega

end UnitaryBalance

#print axioms UnitaryBalance.limit_prime_forest
