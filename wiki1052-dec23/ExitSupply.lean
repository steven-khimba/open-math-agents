import Mathlib.Tactic
namespace ExitSupply1052

theorem odd_step {q e r : ℕ} (he : Odd e) (hr : r ∣ q+1) :
    r ∣ q^e+1 := hr.trans (he.nat_add_dvd_pow_add_pow (x := q) (y := 1) |>.trans (by simp))

theorem descend {x y : ℕ} (hy : 3 ≤ y) (h : 2*y ≤ x+1) :
    y < x ∧ 5*y ≤ 3*x := by omega

theorem chain_bound (total ends ratio : ℝ) (hr : ratio < 1)
    (h : total - ends ≤ ratio*total) : total ≤ ends/(1-ratio) := by
  rw [le_div_iff₀ (by linarith : 0 < 1-ratio)]
  linarith

theorem label_rate (y h : ℝ) (hy : y ≤ 31/20) (hh : h ≤ 1/100) :
    16/25*y + 9/25*h ≤ 2489/2500 := by linarith

end ExitSupply1052
#print axioms ExitSupply1052.odd_step
#print axioms ExitSupply1052.descend
#print axioms ExitSupply1052.chain_bound
#print axioms ExitSupply1052.label_rate
