import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Tactic.Ring

/-!
An elementary polynomial folding lemma for the Erdős 935 certificate.
-/

namespace E935

open Polynomial

private theorem ordered_fold (a : ℤ) (A B : ℕ) (hA : 0 < A) (hB : 0 < B) :
    ∃ (g R : ℤ[X]) (v : ℤ) (m : ℕ),
      v ≠ 0 ∧ g.leadingCoeff > 0 ∧ 2 ≤ g.natDegree ∧ R ≠ 0 ∧
      R.natDegree + 2 ≤ g.natDegree ∧
      g * (g - C v) ∣
        ((X - C a) * (X - C (a + A)) * (X - C (a + A + B)) * R) ^ m := by
  let b : ℤ := a + A
  let c : ℤ := b + B
  let g : ℤ[X] := (X - C a) ^ A * (X - C c) ^ B
  let v : ℤ := (A : ℤ) ^ A * (-(B : ℤ)) ^ B
  have hg0 : g ≠ 0 := by
    exact mul_ne_zero (pow_ne_zero _ (X_sub_C_ne_zero a))
      (pow_ne_zero _ (X_sub_C_ne_zero c))
  have hv0 : v ≠ 0 := by
    dsimp [v]
    exact mul_ne_zero (pow_ne_zero _ (by exact_mod_cast hA.ne'))
      (pow_ne_zero _ (neg_ne_zero.mpr (by exact_mod_cast hB.ne')))
  have hgb : eval b g = v := by
    simp only [g, eval_mul, eval_pow, eval_sub, eval_X, eval_C, b, c, v]
    congr 2 <;> ring
  have hdgb : eval b (derivative g) = 0 := by
    simp only [g, derivative_mul, derivative_pow, derivative_sub, derivative_X,
      derivative_C, sub_zero, mul_one, eval_add, eval_mul, eval_C, eval_pow,
      eval_sub, eval_X, b, c]
    have hAp : A - 1 + 1 = A := Nat.sub_add_cancel hA
    have hBp : B - 1 + 1 = B := Nat.sub_add_cancel hB
    rw [show (a + (A : ℤ) - a) = (A : ℤ) by ring,
      show (a + (A : ℤ) - (a + (A : ℤ) + (B : ℤ))) = -(B : ℤ) by ring]
    calc
      (A : ℤ) * (A : ℤ) ^ (A - 1) * (-(B : ℤ)) ^ B +
          (A : ℤ) ^ A * ((B : ℤ) * (-(B : ℤ)) ^ (B - 1)) =
        (A : ℤ) ^ A * (-(B : ℤ)) ^ B -
          (A : ℤ) ^ A * (-(B : ℤ)) ^ B := by
            have hleft : (A : ℤ) * (A : ℤ) ^ (A - 1) = (A : ℤ) ^ A := by
              rw [mul_comm, ← pow_succ, hAp]
            have hright : (B : ℤ) * (-(B : ℤ)) ^ (B - 1) =
                - (-(B : ℤ)) ^ B := by
              calc
                _ = - (-(B : ℤ) * (-(B : ℤ)) ^ (B - 1)) := by ring
                _ = _ := by
                  congr 1
                  rw [← pow_succ', hBp]
            rw [hleft, hright]
            ring
      _ = 0 := by ring
  have hsub0 : g - C v ≠ 0 := by
    intro h
    have heq : g = C v := sub_eq_zero.mp h
    have := congrArg natDegree heq
    have hgdeg : 0 < g.natDegree := by
      simp only [g, natDegree_mul (pow_ne_zero _ (X_sub_C_ne_zero a))
        (pow_ne_zero _ (X_sub_C_ne_zero c)), natDegree_pow,
        natDegree_X_sub_C]
      omega
    simpa [hgdeg.ne'] using this
  have hroot : (g - C v).IsRoot b := by
    rw [IsRoot, eval_sub, eval_C, hgb, sub_self]
  have hdroot : (derivative (g - C v)).IsRoot b := by
    rw [IsRoot, derivative_sub, derivative_C, sub_zero, hdgb]
  have hsq : (X - C b) ^ 2 ∣ g - C v := by
    rw [← le_rootMultiplicity_iff hsub0]
    exact (one_lt_rootMultiplicity_iff_isRoot hsub0).2 ⟨hroot, hdroot⟩
  obtain ⟨R, hR⟩ := hsq
  have hlin0 : (X - C b : ℤ[X]) ^ 2 ≠ 0 :=
    pow_ne_zero _ (X_sub_C_ne_zero b)
  have hR0 : R ≠ 0 := by
    intro h
    apply hsub0
    rw [hR, h]
    simp
  have hdeg_g : g.natDegree = A + B := by
    simp only [g, natDegree_mul (pow_ne_zero _ (X_sub_C_ne_zero a))
      (pow_ne_zero _ (X_sub_C_ne_zero c)), natDegree_pow,
      natDegree_X_sub_C, mul_one]
  have hdeg_R : R.natDegree + 2 = g.natDegree := by
    have hdeg_sub : (g - C v).natDegree = g.natDegree := by
      exact natDegree_sub_C
    rw [← hdeg_sub, hR, natDegree_mul hlin0 hR0, natDegree_pow,
      natDegree_X_sub_C]
    omega
  have hlc : 0 < g.leadingCoeff := by
    have hm : g.Monic := ((monic_X_sub_C a).pow A).mul ((monic_X_sub_C c).pow B)
    rw [hm.leadingCoeff]
    norm_num
  let F : ℤ[X] := (X - C a) * (X - C b) * (X - C c)
  let base : ℤ[X] := F * R
  have hLa : (X - C a : ℤ[X]) ∣ F := ⟨(X - C b) * (X - C c), by
    dsimp [F]; ring⟩
  have hLb : (X - C b : ℤ[X]) ∣ F := ⟨(X - C a) * (X - C c), by
    dsimp [F]; ring⟩
  have hLc : (X - C c : ℤ[X]) ∣ F := ⟨(X - C a) * (X - C b), by
    dsimp [F]; ring⟩
  have hgF : g ∣ F ^ (A + B) := by
    have hh := mul_dvd_mul (pow_dvd_pow_of_dvd hLa A) (pow_dvd_pow_of_dvd hLc B)
    rw [← pow_add] at hh
    exact hh
  have hgb : g ∣ base ^ (A + B) :=
    hgF.trans (pow_dvd_pow_of_dvd (dvd_mul_right F R) (A + B))
  have hsubb : g - C v ∣ base ^ 2 := by
    rw [hR]
    have hh := mul_dvd_mul (pow_dvd_pow_of_dvd hLb 2)
      (dvd_pow_self R (show (2 : ℕ) ≠ 0 by norm_num))
    rw [mul_pow]
    exact hh
  refine ⟨g, R, v, A + B + 2, hv0, hlc, ?_, hR0, hdeg_R.le, ?_⟩
  · rw [hdeg_g]
    omega
  · have hh := mul_dvd_mul hgb hsubb
    rw [← pow_add] at hh
    simpa [base, F, b, c, add_assoc] using hh

private theorem ordered_int_fold (a b c : ℤ) (hab : a < b) (hbc : b < c) :
    ∃ (g R : ℤ[X]) (v : ℤ) (m : ℕ),
      v ≠ 0 ∧ g.leadingCoeff > 0 ∧ 2 ≤ g.natDegree ∧ R ≠ 0 ∧
      R.natDegree + 2 ≤ g.natDegree ∧
      g * (g - C v) ∣
        ((X - C a) * (X - C b) * (X - C c) * R) ^ m := by
  let A := (b - a).natAbs
  let B := (c - b).natAbs
  have hA : 0 < A := Int.natAbs_pos.mpr (sub_ne_zero.mpr hab.ne')
  have hB : 0 < B := Int.natAbs_pos.mpr (sub_ne_zero.mpr hbc.ne')
  have hAc : (A : ℤ) = b - a := Int.natAbs_of_nonneg (sub_nonneg.mpr hab.le)
  have hBc : (B : ℤ) = c - b := Int.natAbs_of_nonneg (sub_nonneg.mpr hbc.le)
  have hab' : a + (A : ℤ) = b := by rw [hAc]; ring
  have hbc' : b + (B : ℤ) = c := by rw [hBc]; ring
  obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_fold a A B hA hB
  exact ⟨g,R,v,m,hv,hg,hd,hR,hRd,by simpa only [hab', hbc'] using hdiv⟩

theorem fold_three (k u : ℤ) (hk : k ≠ 0) (hu : u ≠ 0) (huk : u ≠ k) :
    ∃ (g R : ℤ[X]) (v : ℤ) (m : ℕ),
      v ≠ 0 ∧ g.leadingCoeff > 0 ∧ 2 ≤ g.natDegree ∧ R ≠ 0 ∧
      R.natDegree + 2 ≤ g.natDegree ∧
      g * (g - C v) ∣ (X * (X - C k) * (X - C u) * R) ^ m := by
  rcases lt_or_gt_of_ne hk with hkneg | hkpos
  · rcases lt_or_gt_of_ne hu with huneg | hupos
    · rcases lt_or_gt_of_ne huk.symm with hku | huk'
      · obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_int_fold k u 0 hku huneg
        refine ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv.trans (dvd_of_eq ?_)⟩
        congr 1
        simp only [map_zero, sub_zero]
        ring
      · obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_int_fold u k 0 huk' hkneg
        refine ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv.trans (dvd_of_eq ?_)⟩
        congr 1
        simp only [map_zero, sub_zero]
        ring
    · obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_int_fold k 0 u hkneg hupos
      refine ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv.trans (dvd_of_eq ?_)⟩
      congr 1
      simp only [map_zero, sub_zero]
      ring
  · rcases lt_or_gt_of_ne hu with huneg | hupos
    · obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_int_fold u 0 k huneg hkpos
      refine ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv.trans (dvd_of_eq ?_)⟩
      congr 1
      simp only [map_zero, sub_zero]
      ring
    · rcases lt_or_gt_of_ne huk.symm with hku | huk'
      · obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_int_fold 0 k u hkpos hku
        refine ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv.trans (dvd_of_eq ?_)⟩
        congr 1
        simp only [map_zero, sub_zero]
      · obtain ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv⟩ := ordered_int_fold 0 u k hupos huk'
        refine ⟨g,R,v,m,hv,hg,hd,hR,hRd,hdiv.trans (dvd_of_eq ?_)⟩
        congr 1
        simp only [map_zero, sub_zero]
        ring

end E935
