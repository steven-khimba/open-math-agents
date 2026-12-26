import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace MovingPrefix1052

theorem elimination (A B C V Zu Pu Zw Pw L Q T : ℤ)
    (hz : Zu * Zw = L * Q) :
    A * Zu * (C * Pu * Pw - V) - C * Pu * L * B * T =
    A * C * Zu * Pu * (Pw - Zw) - A * V * Zu + C * Pu * L * (A * Q - B * T) := by
  linear_combination A * C * Pu * hz

theorem one_change (C z P V T : ℤ) :
    (C * (z * (1 - T) - 1) * P - V) - (C * (z - 1) * P - V) =
    -(C * z * P * T) := by ring

theorem no_cancel (x y m : ℤ) (hx : ¬ m ∣ x) (hy : m ∣ y) : x - y ≠ 0 := by
  intro h
  exact hx ((sub_eq_zero.mp h).symm ▸ hy)

theorem prefixBound (p : ℕ → ℤ) (D : ℤ) (h0 : p 0 = 0)
    (n : ℕ) (step : ∀ i < n, p (i+1) ≤ 2*p i + D) :
    p n ≤ (2^n-1)*D := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    have prev := ih (fun i hi => step i (by omega))
    rw [pow_succ]
    linarith [step n (by omega)]

#print axioms elimination
#print axioms one_change
#print axioms no_cancel
#print axioms prefixBound
end MovingPrefix1052
