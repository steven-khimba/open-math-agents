import Mathlib.Tactic
namespace ParentOrders1052

theorem pooled (R b l D L U V A B W : ℝ)
    (half : 1 ≤ 2*b) (pos : 0 < l) (cover : b ≤ D*l)
    (u : U ≤ L*l) (v : V ≤ 3*b)
    (tu : (L-1)*l ≤ U-A) (yv : 3*b ≤ b+V-B)
    (ty : (L-1)*l+3*b ≤ W)
    (all : 1+W-A-B ≤ R) (cap : R < 3) : L < 2*D+2 := by
  by_contra! h
  have := mul_nonneg (sub_nonneg.mpr h) pos.le
  linarith

theorem firstHit (D h e d : ℝ) (pos : 0 < D) (dp : 0 < d)
    (minHit : D ≤ h*d) (maxHit : e*d ≤ 2*D) (later : 3*h ≤ e) :
    False := by nlinarith

theorem shorter (D A B g k : ℝ) (pos : 0 < D) (kk : 0 < k)
    (small : 2*k < g) (big : 2 < g)
    (first : g*A ≤ 2*D) (second : g*B ≤ k*(2*D)) :
    A < D ∧ B < D := by
  constructor
  · by_contra! h
    nlinarith
  · by_contra! h
    nlinarith

theorem halfCase (D A B : ℝ) (i : 2*A < 2*D) (j : 2*B < 2*D) :
    A < D ∧ B < D := by constructor <;> linarith

#print axioms pooled
#print axioms firstHit
#print axioms shorter
#print axioms halfCase
end ParentOrders1052
