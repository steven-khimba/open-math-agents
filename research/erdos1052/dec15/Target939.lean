import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Data.Nat.Factorization.Basic

/-! Erdős 939. Target adapted from Formal Conjectures, Apache 2.0,
copyright 2025 the Formal Conjectures Authors, rev 9097e2f90e66d2f6244209cb1c07f7120d17ec53.
Names are local to permit comparison with the official definitions. -/
namespace Erdos939.Target

def Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p ^ k ∣ n
def Coprime (S : Finset ℕ) : Prop := S.gcd id = 1
def Sums (r : ℕ) :=
    {S : Finset ℕ | S.card = r - 2 ∧ Coprime S ∧ Full r (∑ s ∈ S, s) ∧
      ∀ s ∈ S, 0 < s ∧ Full r s}

def Question : Prop := ∀ r ≥ 4, (Sums r).Nonempty

theorem empty_of_no_sum (noSum : ∀ a b : ℕ, 0 < a → 0 < b → a.Coprime b →
    Full 4 a → Full 4 b → Full 4 (a+b) → False) : Sums 4 = ∅ := by
  apply Set.eq_empty_of_forall_notMem
  intro S hs
  obtain ⟨hcard,hg,hfull,hall⟩ := hs
  obtain ⟨a,b,hab,rfl⟩ := Finset.card_eq_two.mp hcard
  obtain ⟨ha,hfa⟩ := hall a (by simp)
  obtain ⟨hb,hfb⟩ := hall b (by simp)
  simp only [Finset.sum_insert (by simpa using hab : a ∉ ({b} : Finset ℕ)),
    Finset.sum_singleton] at hfull
  have cop : Nat.Coprime a b := by
    simpa [Coprime, Finset.gcd_insert, Finset.gcd_singleton, gcd_eq_nat_gcd, Nat.Coprime] using hg
  exact noSum a b ha hb cop hfa hfb hfull

theorem refute_of_empty (h : Sums 4 = ∅) : ¬ Question := by
  intro yes
  obtain ⟨S,hs⟩ := yes 4 le_rfl
  rw [h] at hs
  exact hs

end Erdos939.Target
