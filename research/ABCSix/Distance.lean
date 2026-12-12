import UniformGap

/-!
# A two-point radical separation estimate

A single bound in terms of the larger endpoint handles both orders of the
powerful integer and its small-radical neighbour.
-/

open OAI.NumberTheory.ABC

namespace ABCUniformGap

private lemma radical_mul_le (a b : ℕ) :
    radical (a * b) ≤ radical a * radical b := by
  have radical_eq (n : ℕ) :
      radical n = UniqueFactorizationMonoid.radical n := by
    rw [Nat.radical_eq_prod_primeFactors]
    rfl
  rw [radical_eq, radical_eq, radical_eq]
  exact Nat.le_of_dvd
    (Nat.mul_pos (Nat.radical_pos a) (Nat.radical_pos b))
    UniqueFactorizationMonoid.radical_mul_dvd

/-- A factorised version of `uniform_gap`: the radical of the product may be
replaced by the product of the two radicals.  This is the exact estimate used
before inserting the special radical bounds for squares, cubes, powers,
factorials, or powerful integers. -/
theorem radical_separation (eps : ℝ) (heps : 0 < eps) :
    ∃ C : ℝ, 0 < C ∧ ∀ u v : ℕ, 0 < u → u < v →
      (v : ℝ) ≤ C *
        (((v - u) * radical u * radical v : ℕ) : ℝ) ^ (1 + eps) := by
  obtain ⟨C, hC, hgap⟩ := uniform_gap eps heps
  refine ⟨C, hC, ?_⟩
  intro u v hu huv
  have hbase :
      (v - u) * radical (u * v) ≤
        (v - u) * radical u * radical v := by
    simpa [mul_assoc] using Nat.mul_le_mul_left (v - u) (radical_mul_le u v)
  have hcast :
      (((v - u) * radical (u * v) : ℕ) : ℝ) ≤
        (((v - u) * radical u * radical v : ℕ) : ℝ) := by
    exact_mod_cast hbase
  have hpow :
      (((v - u) * radical (u * v) : ℕ) : ℝ) ^ (1 + eps) ≤
        (((v - u) * radical u * radical v : ℕ) : ℝ) ^ (1 + eps) :=
    Real.rpow_le_rpow (by positivity) hcast (by linarith)
  exact (hgap u v hu huv).trans
    (mul_le_mul_of_nonneg_left hpow hC.le)

/-- Uniform in both orders of the two endpoints. The radical hypotheses hold
for a small-radical integer x and any powerful y, respectively. -/
theorem powerful_distance (ε : ℝ) (hε : 0 < ε) (hlt : ε < 1 / 2) :
    ∃ K : ℝ, 0 < K ∧ ∀ x y : ℕ, 0 < x → 0 < y → x ≠ y →
      (radical x : ℝ) ≤ (x : ℝ) ^ (ε / 2) → radical y ^ 2 ≤ y →
      (x : ℝ) ^ (1 / 2 - ε) ≤ K * ((max x y - min x y : ℕ) : ℝ) := by
  let a := 1 - ε / 2
  have ha : 0 < a := by dsimp [a]; linarith
  have hq : 0 < 1 / a - 1 := by
    rw [sub_pos, lt_div_iff₀ ha]
    dsimp [a]
    linarith
  obtain ⟨C, hC, hsep⟩ := radical_separation _ hq
  refine ⟨C ^ a, Real.rpow_pos_of_pos hC _, ?_⟩
  intro x y hx hy hne hxrad hyrad
  let H := max x y
  let d := H - min x y
  have hH : (0 : ℝ) < H := by exact_mod_cast (hx.trans_le (le_max_left x y))
  have hgap : (H : ℝ) ≤ C * (((d * radical x * radical y : ℕ) : ℝ) ^ (1 / a)) := by
    have h := hsep (min x y) H (lt_min hx hy)
      (by rcases lt_or_gt_of_ne hne with h | h <;> simp [H, h.le, h])
    rw [show (1 : ℝ) + (1 / a - 1) = 1 / a by ring] at h
    rcases lt_or_gt_of_ne hne with hxy | hyx
    · simpa only [H, d, min_eq_left hxy.le, max_eq_right hxy.le] using h
    · simpa only [H, d, min_eq_right hyx.le, max_eq_left hyx.le,
        mul_right_comm _ (radical y) (radical x)] using h
  have hroot := Real.rpow_le_rpow hH.le hgap ha.le
  rw [Real.mul_rpow hC.le (by positivity), ← Real.rpow_mul (by positivity),
    one_div_mul_cancel ha.ne', Real.rpow_one, Nat.cast_mul, Nat.cast_mul] at hroot
  have hxH : (x : ℝ) ≤ H := by exact_mod_cast le_max_left x y
  have hyH : (y : ℝ) ≤ H := by exact_mod_cast le_max_right x y
  have hrx := hxrad.trans (Real.rpow_le_rpow (by positivity) hxH (by positivity))
  have hry : (radical y : ℝ) ≤ (H : ℝ) ^ (1 / 2 : ℝ) := by
    rw [← Real.sqrt_eq_rpow]
    apply Real.le_sqrt_of_sq_le
    exact le_trans (by exact_mod_cast hyrad : (radical y : ℝ) ^ 2 ≤ (y : ℝ)) hyH
  apply le_trans (Real.rpow_le_rpow (by positivity) hxH (sub_nonneg.mpr hlt.le))
  apply le_of_mul_le_mul_right _ (Real.rpow_pos_of_pos hH (ε / 2 + 1 / 2))
  rw [← Real.rpow_add hH, show 1 / 2 - ε + (ε / 2 + 1 / 2) = a by dsimp [a]; ring]
  refine hroot.trans ?_
  rw [Real.rpow_add hH]
  calc
    _ ≤ C ^ a * ((d : ℝ) * (H : ℝ) ^ (ε / 2) * (H : ℝ) ^ (1 / 2 : ℝ)) :=
      mul_le_mul_of_nonneg_left
        (mul_le_mul (mul_le_mul_of_nonneg_left hrx (by positivity)) hry
          (by positivity) (by positivity)) (by positivity)
    _ = _ := by dsimp only [d, H]; ring

end ABCUniformGap
#print axioms ABCUniformGap.radical_separation
#print axioms ABCUniformGap.powerful_distance
