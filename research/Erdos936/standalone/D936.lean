/-
Erdős 936 · Lean formalisation by Steven Kearney <steven@khimba.ai>
Developed with OpenAI Codex, 12 December 2026. Apache-2.0.
Adapted definitions from the Formal Conjectures Authors. See D936.lean for source credits.
-/
import OAI.NumberTheory.ABC.FiniteObstruction
import OAI.NumberTheory.ABC.Rational.Reduction
import OAI.NumberTheory.ABC.Rational.Deduction
import Mathlib.NumberTheory.Primorial
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr

/-!
Erdős 936 from the exceptional-range argument at η = 1/4.
Apache 2.0. Definitions adapted from Formal Conjectures (copyright The Formal
Conjectures Authors, pin 9097e2f90e66d2f6244209cb1c07f7120d17ec53).
The exceptional height lemma is adapted from OpenAI math, commit
0a7d702ba75db81ba09de7600adeefcd637588c1, ABC/Rational/Deduction.lean.
The elementary product and primorial arguments adapt Left to Solve proofs
Erdos936.erdos_936.variants.factorial_add_one.R1.{H1,H2,H3.R1.H2,H3.R1.H3}
at e123e2b36501ac044cc3c7a538c70b62c26bad82, including work by
@NoahPuckett-IO, @thatoneguy006 and @sebastianbachmaier. See ../NOTICE and ../LICENSE.
-/
open Filter OAI.NumberTheory.ABC OAI.NumberTheory.ABC.Rational
def Nat.Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n
abbrev Nat.Powerful : ℕ → Prop := (2).Full
def Erdos936.EventuallyNotPowerful (a : ℕ → ℕ) : Prop :=
  atTop.Eventually (fun n => ¬ (a n).Powerful)

namespace D936
private theorem exceptional_bound (hf : Forbidden) {η : ℝ} (hη : 0 < η) (hη' : η ≤ 1) :
    ∃ B : ℝ, ∀ t : Triple, t.R ≤ (1 - η) * t.H → t.H ≤ B := by
  obtain ⟨P, hP, rfl, _⟩ := Param.choose hη hη'
  by_contra! hu
  have h : ∀ s : Finset Triple, (∀ t ∈ s, P.Bad t) →
      ∃ y : Triple, P.Bad y ∧ ∀ t ∈ s, P.scale.separation * t.H ≤ y.H := by
    intro s _
    obtain ⟨B, hB⟩ := (s.finite_toSet.image (fun t => P.scale.separation * t.H)).bddAbove
    obtain ⟨y, hyR, hyH⟩ := hu (max ((P.k : ℝ) ^ 3) B)
    exact ⟨y, ⟨le_trans (le_max_left ..) hyH.le, hyR⟩, fun t ht =>
      le_trans (hB (Set.mem_image_of_mem _ ht)) ((le_max_right ..).trans hyH.le)⟩
  obtain ⟨t, hbad, hspace⟩ := exists_seq_of_forall_finset_exists P.Bad
    (fun x y => P.scale.separation * x.H ≤ y.H) h
  exact hf P hP (fun i => t i.val) (fun i => hbad i.val)
    (fun i j => hspace i.val j.val)

private theorem cutoff (hf : Forbidden) :
    ∀ᶠ c : ℕ in atTop, ∀ b : ℕ, 0 < b → 1 + b = c →
      c ^ 3 < radical (b * c) ^ 4 := by
  obtain ⟨B,hB⟩ := exceptional_bound hf (η := 1/4) (by norm_num) (by norm_num)
  obtain ⟨N,hN⟩ := exists_nat_gt (Real.exp B)
  filter_upwards [eventually_ge_atTop N] with c hc
  intro b hb he
  by_contra! h
  let t : Triple := ⟨1,b,c,one_pos,hb,he,Nat.coprime_one_left _⟩
  have hr : 0 < radical (b*c) := Finset.prod_pos fun _ hp =>
    (Nat.prime_of_mem_primeFactors hp).pos
  have hl := Real.log_le_log (by exact_mod_cast (pow_pos hr 4) :
      (0 : ℝ) < (radical (b*c) : ℝ)^4)
      (by exact_mod_cast h : (radical (b*c) : ℝ)^4 ≤ (c : ℝ)^3)
  rw [Real.log_pow, Real.log_pow] at hl
  have ht : t.R ≤ (1 - 1 / 4) * t.H := by
    change Real.log (radical (1*b*c)) ≤ (1 - 1 / 4) * Real.log c
    rw [one_mul]
    norm_num at hl
    linarith
  have hg : Real.exp B < (c : ℝ) := hN.trans_le (by exact_mod_cast hc)
  exact (not_lt_of_ge (hB t ht)) ((Real.lt_log_iff_exp_lt (by exact_mod_cast t.cpos)).mpr hg)

private theorem small {x y c : ℕ} (hx : 0 < x) (hy : 0 < y)
    (hs : radical x ^ 4 ≤ c) (hle : y ≤ c) (hp : y.Powerful) :
    radical (x*y) ^ 4 ≤ c ^ 3 := by
  have hd : radical y ^ 2 ∣ y := by
    unfold radical
    rw [← Finset.prod_pow]
    refine Finset.prod_dvd_of_isRelPrime ?_ hp
    intro p hp q hq hn
    exact Nat.coprime_iff_isRelPrime.mp
      (Nat.coprime_pow_primes _ _ (Nat.prime_of_mem_primeFactors hp)
        (Nat.prime_of_mem_primeFactors hq) hn)
  have hr : radical (x*y) ≤ radical x * radical y := by
    unfold radical
    rw [Nat.primeFactors_mul hx.ne' hy.ne', ← Finset.prod_union_inter]
    exact Nat.le_mul_of_pos_right _ (Finset.prod_pos fun p h =>
      (Nat.prime_of_mem_primeFactors (Finset.mem_inter.mp h).1).pos)
  calc
    _ ≤ (radical x * radical y)^4 := Nat.pow_le_pow_left hr _
    _ = radical x ^ 4 * (radical y ^ 2)^2 := by ring
    _ ≤ c * c^2 := Nat.mul_le_mul hs (Nat.pow_le_pow_left ((Nat.le_of_dvd hy hd).trans hle) _)
    _ = _ := by ring

theorem neighbours (hf : Forbidden) (f : ℕ → ℕ) (ht : Tendsto f atTop atTop)
    (hs : ∀ᶠ n in atTop, radical (f n) ^ 4 ≤ f n) :
    Erdos936.EventuallyNotPowerful (fun n => f n + 1) ∧
    Erdos936.EventuallyNotPowerful (fun n => f n - 1) := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (cutoff hf)
  apply eventually_and.1
  filter_upwards [ht.eventually (eventually_ge_atTop N),
    ht.eventually (eventually_ge_atTop 2), hs] with n hn hn' hr
  constructor
  · intro hp
    exact (hN (f n + 1) (by omega) (f n) (by omega) (by omega)).not_ge
      (small (by omega) (by omega) (hr.trans (by omega)) le_rfl hp)
  · intro hp
    have h := hN (f n) hn (f n - 1) (by omega) (by omega)
    rw [mul_comm] at h
    exact h.not_ge (small (by omega) (by omega) hr (by omega) hp)

theorem powers (hf : Forbidden) :
    Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1) ∧
    Erdos936.EventuallyNotPowerful (fun n => 2 ^ n - 1) := by
  have ht : Tendsto (fun n : ℕ => (2 : ℕ)^n) atTop atTop :=
    tendsto_atTop_mono (fun n => (Nat.lt_two_pow_self (n := n)).le) tendsto_id
  apply neighbours hf (fun n => 2^n) ht
  filter_upwards [eventually_ge_atTop 1, ht.eventually (eventually_ge_atTop 16)] with n hn h
  unfold radical
  rw [Nat.primeFactors_pow _ (by omega), Nat.Prime.primeFactors Nat.prime_two,
    Finset.prod_singleton]
  exact h

