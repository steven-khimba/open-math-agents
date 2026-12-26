import Mathlib.Tactic

namespace ForestMoment1052

-- The two inequalities from abc are hypotheses, with logarithmic variables.
theorem large_input {h u j ε C m b c L : ℝ} (he : 0 < ε)
    (hj : 0 ≤ j) (hu : u+j ≤ b) (hb : b ≤ c*h)
    (habc : h+u+m ≤ (1+ε)*(2*u+j+m+1)+C)
    (hlarge : (1+ε)+C ≤ (1-(1+2*ε)*c-ε*L)*h) :
    L*h ≤ m := by
  apply le_of_mul_le_mul_left _ he
  linarith [mul_nonneg he.le hj,
    mul_le_mul_of_nonneg_left (hu.trans hb) (show 0 ≤ 1+2*ε by linarith)]

-- The endpoint charge is bounded separately when it lies beyond the cut.
theorem region {y w u j j' C r t : ℝ}
    (hy : y ≤ u+w) (hw : w ≤ 3*u+2*(j+j')+C)
    (hu : u ≤ r) (hj : j ≤ r) (hj' : j' ≤ r+t) :
    y ≤ 8*r+2*t+C := by linarith

theorem region_size {y r t T K C : ℝ} (hT : 0 ≤ T) (ht : t ≤ T)
    (hc : C ≤ T) (hlo : (8*K+4)*T ≤ y) (hhi : y ≤ 8*r+2*t+C) :
    K*T ≤ r := by linarith

theorem marked_count {L U B F t : ℝ} (ht : 0 ≤ t) (hb : B ≤ L)
    (hu : 0 ≤ U) (hf : (L+U)*t ≤ F) :
    (L+U+B)*t ≤ 2*F := by nlinarith

-- On leaves the triangular weight is at most h-T.
-- The other nodes each require at most T.
theorem threshold {L U B S H T W : ℝ} (ht : 0 ≤ T) (hb : B ≤ L)
    (hw : W ≤ H-L*T+(U+B+S)*T) :
    W ≤ H+U*T+S*T := by nlinarith

theorem absorb {c d β k M e : ℝ}
    (h : c*d*M ≤ β*M+2*c*k*M+e) (hp : 0 < c*d-β-2*c*k) :
    M ≤ e/(c*d-β-2*c*k) := by
  apply (le_div_iff₀ hp).mpr
  linarith

#print axioms large_input
#print axioms region
#print axioms region_size
#print axioms marked_count
#print axioms threshold
#print axioms absorb
end ForestMoment1052
