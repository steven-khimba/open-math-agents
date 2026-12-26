import Mathlib.Tactic
namespace LowerGap1052

theorem recurrence {x y n d f g : ℤ}
    (h : f = d*x-n) (k : g = f*y-n*(x+1)) :
    f*y = d*x^2 + (d-f)*x + g-f := by
  rw [k,h]
  ring

theorem shift {x y d f g : ℤ}
    (h : f*y = d*x^2 + (d-f)*x + g-f) :
    f*(y+1) = d*(x+1)^2 - (d+f)*(x+1) + f+g := by
  rw [mul_add f y, h]
  ring

theorem common_prime {p b n : ℤ} (hb : p ∣ b) (hn : p ∣ n) :
    p ∣ b-n := dvd_sub hb hn

theorem square {a b c x y r : ℚ} (h : y = a*x^2+b*x+c) :
    (2*a*x+b)^2 = 4*a*(y-r) + (b^2-4*a*(c-r)) := by
  rw [h]
  ring

theorem forced_shift {a b c r : ℚ} (ha : a ≠ 0)
    (h : b^2-4*a*(c-r) = 0) (x : ℚ) :
    a*x^2+b*x+c-r = a*(x-(-b/(2*a)))^2 := by
  field_simp
  nlinarith [congrArg (fun t : ℚ => a*t) h]

theorem nonzero_middle {d f : ℚ} (hd : 0 < d) (hf : 0 < f) :
    -(d+f) ≠ 0 := by linarith

#print axioms recurrence
#print axioms shift
#print axioms common_prime
#print axioms square
#print axioms forced_shift
#print axioms nonzero_middle
end LowerGap1052

namespace LowerGap1052

theorem integer_square {x y d f g : ℤ}
    (h : f*y = d*x^2 + (d-f)*x + g-f) (u : ℤ) :
    (2*d*x+d-f)^2 = 2*d*(2*f*y+u) + ((d+f)^2-4*d*g-2*d*u) := by
  linear_combination -4*d*h

theorem radical_contradiction {m b R : ℚ} (hm : 300 < m)
    (hb : b ≤ 0.014*m)
    (hl : (0.92/3)*(m-2-3*b) ≤ R)
    (hu : R ≤ (4.01/65536)*m + 2.01*(m/12+3*b+2) + 1.01*(b+1)+1) :
    False := by linarith

theorem shift_price {x y w : ℚ} (h : x ≥ 0)
    (hsmall : y ≤ 0.46 → w ≤ 2*y+0.01)
    (habc : 0.95 < x+w) :
    0.92 ≤ x+2*y := by
  by_cases hy : y ≤ 0.46
  · linarith [hsmall hy]
  · linarith

#print axioms integer_square
#print axioms radical_contradiction
#print axioms shift_price
end LowerGap1052
