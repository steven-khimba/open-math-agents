import OAI.NumberTheory.ABC.Main
import Mathlib.RingTheory.Radical.NatInt
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-!
# A uniform gap consequence of `abc`

This file proves a reusable estimate for two distinct positive natural numbers.
The greatest common divisor is retained when the pair is normalised, so no
coprimality assumption is required in the public theorem.
-/

open OAI.NumberTheory.ABC

namespace ABCUniformGap

private lemma pairwise_sum {x y : ℕ} (hxy : x.Coprime y) :
    ({x, y, x + y} : Set ℕ).Pairwise Nat.Coprime := by
  have hxz : x.Coprime (x + y) := Nat.coprime_self_add_right.mpr hxy
  have hyz : y.Coprime (x + y) := Nat.coprime_add_self_right.mpr hxy.symm
  intro a ha b hb hab
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at ha hb
  rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
    first
    | exact absurd rfl hab
    | assumption
    | exact Nat.Coprime.symm (by assumption)

/-- After dividing two endpoints and their gap by their common gcd, the
radical of the resulting abc triple is controlled by the original endpoints
and the reduced gap. -/
private lemma radical_reduced_le
    {u v x y z : ℕ}
    (hu : 0 < u) (hv : 0 < v) (hy : 0 < y)
    (hxu : x ∣ u) (hzv : z ∣ v) :
    radical (x * y * z) ≤ radical (u * v) * y := by
  have huv : 0 < u * v := mul_pos hu hv
  have hr : 0 < radical (u * v) :=
    OAI.NumberTheory.ABC.Rational.Probes.radical_pos _
  have ht : 0 < radical (u * v) * y := mul_pos hr hy
  apply Nat.le_of_dvd ht
  apply (Nat.prod_primeFactors_dvd_iff ht.ne').mpr
  intro p hp
  have pp := Nat.prime_of_mem_primeFactors hp
  have pd := Nat.dvd_of_mem_primeFactors hp
  have pmem_target : p ∈ (radical (u * v) * y).primeFactors := by
    apply Nat.mem_primeFactors.mpr
    refine ⟨pp, ?_, ht.ne'⟩
    rcases pp.dvd_mul.mp pd with pxy | pz
    · rcases pp.dvd_mul.mp pxy with px | py
      · have puv : p ∣ u * v := dvd_mul_of_dvd_left (px.trans hxu) v
        have pmem : p ∈ (u * v).primeFactors :=
          Nat.mem_primeFactors.mpr ⟨pp, puv, huv.ne'⟩
        have prad : p ∣ radical (u * v) := by
          unfold radical
          exact Finset.dvd_prod_of_mem id pmem
        exact dvd_mul_of_dvd_left prad y
      · exact dvd_mul_of_dvd_right py _
    · have puv : p ∣ u * v := dvd_mul_of_dvd_right (pz.trans hzv) u
      have pmem : p ∈ (u * v).primeFactors :=
        Nat.mem_primeFactors.mpr ⟨pp, puv, huv.ne'⟩
      have prad : p ∣ radical (u * v) := by
        unfold radical
        exact Finset.dvd_prod_of_mem id pmem
      exact dvd_mul_of_dvd_left prad y
  exact pmem_target

/-- A uniform two-point consequence of the constant form of `abc`.

For every positive exponent increment, the larger endpoint is bounded in
terms of the gap and the radical of the product of the two endpoints. -/
theorem uniform_gap (ε : ℝ) (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ u v : ℕ, 0 < u → u < v →
      (v : ℝ) ≤ C * (((v - u) * radical (u * v) : ℕ) : ℝ) ^ (1 + ε) := by
  obtain ⟨K, hK⟩ := abc.variants.lt_constant_mul ε hε
  let C : ℝ := |K| + 1
  refine ⟨C, by dsimp [C]; positivity, ?_⟩
  intro u v hu huv
  let d := v - u
  have hd : 0 < d := Nat.sub_pos_of_lt huv
  have hud : u + d = v := by simp [d, Nat.add_sub_of_le huv.le]
  let g := u.gcd d
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hu
  have hgu : g ∣ u := Nat.gcd_dvd_left _ _
  have hgd : g ∣ d := Nat.gcd_dvd_right _ _
  let x := u / g
  let y := d / g
  let z := x + y
  have hgx : g * x = u := Nat.mul_div_cancel' hgu
  have hgy : g * y = d := Nat.mul_div_cancel' hgd
  have hx : 0 < x := Nat.div_pos (Nat.le_of_dvd hu hgu) hg
  have hy : 0 < y := Nat.div_pos (Nat.le_of_dvd hd hgd) hg
  have hxy : x.Coprime y := Nat.coprime_div_gcd_div_gcd hg
  have hz : 0 < z := by simp [z, hx, hy]
  have hgz : g * z = v := by dsimp only [z]; rw [mul_add, hgx, hgy, hud]
  have hxu : x ∣ u := ⟨g, by rw [mul_comm, hgx]⟩
  have hzv : z ∣ v := ⟨g, by rw [mul_comm, hgz]⟩
  have hrad : radical (x * y * z) ≤ radical (u * v) * y :=
    radical_reduced_le hu (huv.trans' hu) hy hxu hzv
  have habc := hK x y z hx hy hz (pairwise_sum hxy) (by simp [z])
  let q : ℝ := 1 + ε
  have hq : 1 ≤ q := by dsimp [q]; linarith
  have hR0 : 0 ≤ (radical (x * y * z) : ℝ) := by positivity
  have hCk : K ≤ C := by dsimp [C]; exact le_trans (le_abs_self K) (le_add_of_nonneg_right zero_le_one)
  have hz_bound : (z : ℝ) ≤ C * (radical (x * y * z) : ℝ) ^ q := by
    have hpow : 0 ≤ (radical (x * y * z) : ℝ) ^ q := Real.rpow_nonneg hR0 q
    exact habc.le.trans (mul_le_mul_of_nonneg_right hCk hpow)
  have hg_one : (1 : ℝ) ≤ g := by exact_mod_cast hg
  have hg_pow : (g : ℝ) ≤ (g : ℝ) ^ q := by
    calc
      (g : ℝ) = (g : ℝ) ^ (1 : ℝ) := (Real.rpow_one _).symm
      _ ≤ (g : ℝ) ^ q := Real.rpow_le_rpow_of_exponent_le hg_one hq
  have hrad_cast : (radical (x * y * z) : ℝ) ≤ (radical (u * v) * y : ℕ) := by
    exact_mod_cast hrad
  have hgr : g * radical (x * y * z) ≤ d * radical (u * v) := by
    calc
      g * radical (x * y * z) ≤ g * (radical (u * v) * y) :=
        Nat.mul_le_mul_left g hrad
      _ = d * radical (u * v) := by rw [← hgy]; ac_rfl
  have hgr_cast : (g : ℝ) * radical (x * y * z) ≤
      ((d * radical (u * v) : ℕ) : ℝ) := by
    exact_mod_cast hgr
  have hscale : (g : ℝ) * (radical (x * y * z) : ℝ) ^ q ≤
      ((d * radical (u * v) : ℕ) : ℝ) ^ q := by
    calc
      (g : ℝ) * (radical (x * y * z) : ℝ) ^ q
          ≤ (g : ℝ) ^ q * (radical (x * y * z) : ℝ) ^ q :=
            mul_le_mul_of_nonneg_right hg_pow (Real.rpow_nonneg hR0 q)
      _ = ((g : ℝ) * radical (x * y * z)) ^ q :=
            (Real.mul_rpow (by positivity) hR0).symm
      _ ≤ ((d * radical (u * v) : ℕ) : ℝ) ^ q :=
            Real.rpow_le_rpow (by positivity) hgr_cast (by linarith [hε])
  calc
    (v : ℝ) = (g : ℝ) * z := by exact_mod_cast hgz.symm
    _ ≤ (g : ℝ) * (C * (radical (x * y * z) : ℝ) ^ q) :=
      mul_le_mul_of_nonneg_left hz_bound (by positivity)
    _ = C * ((g : ℝ) * (radical (x * y * z) : ℝ) ^ q) := by ring
    _ ≤ C * (((d * radical (u * v) : ℕ) : ℝ) ^ q) :=
      mul_le_mul_of_nonneg_left hscale (by dsimp [C]; positivity)
    _ = C * (((v - u) * radical (u * v) : ℕ) : ℝ) ^ (1 + ε) := by rfl

/-- The two fibres used in the five-term block estimate, over the integers. -/
theorem five_term_identity (z : ℤ) :
    z^2 * (z^2 - 4)^3 + 27 = (z^2 - 1)^2 * (z^4 - 10*z^2 + 27) := by
  ring

end ABCUniformGap

#print axioms ABCUniformGap.uniform_gap

#print axioms ABCUniformGap.five_term_identity
