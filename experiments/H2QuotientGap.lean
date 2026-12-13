import OAI.NumberTheory.ABC.Main
import Mathlib.Data.Nat.Squarefree
import Mathlib.NumberTheory.Divisors
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

namespace QuotientGap
open OAI.NumberTheory.ABC

def IntegerABC (m : ℕ) : Prop :=
  ∃ K : ℕ, ∀ a b c : ℕ, 0 < a → 0 < b → a + b = c → Nat.Coprime a b →
    c ^ m ≤ K * radical (a * b * c) ^ (m+1)

theorem of_classical (m : ℕ) (hm : 0 < m)
    (bound : ∀ ε : ℝ, 0 < ε → ∃ K : ℝ,
      ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
      ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
      (c : ℝ) < K * (radical (a * b * c) : ℝ) ^ (1 + ε)) : IntegerABC m := by
  obtain ⟨K, hK⟩ := bound (1 / (m : ℝ)) (by positivity)
  obtain ⟨N, hN⟩ := exists_nat_gt K
  refine ⟨N ^ m, ?_⟩
  intro a b c ha hb he hco
  have hac : Nat.Coprime a c := by rw [← he, Nat.coprime_self_add_right]; exact hco
  have hbc : Nat.Coprime b c := by rw [← he, add_comm, Nat.coprime_self_add_right]; exact hco.symm
  have hp : ({a,b,c} : Set ℕ).Pairwise Nat.Coprime := by
    intro x hx y hy hne
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
    rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
      first | exact (hne rfl).elim | assumption | exact hco.symm | exact hac.symm | exact hbc.symm
  have hh := hK a b c ha hb (by omega) hp he
  have hm0 : (m : ℝ) ≠ 0 := by positivity
  have hex : (1 + 1 / (m : ℝ)) * m = ((m + 1 : ℕ) : ℝ) := by
    push_cast
    field_simp
  have hle := hh.le.trans (mul_le_mul_of_nonneg_right hN.le (by positivity))
  have hs := pow_le_pow_left₀ (by positivity : 0 ≤ (c : ℝ)) hle m
  rw [mul_pow, ← Real.rpow_mul_natCast (by positivity), hex, Real.rpow_natCast] at hs
  exact_mod_cast hs

/-- A relative gap bound with a common prime cover for both endpoints.
No coprimality assumption on endpoints is needed. -/
theorem gap (m : ℕ) (hm : 0 < m) :
    ∃ K : ℕ, ∀ A B D R T : ℕ, 0 < A → 0 < D → A + D = B → 0 < R →
    (∀ p : ℕ, p.Prime → p ∣ A * B → p ∣ R) →
    T * D ≤ B → T ^ (m+1) ≤ K * R ^ (m+1) * B := by
  obtain ⟨K,hK⟩ := of_classical m hm abc.variants.lt_constant_mul
  refine ⟨K, ?_⟩
  intro A B D R T hA hD he hR cover hT
  let g := A.gcd D
  obtain ⟨a,t,hco,(ha : A = a * g),(ht : D = t * g)⟩ := Nat.exists_coprime A D
  have hg : 0 < g := Nat.gcd_pos_of_pos_left D hA
  have ha0 : 0 < a := Nat.pos_of_ne_zero (by intro h; rw [h,zero_mul] at ha; omega)
  have ht0 : 0 < t := Nat.pos_of_ne_zero (by intro h; rw [h,zero_mul] at ht; omega)
  have hb : B = (a+t)*g := by rw [← he, ha, ht, add_mul]
  have hr : radical (a*t*(a+t)) ∣ R*t := by
    unfold radical
    apply (Nat.prod_primeFactors_dvd_iff (by positivity)).mpr
    intro p hp
    obtain ⟨pr,hd,_⟩ := Nat.mem_primeFactors.mp hp
    refine Nat.mem_primeFactors.mpr ⟨pr, ?_, by positivity⟩
    rcases pr.dvd_mul.mp hd with d|d
    · rcases pr.dvd_mul.mp d with h|h
      · apply dvd_mul_of_dvd_left (cover p pr _)
        rw [ha]
        exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left h _) _
      · exact dvd_mul_of_dvd_right h _
    · apply dvd_mul_of_dvd_left (cover p pr _)
      rw [hb]
      exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_left d _) _
  have bound : B ^ m ≤ K * (R*D) ^ (m+1) := by
    calc
      B ^ m = (a+t)^m * g^m := by rw [hb,mul_pow]
      _ ≤ K * radical (a*t*(a+t))^(m+1) * g^m :=
        Nat.mul_le_mul_right _ (hK a t (a+t) ha0 ht0 rfl hco)
      _ ≤ K * (R*t)^(m+1) * g^(m+1) :=
        Nat.mul_le_mul (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left
          (Nat.le_of_dvd (by positivity) hr) _)) (Nat.pow_le_pow_right hg (by omega))
      _ = _ := by rw [ht]; simp only [mul_pow]; ring
  apply Nat.le_of_mul_le_mul_right _ (show 0 < D^(m+1) by positivity)
  calc
    T^(m+1)*D^(m+1) = (T*D)^(m+1) := (mul_pow ..).symm
    _ ≤ B^(m+1) := Nat.pow_le_pow_left hT _
    _ = B^m * B := pow_succ _ _
    _ ≤ K*(R*D)^(m+1)*B := Nat.mul_le_mul_right _ bound
    _ = _ := by rw [mul_pow]; ring

