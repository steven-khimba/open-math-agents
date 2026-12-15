import Mathlib

/-!
Interface check for PR 275092. Both inputs below are hypotheses.
The OAI library is not part of the upstream checker environment.
See OAI/NumberTheory/ABC/Main.lean (abc.variants.lt_constant_mul)
and OAI/NumberTheory/ABC/Effective/Main.lean (explicit_abc_bound)
at openai/math commit 0a7d702ba75db81ba09de7600adeefcd637588c1.
-/
namespace H2ABCBridge

open UniqueFactorizationMonoid

def H1 : Prop :=
  ∃ K : ℕ, ∀ a b c : ℕ, 0 < a → 0 < b → a + b = c → Nat.Coprime a b →
    c ≤ K * radical (a * b * c) ^ 2

-- OAI/NumberTheory/ABC/Basic.lean uses the product definition.
def oaiRadical (n : ℕ) : ℕ := n.primeFactors.prod id

lemma radical_agrees (n : ℕ) : oaiRadical n = radical n := by
  rw [Nat.radical_eq_prod_primeFactors]
  rfl

theorem of_effective (cutoff : ℝ → ℕ)
    (bound : ∀ δ : ℝ, 0 < δ → ∀ a b c : ℕ, 0 < a → 0 < b →
      a + b = c → Nat.Coprime a b →
      (c : ℝ) ≤ (cutoff δ : ℝ) * (oaiRadical (a * b * c) : ℝ) ^ (1 + δ)) : H1 := by
  refine ⟨cutoff 1, ?_⟩
  intro a b c ha hb hab hc
  have hh := bound 1 one_pos a b c ha hb hab hc
  rw [show (1 : ℝ) + 1 = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, radical_agrees] at hh
  exact_mod_cast hh

theorem of_classical
    (bound : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ,
      ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (oaiRadical (a * b * c) : ℝ) ^ (1 + ε)) : H1 := by
  obtain ⟨K, hK⟩ := bound 1 one_pos
  obtain ⟨N, hN⟩ := exists_nat_gt K
  refine ⟨N, ?_⟩
  intro a b c ha hb he hco
  have hac : Nat.Coprime a c := by rw [← he, Nat.coprime_self_add_right]; exact hco
  have hbc : Nat.Coprime b c := by rw [← he, add_comm, Nat.coprime_self_add_right]; exact hco.symm
  have hp : ({a,b,c} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hne
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hne rfl).elim | assumption | exact hco.symm | exact hac.symm | exact hbc.symm
  have hh := hK a b c ha hb (by omega) hp he
  rw [show (1 : ℝ) + 1 = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, radical_agrees] at hh
  have hle := hh.le.trans (mul_le_mul_of_nonneg_right hN.le (sq_nonneg _))
  exact_mod_cast hle

end H2ABCBridge
#print axioms H2ABCBridge.of_effective
#print axioms H2ABCBridge.of_classical
