import Mathlib.Tactic
namespace SquareLedger1052

theorem square {D K X d y k e s : ℤ}
    (h : K*d*(y+s)=D*X^2+(D-K*d)*X+K*(k*e-(1-s)*d))
    (hs : s^2=s) :
    (2*D*X+D-K*d)^2 = 4*D*K*d*(y+s)+(D+(1-2*s)*K*d)^2-4*D*K*k*e := by
  linear_combination -4*D*h - 4*K^2*d^2*hs

theorem predecessor {D K X y e : ℤ}
    (h : K*y=D*X^2+(D-K)*X+K*(e-1)) :
    (2*D*X+D-K)^2 = 2*D*K*(2*y+1-e) + (D^2+K^2-2*D*K*e) := by
  linear_combination -4*D*h

theorem predecessor_linear {D K X y e : ℤ}
    (h : K*y=D*X^2+(D-K)*X+K*(e-1)) :
    K*(2*y+1-e) = 2*D*X^2+2*(D-K)*X+K*(e-1) := by
  linear_combination 2*h

theorem AF {b H f k v w d j R z a : ℝ} (hl : b-f+k-1 ≤ H)
    (hk : 0 ≤ k) (hv : d+j ≤ v) (hd : 0 ≤ d) (hj : 0 ≤ j) (hw : 0 ≤ w)
    (hf : a+k ≤ f) (ha : 0 ≤ a)
    (hr : R ≤ j+max d (j+w))
    (hh : 2*H ≤ k+d+R+max (H+max a (k+d)) (k+j+w)+z) (hz : 0 ≤ z) :
    b ≤ 2*f+3*v-a+z+2 ∨ b ≤ 2*f+2*v+w+z+2 := by
  rcases le_total (H+max a (k+d)) (k+j+w) with h|h
  · rw [max_eq_right h] at hh
    right
    have hu : max d (j+w) ≤ v+w := max_le (by linarith) (by linarith)
    linarith
  rw [max_eq_left h] at hh
  rcases le_total a (k+d) with m|m
  · rw [max_eq_right m] at hh
    rcases le_total d (j+w) with c|c
    · rw [max_eq_right c] at hr
      right
      linarith
    · rw [max_eq_left c] at hr
      left
      linarith
  rw [max_eq_left m] at hh
  right
  have hu : max d (j+w) ≤ v+w := max_le (by linarith) (by linarith)
  linarith

theorem interval {x y m h k w d : ℝ} (hg : y-x=m-d)
    (ht : w ≤ k-h) (hc : -1 ≤ d+0.123*w-0.091*m) :
    y-x ≤ 0.909*m+0.123*(k-h)+1 := by linarith

theorem sparse {L m e : ℝ} (h : L ≤ 0.909*m+e) (hm : m ≤ 1.10*L) :
    L ≤ 10000*e := by linarith

#print axioms square
#print axioms predecessor
#print axioms predecessor_linear
#print axioms AF
#print axioms interval
#print axioms sparse
end SquareLedger1052
