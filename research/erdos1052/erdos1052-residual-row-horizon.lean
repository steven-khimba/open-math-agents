import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Ordered abundance search bound for a list of remaining unitary prime powers.
The split between a computable bound and its coverage proof follows the shape
of the abundance checker in the Erdős 470 proof (PR #120072).

For source width three in the Fermat `(13,37)` branch, exterior outputs
51421 and 51419 give the displayed two-row targets after the first row `41²`
is divided out. Each checked tail allows arbitrary positive integers for
the last two rows. The arithmetic coverage here starts at those exact targets.
-/

namespace OMA.Erdos1052ResidualHorizon

def deficit (rows : List ℚ) : ℚ := (rows.map fun w => 1 / (w + 1)).sum

def inverseAbundance (rows : List ℚ) : ℚ := (rows.map fun w => 1 - 1 / (w + 1)).prod

def rowHorizon (rowsLeft : ℕ) (front target : ℚ) : ℚ := rowsLeft / (1 - front / target)

private theorem deficit_nonneg (rows : List ℚ) (h : ∀ w ∈ rows, 0 ≤ w) : 0 ≤ deficit rows := by
  induction rows with
  | nil => simp [deficit]
  | cons w tail ih =>
    have hw : 0 ≤ w := h w (by simp)
    have hden : 0 ≤ w + 1 := by linarith
    have htail : 0 ≤ deficit tail := ih (fun x hx => h x (by simp [hx]))
    simpa [deficit] using add_nonneg (div_nonneg (by norm_num : (0 : ℚ) ≤ 1) hden) htail

private theorem product_deficit (rows : List ℚ) (h : ∀ w ∈ rows, 0 ≤ w) :
    1 - deficit rows ≤ inverseAbundance rows := by
  induction rows with
  | nil => simp [deficit, inverseAbundance]
  | cons w tail ih =>
    have hw : 0 ≤ w := h w (by simp)
    have htail : ∀ x ∈ tail, 0 ≤ x := fun x hx => h x (by simp [hx])
    have hden : 0 < w + 1 := by linarith
    have hu : 0 ≤ 1 / (w + 1) := div_nonneg (by norm_num) hden.le
    have hu1 : 1 / (w + 1) ≤ 1 := (div_le_iff₀ hden).mpr (by linarith)
    have hd : 0 ≤ deficit tail := deficit_nonneg tail htail
    have hmul := mul_le_mul_of_nonneg_left (ih htail) (sub_nonneg.mpr hu1)
    have hcross := mul_nonneg hu hd
    simp only [deficit, inverseAbundance, List.map_cons, List.sum_cons, List.prod_cons] at *
    linarith [show (1 - 1 / (w + 1)) * (1 - (List.map (fun w => 1 / (w + 1)) tail).sum) =
      1 - (1 / (w + 1) + (List.map (fun w => 1 / (w + 1)) tail).sum) +
        (1 / (w + 1)) * (List.map (fun w => 1 / (w + 1)) tail).sum by ring]

private theorem deficit_cap (rows : List ℚ) {x : ℚ} (hx : 0 ≤ x)
    (hrows : ∀ w ∈ rows, x ≤ w) : deficit rows ≤ rows.length / (x + 1) := by
  induction rows with
  | nil => simp [deficit]
  | cons w tail ih =>
    have hw : x ≤ w := hrows w (by simp)
    have hfrac : 1 / (w + 1) ≤ 1 / (x + 1) :=
      one_div_le_one_div_of_le (by linarith) (by linarith)
    have ht := ih (fun y hy => hrows y (by simp [hy]))
    simp only [deficit, List.map_cons, List.sum_cons, List.length_cons, Nat.cast_succ, add_div] at *
    linarith

/-- Soundness of the next-row abundance cutoff. `prefix / target` is the
reciprocal abundance of the rows still to be enumerated. -/
theorem row_horizon_sound {rows : List ℚ} {x front target : ℚ}
    (hx : 0 ≤ x) (htarget : 0 < target) (hfront : front < target)
    (hrows : ∀ w ∈ rows, x ≤ w) (hbalance : inverseAbundance rows = front / target) :
    x + 1 ≤ rowHorizon rows.length front target := by
  have hlo := product_deficit rows (fun w hw => hx.trans (hrows w hw))
  have hhi := deficit_cap rows hx hrows
  rw [hbalance] at hlo
  have hden : 0 < 1 - front / target := by
    have hpr : front / target < 1 := (div_lt_iff₀ htarget).mpr (by simpa using hfront)
    linarith
  have hbound : 1 - front / target ≤ rows.length / (x + 1) := by linarith
  have hx1 : 0 < x + 1 := by linarith
  unfold rowHorizon
  apply (le_div_iff₀ hden).mpr
  rw [mul_comm]
  exact (le_div_iff₀ hx1).mp hbound

/-- A necessary integer check after the first row of a two-row tail is fixed. -/
def possibleHead (num den x : ℕ) : Prop :=
  ((num : ℤ) - den) * (x : ℤ) - den ∣ (den : ℤ) * ((x : ℤ) + 1)

instance (num den x : ℕ) : Decidable (possibleHead num den x) := by
  unfold possibleHead
  infer_instance

private theorem pair_implies_head {num den x y : ℕ}
    (hproduct : num * x * y = den * (x + 1) * (y + 1)) : possibleHead num den x := by
  have h : (num : ℤ) * x * y = (den : ℤ) * ((x : ℤ) + 1) * ((y : ℤ) + 1) := by
    exact_mod_cast hproduct
  refine ⟨(y : ℤ), ?_⟩
  nlinarith only [h]

/-- A certified finite head check covers arbitrary positive values of the second row. -/
theorem two_row_check_sound {num den low high x y : ℕ}
    (hden : 0 < den) (hnum : den < num) (hx : 0 < x) (hxy : x ≤ y) (hlow : low ≤ x)
    (hcap : rowHorizon 2 1 ((num : ℚ) / den) < (high : ℚ) + 2)
    (cert : ∀ i : Fin (high + 1 - low), ¬ possibleHead num den (low + i.val)) :
    num * x * y ≠ den * (x + 1) * (y + 1) := by
  intro hproduct
  have hxq : (0 : ℚ) < x := by exact_mod_cast hx
  have hyq : (0 : ℚ) < y := by exact_mod_cast (hx.trans_le hxy)
  have hdq : (0 : ℚ) < den := by exact_mod_cast hden
  have hnq : (den : ℚ) < num := by exact_mod_cast hnum
  have hpq : (num : ℚ) * x * y = (den : ℚ) * ((x : ℚ) + 1) * ((y : ℚ) + 1) := by
    exact_mod_cast hproduct
  have htarget : (1 : ℚ) < (num : ℚ) / den := (lt_div_iff₀ hdq).mpr (by simpa using hnq)
  have hnum_ne : (num : ℚ) ≠ 0 := by linarith
  have hx_ne : (x : ℚ) + 1 ≠ 0 := by linarith
  have hy_ne : (y : ℚ) + 1 ≠ 0 := by linarith
  have hbalance : inverseAbundance [x, y] = 1 / ((num : ℚ) / den) := by
    simp only [inverseAbundance, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one]
    rw [one_div_div]
    field_simp [hnum_ne, hx_ne, hy_ne]
    nlinarith only [hpq]
  have hlim := row_horizon_sound (rows := [(x : ℚ), (y : ℚ)]) hxq.le
    (by linarith : 0 < (num : ℚ) / den) htarget
    (by simpa using (show (x : ℚ) ≤ y by exact_mod_cast hxy)) hbalance
  norm_num at hlim
  have hlt : (x : ℚ) < (high : ℚ) + 1 := by linarith
  have hltNat : x < high + 1 := by exact_mod_cast hlt
  let i : Fin (high + 1 - low) := ⟨x - low, by omega⟩
  have hi : low + i.val = x := by dsimp [i]; omega
  apply cert i
  rw [hi]
  exact pair_implies_head hproduct

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem first_source_tail_table :
    ∀ i : Fin (3390 + 1 - 1682), ¬ possibleHead 345754804 345550921 (1682 + i.val) := by
  decide +kernel

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
private theorem second_source_tail_table :
    ∀ i : Fin (3630 + 1 - 1682), ¬ possibleHead 345741356 345550921 (1682 + i.val) := by
  decide +kernel

theorem source_tail_targets :
    (8 * 51421 / (641 : ℚ)^2) / (1682 / 1681) = 345754804 / 345550921 ∧
    (8 * 51419 / (641 : ℚ)^2) / (1682 / 1681) = 345741356 / 345550921 := by
  norm_num

/-- Two exact branch exclusions after `41²` in the three-row source search. -/
theorem source_after_forty_one_square (x y : ℕ) (hmin : 1682 ≤ x) (hxy : x ≤ y) :
    345754804 * x * y ≠ 345550921 * (x + 1) * (y + 1) ∧
    345741356 * x * y ≠ 345550921 * (x + 1) * (y + 1) := by
  constructor
  · exact two_row_check_sound (by decide) (by decide) (by omega) hxy hmin
      (by norm_num [rowHorizon]) first_source_tail_table
  · exact two_row_check_sound (by decide) (by decide) (by omega) hxy hmin
      (by norm_num [rowHorizon]) second_source_tail_table

end OMA.Erdos1052ResidualHorizon

#print axioms OMA.Erdos1052ResidualHorizon.row_horizon_sound
#print axioms OMA.Erdos1052ResidualHorizon.source_after_forty_one_square
