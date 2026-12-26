import Mathlib.Tactic
namespace UpwardMatching1052

theorem two_step {b b' b'' f f' r s j k e : ℝ}
    (hf : f=2*b-b') (hg : f'=2*b'-b'')
    (ha : (1-e)*b ≤ 2*f+f'-j-k+r+s) :
    b''+k ≤ (3+e)*b-j+r+s := by linarith

theorem next_bound {b' b'' k s' t : ℝ} (h : s' ≤ b')
    (ht : b'+s' ≤ b''+k) (hu : b''+k ≤ t) :
    2*s' ≤ t := by linarith

theorem marked {a s s' : ℝ} (ha : 3 ≤ a)
    (hs : 0 ≤ s) (ht : 2*s' ≤ a+s) :
    a + 1.5*s + 0.5*s' ≤ a*(1+s/2)*(5/4) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) hs]

theorem unmarked {a s s' : ℝ} (ha : 3 ≤ a) (hs : 0 ≤ s)
    (ht : 0 ≤ s') :
    a + 1.5*s + s' ≤ a*(1+s/2)*(1+s'/3) := by
  have hp := mul_nonneg (mul_nonneg (show 0 ≤ a by linarith) hs) ht
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) hs, mul_nonneg (sub_nonneg.mpr ha) ht]

theorem price : (3:ℚ)/2*(5/4)=15/8 := by norm_num

#print axioms two_step
#print axioms next_bound
#print axioms marked
#print axioms unmarked
#print axioms price
end UpwardMatching1052