#print axioms gap

/-- List the powers on the high side of a cut. -/
def up (xs : List ℕ) := (xs.map (fun x => x+1)).prod

lemma high_product (xs : List ℕ) (T : ℕ)
    (h : ∀ x ∈ xs, T ≤ x+1) :
    T * up xs ≤ T * xs.prod + xs.length * up xs ∧ xs.prod ≤ up xs := by
  induction xs with
  | nil => simp [up]
  | cons x xs ih =>
    obtain ⟨hb,hc⟩ := ih (fun y hy => h y (by simp [hy]))
    have hx := h x (by simp)
    rw [show up (x :: xs) = (x+1)*up xs by simp [up], List.prod_cons, List.length_cons]
    refine ⟨?_, Nat.mul_le_mul (by omega) hc⟩
    nlinarith [Nat.mul_le_mul_left x hb, Nat.mul_le_mul_right (up xs) hx,
      Nat.zero_le (xs.length * up xs)]

theorem cut_gap (m : ℕ) (hm : 0 < m) :
    ∃ K : ℕ, ∀ (xs : List ℕ) (A B R T : ℕ), 0 < A → A < B → 0 < R →
    (∀ p : ℕ, p.Prime → p ∣ A * B → p ∣ R) →
    A * up xs = B * xs.prod →
    (∀ x ∈ xs, T * xs.length ≤ x+1) →
    T ^ (m+1) ≤ K * R ^ (m+1) * B := by
  obtain ⟨K,hK⟩ := gap m hm
  refine ⟨K, ?_⟩
  intro xs A B R T ha hb hr cover he hx
  have hn : 0 < xs.length := by
    cases xs with
    | nil => simp [up] at he; omega
    | cons => simp
  have hu : 0 < up xs := by
    unfold up
    apply List.prod_pos
    intro x h
    obtain ⟨y,_,rfl⟩ := List.mem_map.mp h
    omega
  apply hK A B (B-A) R T ha (by omega) (by omega) hr cover
  apply Nat.le_of_mul_le_mul_right _ (Nat.mul_pos hn hu)
  have hc := Nat.mul_le_mul_left B (high_product xs (T*xs.length) hx).1
  rw [Nat.mul_sub_left_distrib, Nat.sub_mul]
  apply Nat.sub_le_iff_le_add.mpr
  nlinarith [congrArg (fun z : ℕ => T * xs.length * z) he]

#print axioms cut_gap
end QuotientGap
