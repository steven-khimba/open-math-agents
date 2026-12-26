import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace EntropyGap1052

theorem prepend (p x d r m q : ℤ)
    (parent : p+1=d*x) (child : x+r=m*q) :
    p+(d*r+1)=(d*m)*q := by
  linear_combination parent + d*child

theorem cut (s incoming added removed bottom loss : ℝ)
    (before : incoming ≤ 1+loss)
    (payment : s-loss ≤ removed)
    (extra : added ≤ loss)
    (minimum : s-loss ≤ bottom)
    (after : bottom-loss ≤ incoming+added-removed) :
    2*s ≤ 1+5*loss := by
  linarith

theorem split (s a b err : ℝ)
    (bound : s ≤ a+b+err)
    (ha : 2*a ≤ s+err) (hb : 2*b ≤ s+err)
    (small : 3*a ≤ s+err ∨ 3*b ≤ s+err) :
    s ≤ 11*err := by
  rcases small with h|h <;> linarith

theorem path (T P Q L D R : ℤ)
    (first : L=T*P+D)
    (second : T*(P*Q+1)=L*(Q-R)) :
    D*Q-T=T*P*R+D*R := by
  linear_combination -second - (Q-R)*first

theorem leak (input internal loss highOut smallOut cap : ℝ)
    (arrive : 1/2-internal ≤ input)
    (balance : input ≤ loss+highOut+smallOut)
    (budget : smallOut ≤ 1/4+cap) :
    1/4 ≤ internal+loss+highOut+cap := by
  linarith

#print axioms prepend
#print axioms cut
#print axioms split
#print axioms path
#print axioms leak
end EntropyGap1052
