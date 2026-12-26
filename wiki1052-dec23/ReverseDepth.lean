import Mathlib.Tactic
namespace ReverseDepth1052

theorem cut (W L D : ℝ) (hd : 0 < D) (hw : 1 < W)
    (eq : D*W = L) (gap : D+1 ≤ L) :
    1/(D+1) ≤ 1 - 1/W := by
  have hp : 0 < W := by linarith
  have hx : 0 < D+1 := by linarith
  field_simp
  nlinarith

theorem step (parent child paid e m : ℝ)
    (hp : paid ≤ parent) (he : 0 ≤ e) (hm : 0 < m)
    (eq : m*child = e*paid) :
    child ≤ parent * (e/m) := by
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left hp he]

theorem amplification (k : ℕ) (u : ℕ → ℝ) (g : ℝ)
    (hg : 0 ≤ g) (chain : ∀ i < k, u i ≤ (1+g)*u (i+1)) :
    u 0 ≤ (1+g)^k * u k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, mul_assoc]
    exact le_trans (ih fun i hi => chain i (by omega))
      (mul_le_mul_of_nonneg_left (chain k (by omega)) (by positivity))

theorem layer (H previous out incoming t : ℝ)
    (balance : H = previous + incoming)
    (exit : out + t ≤ H) (internal : previous ≤ out) :
    t ≤ incoming := by linarith

#print axioms cut
#print axioms step
#print axioms amplification
#print axioms layer
end ReverseDepth1052
