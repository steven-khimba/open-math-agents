import Mathlib.Tactic
namespace AllFive1052

-- Numerator of F(T)-F(U) after clearing denominators.
theorem difference (t u hp hu q : ℤ)
    (h : hp - hu = (t-u)*q) :
    (hp+1)*(u+1)-(hu+1)*(t+1) =
      (t-u)*((u+1)*q-(hu+1)) := by
  linear_combination (u+1)*h

-- The factor left after dividing by T-U is a 5-adic unit.
theorem unit_coeff (u hu q : ℤ) (h1 : u%5=1) (h2 : hu%5=1)
    (h3 : q%5=4) : ((u+1)*q-(hu+1))%5=1 := by
  rw [Int.sub_emod,Int.mul_emod,Int.add_emod,Int.add_emod hu,h1,h2,h3]
  norm_num

theorem cost (J h s ℓ : ℝ) (hn : 0 ≤ s) (hs : s ≤ 9*(J-1)/4)
    (hh : h ≤ 7/3) (hl : ℓ ≤ 2+J) :
    h*s + ℓ ≤ 7*J := by
  nlinarith

#print axioms difference
#print axioms unit_coeff
#print axioms cost
end AllFive1052
