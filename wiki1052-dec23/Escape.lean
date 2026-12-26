import Mathlib.Tactic

namespace Escape1052

def Q (r a b c d : ℤ) := a*b+a*c+a*d+b*c+b*d+c*d-r*(a+b+c+d)

theorem low_terms (r x a b c d : ℤ) :
    x^3 ∣ ((1+r*x)*(1-x*a)*(1-x*b)*(1-x*c)*(1-x*d)-1 -
      (x*(r-(a+b+c+d)) + x^2*Q r a b c d)) := by
  refine ⟨r*(a*b+a*c+a*d+b*c+b*d+c*d) -
    (1+r*x)*(a*b*c+a*b*d+a*c*d+b*c*d) + x*(1+r*x)*a*b*c*d, ?_⟩
  unfold Q
  ring

theorem shrink {r y s t q q' M : ℤ} 
    (hs : s-r=2*(t-r)) (hq : M ∣ q'-q)
    (h : (2*y)^2*M ∣ 2*y*(r-s)+(2*y)^2*q) :
    y^2*M ∣ y*(r-t)+y^2*q' := by
  obtain ⟨z,hz⟩ := h
  obtain ⟨k,hk⟩ := hq
  refine ⟨z+k, ?_⟩
  apply mul_left_cancel₀ (show (4:ℤ) ≠ 0 by decide)
  linear_combination hz + 2*y*hs + 4*y^2*hk

theorem remove_column {r l w k t : ℤ} (h : l=r+w*k) :
    (l+w*k+2*w*t)-r = 2*((l+w*t)-r) := by
  linear_combination -h

theorem same_quadratic {r a b c d A B C D M : ℤ}
    (ha : M ∣ A-a) (hb : M ∣ B-b) (hc : M ∣ C-c) (hd : M ∣ D-d) :
    M ∣ Q r A B C D-Q r a b c d := by
  obtain ⟨u,hu⟩ := ha
  obtain ⟨v,hv⟩ := hb
  obtain ⟨w,hw⟩ := hc
  obtain ⟨z,hz⟩ := hd
  refine ⟨u*(B+C+D-r)+v*(a+C+D-r)+w*(a+b+D-r)+z*(a+b+c-r), ?_⟩
  unfold Q
  linear_combination (B+C+D-r)*hu + (a+C+D-r)*hv + (a+b+D-r)*hw + (a+b+c-r)*hz

#print axioms low_terms
#print axioms shrink
#print axioms remove_column
#print axioms same_quadratic
end Escape1052
