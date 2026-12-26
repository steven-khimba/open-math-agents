import Mathlib.Tactic
namespace Diffuse1052

theorem ledger (g a seed other c discount sc tc abundance : ℝ)
    (hg : g=a+seed+other) (hd : c+discount=a+1)
    (hsc : sc+tc=seed+other+abundance-(a+1)-discount) :
    g = 3*a+2-c+sc+tc-abundance := by linarith

theorem thirds (s k r L : ℝ) (hl : 0 ≤ L) (hr : 0 ≤ r) :
    2*(s+k+r)*L ≤ 3*(max (2*s) k+r)*L := by
  have h : 2*(s+k+r) ≤ 3*(max (2*s) k+r) := by
    linarith [le_max_left (2*s) k, le_max_right (2*s) k]
  exact mul_le_mul_of_nonneg_right h hl

theorem dyadic_congruence (u b h v w : ℤ)
    (hu : u*(v*b-1) = h*w+1) : u+1 = u*v*b-h*w := by
  linear_combination -hu

theorem harmonic_block (A g : ℝ) (ha : 1 ≤ A) (hg : 0 < g) (ht : g ≤ 2*A+1) :
    g*(A/g+1) ≤ 4*A := by
  rw [mul_add,mul_div_cancel₀ _ (ne_of_gt hg),mul_one]
  linarith

theorem discounted_copy (r b t : ℝ) (h : r+1=t*b) (hr : 1 ≤ r) :
    t*b ≤ 2*r := by linarith

#print axioms ledger
#print axioms thirds
#print axioms dyadic_congruence
#print axioms harmonic_block
#print axioms discounted_copy
end Diffuse1052
