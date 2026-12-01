import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Ordered abundance search bound for a list of remaining unitary prime powers.
The split between a computable bound and its coverage proof follows the shape
of the abundance checker in the Erdős 470 proof (PR #120072).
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

end OMA.Erdos1052ResidualHorizon

#print axioms OMA.Erdos1052ResidualHorizon.row_horizon_sound