theorem factorials (hf : Forbidden) :
    Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1) ∧
    Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1) := by
  apply neighbours hf Nat.factorial (tendsto_atTop_mono (fun n => Nat.self_le_factorial n) tendsto_id)
  filter_upwards [Nat.eventually_mul_pow_lt_factorial_sub 1 (4 ^ 4) 0] with n hn
  have hr : radical (Nat.factorial n) ≤ primorial n := by
    unfold radical primorial
    apply Finset.prod_le_prod_of_subset_of_one_le
    · intro p hp
      have hpp := Nat.prime_of_mem_primeFactors hp
      have hd := Nat.dvd_of_mem_primeFactors hp
      rw [hpp.dvd_factorial] at hd
      simp [Finset.mem_filter, Finset.mem_range, hpp]
      omega
    · intro p hp _
      exact (Finset.mem_filter.mp hp).2.one_le
  simp only [one_mul, Nat.sub_zero] at hn
  rw [← pow_mul, mul_comm 4 n, pow_mul] at hn
  exact (Nat.pow_le_pow_left (hr.trans (primorial_le_four_pow n)) 4).trans hn.le
end D936

namespace Erdos936.erdos_936.variants

private theorem finiteList : Forbidden :=
  OAI.NumberTheory.ABC.Rational.forbidden finite_obstruction

theorem two_pow_add_one :
    Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1) :=
  (D936.powers finiteList).1
#print axioms two_pow_add_one

theorem two_pow_sub_one :
    Erdos936.EventuallyNotPowerful (fun n => 2 ^ n - 1) :=
  (D936.powers finiteList).2
#print axioms two_pow_sub_one

theorem factorial_add_one :
    Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1) :=
  (D936.factorials finiteList).1
#print axioms factorial_add_one

theorem factorial_sub_one :
    Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1) :=
  (D936.factorials finiteList).2
#print axioms factorial_sub_one

end Erdos936.erdos_936.variants
