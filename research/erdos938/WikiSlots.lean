import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace E938.Wiki

-- Credit for nat_sq_gap: @kent234535.
-- Source: https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/mo-319299.lean#L31-L34 (via LTS Wiki)
lemma nat_sq_gap {a b : ℕ} (h : a < b) : a * a + 2 * a + 1 ≤ b * b := by
  have h1 : a + 1 ≤ b := h
  calc a * a + 2 * a + 1 = (a + 1) * (a + 1) := by ring
    _ ≤ b * b := Nat.mul_le_mul h1 h1

/-- Literal no-interloper condition from #938 R1.H2. -/
def Clean (a b c : ℕ) : Prop :=
  ∀ m : ℕ, a < m → m < c → m ≠ b → ∀ u v : ℕ, u ^ 2 * v ^ 3 ≠ m

theorem twoSlots {a b c : ℕ} (h : Clean a b c) :
    c ≤ (a.sqrt + 2)^2 := by
  have only (k : ℕ) (lo : a < k^2) (hi : k^2 < c) : k^2 = b := by
    by_contra hn
    exact h _ lo hi hn k 1 (by simp)
  have lo : a < (a.sqrt+1)^2 := Nat.lt_succ_sqrt' a
  have step : (a.sqrt+1)^2 < (a.sqrt+2)^2 := by
    have hg := nat_sq_gap (a := a.sqrt+1) (b := a.sqrt+2) (by omega)
    simp only [pow_two]
    omega
  by_contra! hi
  exact step.ne ((only _ lo (step.trans hi)).trans (only _ (lo.trans step) hi).symm)

-- Adapted from LTS Wiki #364 same_weight_gap and A119242 slot_unique.
-- Source: https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/Erdos364.erdos_364.variants.strong.R1.H1.R1.lean#L11-L31 (via LTS Wiki)
-- Source: https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/oeis-a119242.lean#L222-L230 (via LTS Wiki)
/-- Two consecutive square gaps, closed at both ends, contain at most
one value from each cube factor ≥ 2. No coprimality assumption. -/
theorem stride {u v t : ℕ} (ht : 2 ≤ t) (huv : u < v) :
    ((u^2*t^3).sqrt + 2)^2 < v^2*t^3 := by
  have h3 : 8 ≤ t^3 := Nat.pow_le_pow_left ht 3
  have h4 : t^3 ≤ t^4 := Nat.pow_le_pow_right (by omega) (by decide)
  have hs : (u^2*t^3).sqrt ≤ u*t^2 := by
    have he : u^2*t^4 = (u*t^2)^2 := by ring
    have hh := Nat.sqrt_le_sqrt (Nat.mul_le_mul_left (u^2) h4)
    rwa [he, Nat.sqrt_eq'] at hh
  have hn : 2*(u*t^2) ≤ u*t^3 := by
    calc
      _ ≤ t*(u*t^2) := Nat.mul_le_mul_right _ ht
      _ = _ := by ring
  have hg := Nat.mul_le_mul_right (t^3) (nat_sq_gap huv)
  rw [Nat.add_mul, Nat.add_mul, one_mul, ← pow_two, ← pow_two] at hg
  nlinarith only [hs, hn, hg, h3, Nat.sqrt_le' (u^2*t^3)]

theorem unique {a b c u v t : ℕ} (h : Clean a b c) (ht : 2 ≤ t)
    (lo : a ≤ u^2*t^3) (hi : v^2*t^3 ≤ c) : v ≤ u := by
  by_contra! hv
  have bound := (twoSlots h).trans (Nat.pow_le_pow_left
    (Nat.add_le_add_right (Nat.sqrt_le_sqrt lo) 2) 2)
  exact (stride ht hv).not_ge (hi.trans bound)

-- Adapted from the finite cutoff in A119242, retaining the entire cube.
-- Source: https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/proofs/oeis-a119242.lean#L313-L320 (via LTS Wiki)
def top (c t : ℕ) := ((c-1) / t^3).sqrt

theorem le_top {c t u : ℕ} (hc : 0 < c) (ht : 0 < t) :
    u ≤ top c t ↔ u^2*t^3 < c := by
  rw [top, Nat.le_sqrt', Nat.le_div_iff_mul_le (by exact pow_pos ht 3)]
  omega

/-- Two tests, even when the middle term is a square. -/
def Pass (a b c t : ℕ) : Prop :=
  (top c t)^2*t^3 ≤ a ∨
  ((top c t)^2*t^3 = b ∧ (top c t - 1)^2*t^3 ≤ a)

theorem clean_iff {a b c : ℕ} (hc : 0 < c) :
    Clean a b c ↔ ∀ t : ℕ, 1 ≤ t → t^3 < c → Pass a b c t := by
  constructor
  · intro h t ht _
    have up := (le_top (u := top c t) hc ht).mp le_rfl
    by_cases small : (top c t)^2*t^3 ≤ a
    · exact Or.inl small
    have mid : (top c t)^2*t^3 = b := by
      by_contra hn
      exact h _ (by omega) up hn _ _ rfl
    refine Or.inr ⟨mid, ?_⟩
    by_contra! hprev
    have pos : 0 < top c t := by
      by_contra! hn
      simp [show top c t = 0 by omega] at small
    have step : (top c t - 1)^2*t^3 < (top c t)^2*t^3 := by
      apply Nat.mul_lt_mul_of_pos_right _ (pow_pos ht 3)
      exact Nat.pow_lt_pow_left (by omega) (by decide)
    exact h _ hprev (step.trans up) (step.ne.trans_eq mid) _ _ rfl
  · intro h m hm hmc hne u t he
    subst m
    have ht : 1 ≤ t := by
      by_contra! hh
      simp [show t = 0 by omega] at hm
    have hu : 0 < u := by
      by_contra! hh
      simp [show u = 0 by omega] at hm
    have cut : t^3 < c := lt_of_le_of_lt (Nat.le_mul_of_pos_left _ (pow_pos hu 2)) hmc
    have maxu := (le_top hc ht).mpr hmc
    rcases h t ht cut with sm | ⟨eq,prev⟩
    · exact hm.not_ge ((Nat.mul_le_mul_right _ (Nat.pow_le_pow_left maxu 2)).trans sm)
    have ne : u ≠ top c t := fun e => hne (e ▸ eq)
    exact hm.not_ge ((Nat.mul_le_mul_right _ (Nat.pow_le_pow_left
      (show u ≤ top c t - 1 by omega) 2)).trans prev)

#print axioms twoSlots
#print axioms stride
#print axioms unique
#print axioms clean_iff
end E938.Wiki
