import Mathlib.Algebra.Polynomial.Roots
-- Credit: @steven-khimba
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Degree.Units
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.RingDivision
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring


/-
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


/- Finite-set induction for the polynomial certificate used in the Erdős 935 argument. -/

namespace E935

open Polynomial

theorem finite_certificate (A : Finset ℤ) :
    ∃ (P U : ℤ[X]) (k : ℤ) (m : ℕ),
      k ≠ 0 ∧
      P.leadingCoeff > 0 ∧
      0 < P.natDegree ∧
      U ≠ 0 ∧
      U.natDegree ≤ P.natDegree + 1 ∧
      0 < m ∧
      P * (P - C k) ∣ U ^ m ∧
      ∀ a ∈ A, (X - C a) ∣ U := by
  classical
  induction A using Finset.induction_on with
  | empty =>
      have hsub : (X : ℤ[X]) - 1 ≠ 0 := by
        simpa using X_sub_C_ne_zero (1 : ℤ)
      have hmul : (X : ℤ[X]) * (X - 1) ≠ 0 := mul_ne_zero X_ne_zero hsub
      refine ⟨X, X * (X - 1), 1, 1, by norm_num, ?_, ?_, hmul, ?_, by norm_num, ?_, ?_⟩
      · simp
      · simp
      · rw [natDegree_mul X_ne_zero hsub]
        rw [show (1 : ℤ[X]) = C 1 by simp, natDegree_sub_C, natDegree_X]
      · simp
      · simp
  | @insert a A ha ih =>
      obtain ⟨P, U, k, m, hk, hlcP, hdegP, hU, hdegU, hm, hPU, hA⟩ := ih
      by_cases hXa : X - C a ∣ U
      · exact ⟨P, U, k, m, hk, hlcP, hdegP, hU, hdegU, hm, hPU,
          fun b hb => (Finset.mem_insert.mp hb).elim (fun h => h ▸ hXa) (hA b)⟩
      · let u : ℤ := eval a P
        have hu : u ≠ 0 := by
          intro hu0
          have hroot : IsRoot P a := by simpa [IsRoot, u] using hu0
          have hxP : X - C a ∣ P := dvd_iff_isRoot.mpr hroot
          have hxD : X - C a ∣ P * (P - C k) := dvd_mul_of_dvd_left hxP _
          have hxpow : X - C a ∣ U ^ m := hxD.trans hPU
          exact hXa ((prime_X_sub_C a).dvd_of_dvd_pow hxpow)
        have huk : u ≠ k := by
          intro huk0
          have hroot : IsRoot (P - C k) a := by
            simp [IsRoot, u, huk0]
          have hxQ : X - C a ∣ P - C k := dvd_iff_isRoot.mpr hroot
          have hxD : X - C a ∣ P * (P - C k) := dvd_mul_of_dvd_right hxQ _
          have hxpow : X - C a ∣ U ^ m := hxD.trans hPU
          exact hXa ((prime_X_sub_C a).dvd_of_dvd_pow hxpow)
        obtain ⟨g, R, v, r, hv, hlcg, hdegg, hR, hdegR, hg⟩ :=
          fold_three k u hk hu huk
        have hrootu : IsRoot (P - C u) a := by
          simp [IsRoot, u]
        have hXu : X - C a ∣ P - C u := dvd_iff_isRoot.mpr hrootu
        have hPCu : P - C u ≠ 0 := by
          intro h
          have hd := congrArg natDegree h
          rw [natDegree_sub_C, natDegree_zero] at hd
          omega
        have hRP : R.comp P ≠ 0 := by
          intro h
          rw [comp_eq_zero_iff] at h
          rcases h with hR0 | ⟨_, hconst⟩
          · exact hR hR0
          · have hd := congrArg natDegree hconst
            rw [natDegree_C] at hd
            omega
        let P' : ℤ[X] := g.comp P
        let Q : ℤ[X] := (P - C u) * (R.comp P)
        let U' : ℤ[X] := U * Q
        have hQ : Q ≠ 0 := by
          exact mul_ne_zero hPCu hRP
        have hU' : U' ≠ 0 := mul_ne_zero hU hQ
        have hcomp :
            P' * (P' - C v) ∣
              (P * (P - C k) * (P - C u) * (R.comp P)) ^ r := by
          obtain ⟨w, hw⟩ := hg
          refine ⟨w.comp P, ?_⟩
          have hc := congrArg (fun z : ℤ[X] => z.comp P) hw
          simpa [P', mul_comp, sub_comp, pow_comp] using hc
        have hV :
            P * (P - C k) * (P - C u) * (R.comp P) ∣ U ^ m * Q := by
          obtain ⟨w, hw⟩ := hPU
          refine ⟨w, ?_⟩
          dsimp [Q]
          rw [hw]
          ring
        have hW : U ^ m * Q ∣ U' ^ m := by
          have hQpow : Q ∣ Q ^ m := dvd_pow_self Q (Nat.ne_of_gt hm)
          have := mul_dvd_mul_left (U ^ m) hQpow
          simpa [U', mul_pow] using this
        have hfinal : P' * (P' - C v) ∣ U' ^ (m * r) := by
          refine hcomp.trans ?_
          have hpow := pow_dvd_pow_of_dvd (hV.trans hW) r
          simpa [pow_mul] using hpow
        have hlcP' : P'.leadingCoeff > 0 := by
          dsimp [P']
          rw [leadingCoeff_comp (Nat.ne_of_gt hdegP)]
          exact mul_pos hlcg (pow_pos hlcP _)
        have hdegP' : 0 < P'.natDegree := by
          dsimp [P']
          rw [natDegree_comp]
          exact Nat.mul_pos (by omega) hdegP
        have hdegRP : (R.comp P).natDegree = R.natDegree * P.natDegree :=
          natDegree_comp
        have hdegQ :
            Q.natDegree =
              P.natDegree + R.natDegree * P.natDegree := by
          dsimp [Q]
          rw [natDegree_mul hPCu hRP, natDegree_sub_C, hdegRP]
        have hdegP'eq : P'.natDegree = g.natDegree * P.natDegree := by
          dsimp [P']
          rw [natDegree_comp]
        have hdegU' : U'.natDegree ≤ P'.natDegree + 1 := by
          rw [show U'.natDegree = U.natDegree + Q.natDegree by
            exact natDegree_mul hU hQ]
          rw [hdegQ, hdegP'eq]
          have hmul := Nat.mul_le_mul_right P.natDegree hdegR
          calc
            U.natDegree + (P.natDegree + R.natDegree * P.natDegree)
                ≤ (P.natDegree + 1) +
                    (P.natDegree + R.natDegree * P.natDegree) :=
              Nat.add_le_add_right hdegU _
            _ = (R.natDegree + 2) * P.natDegree + 1 := by ring
            _ ≤ g.natDegree * P.natDegree + 1 := Nat.add_le_add_right hmul 1
        refine ⟨P', U', v, m * r, hv, hlcP', hdegP', hU', hdegU', ?_, hfinal, ?_⟩
        · exact Nat.mul_pos hm (by
            by_contra hr
            have hr0 : r = 0 := Nat.eq_zero_of_not_pos hr
            have hone : g * (g - C v) ∣ 1 := by simpa [hr0] using hg
            have hgu : IsUnit g :=
              isUnit_iff_dvd_one.mpr ((dvd_mul_right g (g - C v)).trans hone)
            have hd0 := natDegree_eq_zero_of_isUnit hgu
            omega)
        · intro b hb
          rcases Finset.mem_insert.mp hb with rfl | hb
          · exact hXu.trans (dvd_mul_right (P - C u) (R.comp P))
              |>.trans (dvd_mul_of_dvd_right (by rfl) U)
          · exact (hA b hb).trans (dvd_mul_right U Q)

theorem covering (A : Finset ℤ) :
    ∃ (P U : ℤ[X]) (k : ℤ) (m : ℕ),
      k ≠ 0 ∧
      P.leadingCoeff > 0 ∧
      0 < P.natDegree ∧
      U ≠ 0 ∧
      U.natDegree ≤ P.natDegree + 1 ∧
      P * (P - C k) ∣ U ^ m ∧
      ∀ a ∈ A, (X - C a) ∣ U := by
  obtain ⟨P, U, k, m, hk, hlc, hdeg, hU, hUdeg, _, hdiv, hA⟩ :=
    finite_certificate A
  exact ⟨P, U, k, m, hk, hlc, hdeg, hU, hUdeg, hdiv, hA⟩

end E935

open Polynomial in
theorem OMA.solution : ∀ A : Finset ℤ, ∃ (P U : ℤ[X]) (k : ℤ) (m : ℕ),
    k ≠ 0 ∧ P.leadingCoeff > 0 ∧ 0 < P.natDegree ∧ U ≠ 0 ∧
    U.natDegree ≤ P.natDegree + 1 ∧ P * (P - C k) ∣ U^m ∧
    ∀ a ∈ A, (X - C a) ∣ U :=
  E935.covering

#print axioms OMA.solution
