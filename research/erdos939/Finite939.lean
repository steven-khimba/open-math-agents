import OAI.NumberTheory.ABC.Main
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.GCongr

/-!
An abc consequence for Erdős problem 939 at `r = 4`.

There are only finitely many pairwise-coprime positive triples of 4-full
natural numbers satisfying `a + b = c`.  This does not decide whether such a
triple exists.
-/

def Nat.Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p ^ k ∣ n

namespace Erdos939

open OAI.NumberTheory.ABC

private theorem full_mul {k x y : ℕ} (hx : 0 < x) (hy : 0 < y)
    (hxf : k.Full x) (hyf : k.Full y) : k.Full (x * y) := by
  intro p hp
  obtain ⟨pp, hd, _⟩ := Nat.mem_primeFactors.mp hp
  rcases pp.dvd_mul.mp hd with hpx | hpy
  · exact dvd_mul_of_dvd_left (hxf p (Nat.mem_primeFactors.mpr ⟨pp, hpx, hx.ne'⟩)) y
  · exact dvd_mul_of_dvd_right (hyf p (Nat.mem_primeFactors.mpr ⟨pp, hpy, hy.ne'⟩)) x

private theorem radical_pow_dvd_of_full {k n : ℕ} (hf : k.Full n) : radical n ^ k ∣ n := by
  unfold radical
  rw [← Finset.prod_pow]
  refine Finset.prod_dvd_of_isRelPrime ?_ hf
  intro p hp q hq hn
  exact Nat.coprime_iff_isRelPrime.mp
    (Nat.coprime_pow_primes _ _ (Nat.prime_of_mem_primeFactors hp)
      (Nat.prime_of_mem_primeFactors hq) hn)

/-- Positive pairwise-coprime 4-full solutions of `a + b = c`. -/
def FourFullTriples : Set (ℕ × ℕ × ℕ) :=
  {(a, b, c) | 0 < a ∧ 0 < b ∧ 0 < c ∧
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime ∧ a + b = c ∧
    (4).Full a ∧ (4).Full b ∧ (4).Full c}

/-- The `r = 4` solutions in Erdős problem 939 form a finite set. -/
theorem fourFullTriples_finite : FourFullTriples.Finite := by
  apply (abc (1 / 3 : ℝ) (by norm_num)).subset
  rintro ⟨a, b, c⟩ ⟨ha, hb, hc, hcop, hab, hfa, hfb, hfc⟩
  refine ⟨ha, hb, hc, hcop, hab, ?_⟩
  have habpos : 0 < a * b := Nat.mul_pos ha hb
  have habcpos : 0 < a * b * c := Nat.mul_pos habpos hc
  have hfull : (4).Full (a * b * c) :=
    full_mul habpos hc (full_mul ha hb hfa hfb) hfc
  have hdiv : radical (a * b * c) ^ 4 ∣ a * b * c :=
    radical_pow_dvd_of_full hfull
  have hradNat : radical (a * b * c) ^ 4 ≤ a * b * c :=
    Nat.le_of_dvd habcpos hdiv
  have hac : a < c := by omega
  have hbc : b < c := by omega
  have hnat : radical (a * b * c) ^ 4 < c ^ 3 := hradNat.trans_lt (by
    rw [pow_three, ← mul_assoc]
    exact Nat.mul_lt_mul_of_pos_right (Nat.mul_lt_mul_of_lt_of_lt hac hbc) hc)
  let R : ℝ := radical (a * b * c)
  have hR : 0 < R := Nat.cast_pos.mpr
    (OAI.NumberTheory.ABC.Rational.Probes.radical_pos _)
  change R ^ (1 + (1 / 3 : ℝ)) < (c : ℝ)
  apply lt_of_pow_lt_pow_left₀ 3 (by positivity)
  rw [← Real.rpow_mul_natCast hR.le, show (1 + (1 / 3 : ℝ)) * (3 : ℕ) = ((4 : ℕ) : ℝ) by norm_num,
    Real.rpow_natCast]
  unfold R
  exact_mod_cast hnat

#print axioms fourFullTriples_finite

end Erdos939
