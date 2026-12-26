import Mathlib.Tactic
namespace EightSteps1052

theorem triple (x : ℤ) :
    128*(8*(8*x-1)-1)-1=8192*x-1153 ∧
    8*(128*(8*x-1)-1)-1=8192*x-1033 ∧
    8*(8*(128*x-1)-1)-1=8192*x-73 := by
  constructor
  · ring
  constructor <;> ring

theorem translation {p : ℕ} [Fact p.Prime] (x b : ZMod p) (h : b ≠ 0) :
    ∃ k : ℕ, k < p ∧ x - k*b = 0 := by
  let z := x / b
  refine ⟨z.val, ZMod.val_lt z, ?_⟩
  rw [ZMod.natCast_zmod_val]
  exact sub_eq_zero.mpr (div_mul_cancel₀ x h).symm

theorem path_loss {n k w len kept : ℕ}
    (h : len ≤ kept + (w-1) + (w-1) + k*w) (hc : kept ≤ n) :
    len ≤ n + 2*(w-1) + k*w := by omega

theorem cost_bound (bad branches singles leaves paths : ℕ)
    (h : paths ≤ bad + branches + singles + leaves)
    (hcount : 2*branches ≤ paths) (hl : leaves ≤ 4) :
    paths ≤ 2*(bad+singles+4) := by omega

theorem step_weight (b s n t x : ℝ)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hb : b ≤ 2*(s+n+4)) (hn : 9*n ≤ t)
    (hx : x ≤ t+8*(157354*(b+34)+34+b)) :
    x ≤ 3000000*(s+t+30) := by
  linarith

#print axioms triple
#print axioms translation
#print axioms path_loss
#print axioms cost_bound
#print axioms step_weight
end EightSteps1052
