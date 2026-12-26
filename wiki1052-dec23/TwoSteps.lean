import Mathlib.Tactic
namespace TwoSteps1052

-- The two small moduli constrain the order of steps along a path.
theorem mod_three (x z : ℕ) (hx : x < 3) (hz : z < 3)
    (hx0 : x ≠ 0) (hz0 : z ≠ 0) (h : z*x % 3 ≠ 1) :
    z*x % 3 = 2 ∧ (x = 1 → z = 2) := by
  interval_cases x <;> interval_cases z <;> norm_num at *

theorem mod_five (x z : ℕ) (hx : x < 5) (hx0 : x ≠ 0)
    (hz : z = 2 ∨ z = 3) (h : z*x % 5 ≠ 1) :
    (x = 1 ∧ z = 2 ∧ z*x % 5 = 2) ∨ (x = 1 ∧ z = 3 ∧ z*x % 5 = 3) ∨
    (x = 2 ∧ z = 2 ∧ z*x % 5 = 4) ∨ (x = 3 ∧ z = 3 ∧ z*x % 5 = 4) ∨
    (x = 4 ∧ z = 2 ∧ z*x % 5 = 3) ∨ (x = 4 ∧ z = 3 ∧ z*x % 5 = 2) := by
  rcases hz with rfl | rfl <;> interval_cases x <;> norm_num at *

-- The affine recurrence translates by minus one modulo any divisor of a-1.
theorem shift {p a : ℕ} (x : ℕ → ℕ) (ha : a ≡ 1 [MOD p])
    (step : ∀ i, x (i+1) + 1 = a * x i) (j : ℕ) :
    x j + j ≡ x 0 [MOD p] := by
  induction j with
  | zero => exact Nat.ModEq.refl _
  | succ j ih =>
    rw [show x (j+1) + (j+1) = (x (j+1)+1)+j by omega, step]
    exact ((ha.mul_right (x j)).add_right j).trans (by simpa using ih)

theorem twice {p : ℕ} (hp : 0 < p) (x : ℕ → ℕ)
    (h : ∀ j, x j + j ≡ x 0 [MOD p]) :
    ∃ i j, 1 ≤ i ∧ i < j ∧ j ≤ 2*p ∧ p ∣ x i ∧ p ∣ x j := by
  let i := if x 0 % p = 0 then p else x 0 % p
  have hi : 1 ≤ i ∧ i ≤ p := by
    have := Nat.mod_lt (x 0) hp
    unfold i
    split <;> omega
  have hm : i ≡ x 0 [MOD p] := by
    unfold i Nat.ModEq
    split <;> simp_all
  have hm' : i+p ≡ x 0 [MOD p] := by
    unfold Nat.ModEq at *
    simpa using hm
  have get : ∀ k, k ≡ x 0 [MOD p] → p ∣ x k := by
    intro k hk
    have hh : x k + k ≡ 0 + k [MOD p] := (h k).trans (by simpa using hk.symm)
    exact Nat.modEq_zero_iff_dvd.mp (Nat.ModEq.add_right_cancel (Nat.ModEq.refl k) hh)
  exact ⟨i, i+p, hi.1, by omega, by omega, get _ hm, get _ hm'⟩

theorem path_count {m edges leaves branches stops : ℕ}
    (h : m ≤ edges + leaves + branches + stops)
    (hd : edges + 2*branches ≤ m) :
    m - edges ≤ 2*(leaves + stops) := by omega

theorem charge {R B K s L : ℝ} (hk : 0 ≤ K) (hr : R ≤ B+K*s)
    (hs : s ≤ 2*(L+B)) : R ≤ (1+2*K)*B+2*K*L := by nlinarith

#print axioms mod_three
#print axioms mod_five
#print axioms shift
#print axioms twice
#print axioms path_count
#print axioms charge
end TwoSteps1052
