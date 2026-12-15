import CompletionForest

/-!
For fixed b = 2^a c and u = σ*(b), the simple odd primes in a valid
completion are forced. All are bounded by a prime divisor of u outside 2b.
This does not bound a or c.
-/
namespace CompletionForest

def Fits (b u : ℕ) (S : Finset ℕ) : Prop :=
  (∀ p ∈ S, p.Prime ∧ ¬ p ∣ 2 * b) ∧
  u * (∏ p ∈ S, (1 + p)) = (2 * b) * ∏ p ∈ S, p

theorem unique_completion {b u : ℕ} (hb : b ≠ 0) {S T : Finset ℕ}
    (hS : Fits b u S) (hT : Fits b u T) : S = T := by
  ext p
  exact (mem_iff_seedClosure hb hS.1 hS.2).trans (mem_iff_seedClosure hb hT.1 hT.2).symm

theorem largest_is_forced {b u : ℕ} {S : Finset ℕ}
    (hS : Fits b u S) (hne : S.Nonempty) : S.max' hne ∣ u := by
  have hodd : ∀ p ∈ S, p ≠ 2 := by
    rintro p hp rfl
    exact (hS.1 2 hp).2 (dvd_mul_right 2 b)
  have hm := Finset.max'_mem S hne
  have hp := (hS.1 _ hm).1
  have hne2 := hodd _ hm
  rcases simple_prime_has_supplier (fun q hq => (hS.1 q hq).1) hm hS.2 with hu | ⟨q,hq,hd⟩
  · exact hu
  · have hlt := supplier_lt (by have := hp.two_le; omega : 3 ≤ S.max' hne)
      (hp.odd_of_ne_two hne2) ((hS.1 q hq).1.odd_of_ne_two (hodd _ hq)) hd
    exact False.elim ((Finset.le_max' S q hq).not_gt hlt)

theorem completion_cap {b u M : ℕ} {S : Finset ℕ}
    (hS : Fits b u S) (hM : ∀ p : ℕ, p.Prime → ¬ p ∣ 2 * b → p ∣ u → p ≤ M) :
    ∀ q ∈ S, q ≤ M := by
  intro q hq
  have hn : S.Nonempty := ⟨q,hq⟩
  have hm := hS.1 _ (Finset.max'_mem S hn)
  exact (Finset.le_max' S q hq).trans (hM _ hm.1 hm.2 (largest_is_forced hS hn))

/-- Each prime in the completion is at most the largest individual seed factor. -/
theorem component_cap {b a M : ℕ} {S R : Finset ℕ} (E : ℕ → ℕ)
    (hS : Fits b ((2^a+1) * ∏ r ∈ R, (r^E r+1)) S)
    (hA : 2^a+1 ≤ M) (hR : ∀ r ∈ R, r^E r+1 ≤ M) :
    ∀ q ∈ S, q ≤ M := by
  apply completion_cap hS
  intro p hp _ hd
  rcases hp.dvd_or_dvd hd with h | h
  · exact (Nat.le_of_dvd (Nat.succ_pos _) h).trans hA
  · obtain ⟨r, hr, hdiv⟩ := (hp.prime.dvd_finsetProd_iff (fun r : ℕ => r^E r+1)).mp h
    exact (Nat.le_of_dvd (Nat.succ_pos _) hdiv).trans (hR r hr)

#print axioms unique_completion
#print axioms largest_is_forced
#print axioms completion_cap
#print axioms component_cap

end CompletionForest
