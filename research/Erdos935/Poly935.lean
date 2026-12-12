import Fold935
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.Polynomial.Degree.Units
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Algebra.Polynomial.RingDivision
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases

/-! Finite-set induction for the polynomial certificate used in the Erdős 935 argument. -/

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
