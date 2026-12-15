import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic

/-!
Reduction of a primitive 4-full sum to the two odd-pair searches used by the
finite sieve.  Enumeration is abstracted by the `complete` hypothesis, so
this file can consume either the recursive Lean enumeration or a separately
proved equivalent sorted list.
-/

namespace Erdos939.OddPair

/-- Divisibility formulation of 4-fullness. -/
def FourFull (n : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ n → p ^ 4 ∣ n

/-- The exact interface expected by the odd-pair sum/difference sieve. -/
def OddPairWitness (candidates : List ℕ) : Prop :=
  ∃ x ∈ candidates, ∃ y ∈ candidates, ∃ z ∈ candidates,
    Odd x ∧ Odd y ∧ 16 ∣ z ∧ Nat.Coprime x y ∧
      ((x % 16 = y % 16 ∧ x = y + z) ∨
       (x % 16 + y % 16 = 16 ∧ x + y = z))

private theorem sixteen_dvd_of_even_fourFull {n : ℕ}
    (hn : Even n) (hfull : FourFull n) : 16 ∣ n := by
  have h := hfull 2 Nat.prime_two hn.two_dvd
  norm_num at h ⊢
  exact h

private theorem odd_of_coprime_even_right {a b : ℕ}
    (hcop : Nat.Coprime a b) (hb : Even b) : Odd a := by
  exact (hcop.of_dvd_right hb.two_dvd).odd_of_right

private theorem odd_of_coprime_even_left {a b : ℕ}
    (hcop : Nat.Coprime a b) (ha : Even a) : Odd b := by
  exact (hcop.symm.of_dvd_right ha.two_dvd).odd_of_right

private theorem odd_residue_sum_sixteen {a b c : ℕ}
    (ha : Odd a) (hb : Odd b) (h16 : 16 ∣ c) (hsum : a + b = c) :
    a % 16 + b % 16 = 16 := by
  have hmodc : c % 16 = 0 := Nat.dvd_iff_mod_eq_zero.mp h16
  have haddmod : (a % 16 + b % 16) % 16 = 0 := by
    rw [← Nat.add_mod, hsum, hmodc]
  have ha0 : a % 16 ≠ 0 := by
    intro h
    have hdiv : 2 ∣ a := dvd_trans (by norm_num : 2 ∣ 16)
      (Nat.dvd_iff_mod_eq_zero.mpr h)
    exact ha.not_two_dvd_nat hdiv
  have hb0 : b % 16 ≠ 0 := by
    intro h
    have hdiv : 2 ∣ b := dvd_trans (by norm_num : 2 ∣ 16)
      (Nat.dvd_iff_mod_eq_zero.mpr h)
    exact hb.not_two_dvd_nat hdiv
  have hal : a % 16 < 16 := Nat.mod_lt _ (by norm_num)
  have hbl : b % 16 < 16 := Nat.mod_lt _ (by norm_num)
  omega

/-- Any positive primitive 4-full solution below `bound` produces exactly one
of the two odd-pair configurations consumed by the sieve. -/
theorem oddPair_of_fourFull_sum
    {bound a b c : ℕ} {candidates : List ℕ}
    (ha : 0 < a) (hb : 0 < b)
    (hcop : Nat.Coprime a b) (hsum : a + b = c)
    (hfa : FourFull a) (hfb : FourFull b) (hfc : FourFull c)
    (hc : c < bound)
    (complete : ∀ n : ℕ, 0 < n → FourFull n → n < bound → n ∈ candidates) :
    OddPairWitness candidates := by
  have hcpos : 0 < c := by omega
  have hac : a < c := by omega
  have hbc : b < c := by omega
  have hma := complete a ha hfa (hac.trans hc)
  have hmb := complete b hb hfb (hbc.trans hc)
  have hmc := complete c hcpos hfc hc
  rcases Nat.even_or_odd a with hae | hao
  · have hbo : Odd b := odd_of_coprime_even_left hcop hae
    have hco : Odd c := by simpa [hsum] using hae.add_odd hbo
    have h16 : 16 ∣ a := sixteen_dvd_of_even_fourFull hae hfa
    have hres : c % 16 = b % 16 := by
      have ha0 : a % 16 = 0 := Nat.dvd_iff_mod_eq_zero.mp h16
      rw [← hsum, Nat.add_mod, ha0, zero_add, Nat.mod_eq_of_lt (Nat.mod_lt _ (by norm_num))]
    have hcb : Nat.Coprime c b := by
      rw [← hsum]
      exact Nat.coprime_add_self_left.mpr hcop
    exact ⟨c, hmc, b, hmb, a, hma, hco, hbo, h16, hcb,
      Or.inl ⟨hres, by omega⟩⟩
  · rcases Nat.even_or_odd b with hbe | hbo
    · have h16 : 16 ∣ b := sixteen_dvd_of_even_fourFull hbe hfb
      have hco : Odd c := by simpa [hsum] using hao.add_even hbe
      have hres : c % 16 = a % 16 := by
        have hb0 : b % 16 = 0 := Nat.dvd_iff_mod_eq_zero.mp h16
        rw [← hsum, Nat.add_mod, hb0, add_zero,
          Nat.mod_eq_of_lt (Nat.mod_lt _ (by norm_num))]
      have hca : Nat.Coprime c a := by
        rw [← hsum]
        exact Nat.coprime_self_add_left.mpr hcop.symm
      exact ⟨c, hmc, a, hma, b, hmb, hco, hao, h16, hca,
        Or.inl ⟨hres, by omega⟩⟩
    · have hce : Even c := by simpa [hsum] using hao.add_odd hbo
      have h16 : 16 ∣ c := sixteen_dvd_of_even_fourFull hce hfc
      have hres := odd_residue_sum_sixteen hao hbo h16 hsum
      exact ⟨a, hma, b, hmb, c, hmc, hao, hbo, h16, hcop,
        Or.inr ⟨hres, hsum⟩⟩

#print axioms oddPair_of_fourFull_sum

end Erdos939.OddPair
