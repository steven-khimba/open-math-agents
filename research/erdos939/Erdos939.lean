import Finite939
import Mathlib.Algebra.GCDMonoid.Finset

/- Definitions from google-deepmind/formal-conjectures, Apache 2.0.
   FormalConjecturesForMathlib/Data/Nat/Prime/Finset.lean and
   FormalConjectures/ErdosProblems/939.lean. -/
@[reducible] def Finset.Coprime (S : Finset ℕ) : Prop := S.gcd id = 1

namespace Erdos939

def Erdos939Sums (r : ℕ) :=
    {S : Finset ℕ | S.card = r - 2 ∧ S.Coprime ∧ r.Full (∑ s ∈ S, s) ∧
      ∀ s ∈ S, 0 < s ∧ r.Full s}

theorem finite_four : (Erdos939Sums 4).Finite := by
  apply (fourFullTriples_finite.image (fun t => ({t.1, t.2.1} : Finset ℕ))).subset
  rintro S ⟨hcard, hg, hs, hall⟩
  obtain ⟨a,b,hab,rfl⟩ := Finset.card_eq_two.mp hcard
  obtain ⟨ha,hfa⟩ := hall a (by simp)
  obtain ⟨hb,hfb⟩ := hall b (by simp)
  simp only [Finset.sum_insert (by simpa using hab : a ∉ ({b} : Finset ℕ)),
    Finset.sum_singleton] at hs
  have cop : Nat.Coprime a b := by
    simpa [Finset.Coprime, Finset.gcd_insert, Finset.gcd_singleton, gcd_eq_nat_gcd, Nat.Coprime] using hg
  have ac := Nat.coprime_self_add_right.mpr cop
  have bc := Nat.coprime_add_self_right.mpr cop.symm
  refine ⟨(a,b,a+b), ⟨ha,hb,by omega,?_,rfl,hfa,hfb,hs⟩,rfl⟩
  intro x hx y hy hne
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first | exact (hne rfl).elim | exact cop | exact cop.symm | exact ac |
            exact ac.symm | exact bc | exact bc.symm

#print axioms finite_four
end Erdos939
