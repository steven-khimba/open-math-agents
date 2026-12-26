import Mathlib.Tactic
namespace ReturnDerivative1052

-- The two log forms in the q coordinate, written for u=q^b.
theorem cancel_shift {u v b : ℚ} (hb : b ≠ 0) (hu : u+1 ≠ 0) :
    v - (b*u*v/(u+1))/b = v/(u+1) := by
  field_simp
  ring

-- The two normalisations ensure there is no archimedean loss on q.
theorem infinity {u : ℝ} (h : 1 ≤ u) : 1/2 ≤ u/(u+1) := by
  rw [le_div_iff₀ (by linarith : 0 < u+1)]
  linarith

theorem discrepancy {h n e c δ : ℝ} (hn : n ≤ h+δ)
    (hv : h+e ≤ n+δ) (he : c ≤ e+δ) : c ≤ 3*δ := by linarith

-- Removing all p copies from the numerator of qA.
theorem residual_height {H h R p d : ℝ} (hu : R ≤ H+d)
    (hn : 0 ≤ d) (hl : H-d ≤ p) (hd : h ≤ d) : max (R-p) h ≤ 2*d := by
  exact max_le (by linarith) (by linarith)

-- At most one chosen child per repeated seed. Simple seeds can pay
-- all their chosen children from a single shift.
theorem saved_mass {a s r q t c d : ℝ}
    (hb : q+t ≤ a+c) (hs : s ≤ q+c) (hr : r ≤ t-d) :
    s+r ≤ a+2*c-d := by linarith

theorem outside {a s l d : ℝ} (ha : a+1=s+l) (hs : s ≤ a+1-d) :
    d ≤ l := by linarith

#print axioms cancel_shift
#print axioms infinity
#print axioms discrepancy
#print axioms residual_height
#print axioms saved_mass
#print axioms outside
end ReturnDerivative1052
