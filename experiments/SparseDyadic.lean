import Mathlib.Data.Int.Basic
import Mathlib.Data.List.Pairwise
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Algebra.Ring.Divisibility.Basic

namespace SparseDyadic

def term (a : ℕ × ℤ) : ℤ := a.2 * 2 ^ a.1

lemma dvd_sum_terms (d : ℕ) (rows : List (ℕ × ℤ))
    (h : ∀ a ∈ rows, d ≤ a.1) :
    (2 : ℤ) ^ d ∣ (rows.map term).sum := by
  induction rows with
  | nil => simp
  | cons a rows ih =>
    simp only [List.map_cons, List.sum_cons]
    exact dvd_add
      ((pow_dvd_pow (2 : ℤ) (h a (by simp))).trans (dvd_mul_left _ _))
      (ih fun b hb => h b (by simp [hb]))

/-- In a sorted sparse sum, a gap beyond the coefficient-size budget
fixes the 2-adic valuation. The residue modulo 3 keeps each prefix nonzero. -/
theorem not_dvd_sparse_sum (rows : List (ℕ × ℤ)) (x : ℤ) (b C L : ℕ)
    (hxmod : x % 3 = 2) (hx : x.natAbs ≤ C * 2 ^ b)
    (hC : C + (rows.map fun a => a.2.natAbs).sum < 2 ^ (L + 1))
    (horder : (b :: rows.map Prod.fst).Pairwise (· ≤ ·))
    (hcoeff : ∀ a ∈ rows, (3 : ℤ) ∣ a.2) :
    ¬ (2 : ℤ) ^ (b + (rows.length + 1) * L + 1) ∣ x + (rows.map term).sum := by
  induction rows generalizing x b C with
  | nil =>
    simp only [List.map_nil, List.sum_nil, add_zero, List.length_nil, zero_add,
      one_mul] at hC ⊢
    intro hd
    have hne : x ≠ 0 := by omega
    have hlo := Int.natAbs_le_of_dvd_ne_zero hd hne
    rw [Int.natAbs_pow] at hlo
    change 2 ^ (b + L + 1) ≤ x.natAbs at hlo
    have hhi := Nat.mul_lt_mul_of_pos_right hC
      (Nat.pow_pos (n := b) (by decide : 0 < (2 : ℕ)))
    rw [← pow_add] at hhi
    rw [show L + 1 + b = b + L + 1 by omega] at hhi
    omega
  | cons a rows ih =>
    have x_small : x.natAbs < 2 ^ (b + L + 1) := by
      have hClt : C < 2 ^ (L + 1) := by omega
      have hhi := Nat.mul_lt_mul_of_pos_right hClt
        (Nat.pow_pos (n := b) (by decide : 0 < (2 : ℕ)))
      rw [← pow_add, show L + 1 + b = b + L + 1 by omega] at hhi
      exact hx.trans_lt hhi
    simp only [List.map_cons, List.pairwise_cons, List.mem_cons,
      List.mem_map, forall_eq_or_imp, List.length_cons, List.sum_cons] at horder hC ⊢
    intro hd
    by_cases hgap : b + L < a.1
    · have hsmall : (2 : ℤ) ^ (b + L + 1) ∣ x + (term a + (rows.map term).sum) := by
        apply (pow_dvd_pow (2 : ℤ) ?_).trans hd
        have hmul := Nat.mul_le_mul_right L (show 1 ≤ rows.length + 1 + 1 by omega)
        simp only [one_mul] at hmul
        omega
      have htail := dvd_sum_terms (b + L + 1) (a :: rows) (by
        intro v hv
        rcases List.mem_cons.mp hv with rfl | hv
        · omega
        · exact Nat.le_trans (by omega) (horder.2.1 _ ⟨v, hv, rfl⟩))
      simp only [List.map_cons, List.sum_cons] at htail
      have hdiv : (2 : ℤ) ^ (b + L + 1) ∣ x := by
        simpa using dvd_sub hsmall htail
      have hlo := Int.natAbs_le_of_dvd_ne_zero hdiv (by omega : x ≠ 0)
      rw [Int.natAbs_pow] at hlo
      change 2 ^ (b + L + 1) ≤ x.natAbs at hlo
      omega
    · have hshift : (2 : ℤ) ^ (a.1 + (rows.length + 1) * L + 1) ∣
          x + term a + (rows.map term).sum := by
        rw [add_assoc x (term a)]
        apply (pow_dvd_pow (2 : ℤ) ?_).trans hd
        rw [Nat.add_mul (rows.length + 1) 1 L, one_mul]
        omega
      have hmod : (x + term a) % 3 = 2 := by
        obtain ⟨k, hk⟩ := hcoeff a (by simp)
        unfold term
        rw [hk, mul_assoc]
        omega
      have hs : (x + term a).natAbs ≤ (C + a.2.natAbs) * 2 ^ a.1 := by
        have hscale : 2 ^ b ≤ 2 ^ a.1 := Nat.pow_le_pow_right (by decide) (horder.1.1)
        calc
          _ ≤ x.natAbs + (term a).natAbs := Int.natAbs_add_le _ _
          _ ≤ C * 2 ^ a.1 + a.2.natAbs * 2 ^ a.1 := by
            rw [term, Int.natAbs_mul, Int.natAbs_pow]
            exact Nat.add_le_add (hx.trans (Nat.mul_le_mul_left C hscale)) le_rfl
          _ = _ := (Nat.add_mul _ _ _).symm
      exact ih (x + term a) a.1 (C + a.2.natAbs) hmod hs (by omega)
        (by simpa only [List.pairwise_cons, List.mem_map] using horder.2)
        (fun v hv => hcoeff v (by simp [hv])) hshift

#print axioms not_dvd_sparse_sum

end SparseDyadic
