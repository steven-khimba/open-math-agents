import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.Ring

/-! Extract the marked linear factors, each once, from the covering polynomial. -/
namespace E935
open Polynomial Finset

private theorem remove_linear (l : ℕ) (U : ℤ[X]) (hu : U ≠ 0)
    (h : ∀ i : ℕ, i < l → eval (-(i : ℤ)) U = 0) :
    ∃ T : ℤ[X], T ≠ 0 ∧ U = (∏ i ∈ range l, (X + C (i : ℤ))) * T ∧
      U.natDegree = l + T.natDegree := by
  induction l generalizing U with
  | zero => exact ⟨U,hu,by simp,by simp⟩
  | succ l ih =>
    obtain ⟨V,hV⟩ := dvd_iff_isRoot.mpr (show IsRoot U (-(l : ℤ)) from h l (by omega))
    rw [map_neg, sub_neg_eq_add] at hV
    have hv : V ≠ 0 := by intro e; simp [e] at hV; exact hu hV
    have hl : ∀ i : ℕ, i < l → eval (-(i : ℤ)) V = 0 := by
      intro i hi
      have hh := h i (by omega)
      rw [hV,eval_mul,eval_add,eval_X,eval_C] at hh
      exact (mul_eq_zero.mp hh).resolve_left (by omega)
    obtain ⟨T,ht,he,hd⟩ := ih V hv hl
    have hx : (X + C (l : ℤ)) ≠ 0 := by
      intro e; rw [e, zero_mul] at hV; exact hu hV
    refine ⟨T,ht,?_,?_⟩
    · rw [hV,he,prod_range_succ]; ring
    · rw [hV, natDegree_mul hx hv, natDegree_X_add_C, hd]; omega

theorem extract_certificate
    (cover : ∀ A : Finset ℤ, ∃ (P U : ℤ[X]) (k : ℤ) (m : ℕ),
      k ≠ 0 ∧ P.leadingCoeff > 0 ∧ 0 < P.natDegree ∧ U ≠ 0 ∧
      U.natDegree ≤ P.natDegree + 1 ∧ P * (P - C k) ∣ U^m ∧
      ∀ a ∈ A, (X - C a) ∣ U)
    (l : ℕ) : ∃ (P T : ℤ[X]) (k : ℤ) (m : ℕ), T ≠ 0 ∧ k ≠ 0 ∧
      P.leadingCoeff > 0 ∧ 0 < P.natDegree ∧ T.natDegree + l ≤ P.natDegree ∧
      P * (P - C k) ∣ ((∏ i ∈ range (l+1), (X + C (i : ℤ))) * T)^m := by
  obtain ⟨P,U,k,m,hk,hp,hd,hu,hdg,hdiv,hr⟩ := cover ((range (l+1)).image (fun i : ℕ => -(i : ℤ)))
  have he : ∀ i : ℕ, i < l+1 → eval (-(i : ℤ)) U = 0 := fun i hi =>
    dvd_iff_isRoot.mp (hr _ (mem_image_of_mem _ (mem_range.mpr hi)))
  obtain ⟨T,ht,heq,hdeg⟩ := remove_linear (l+1) U hu he
  exact ⟨P,T,k,m,ht,hk,hp,hd,by omega,by rw [← heq]; exact hdiv⟩
end E935
