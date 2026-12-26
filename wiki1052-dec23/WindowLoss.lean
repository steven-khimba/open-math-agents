import Mathlib.Tactic
namespace WindowLoss1052

theorem medium_fraction (small middle large : ℝ)
    (hs : small ≤ 1/2) (hm : middle ≤ 2/9) (hl : large ≤ 2*40^2*3/200000) :
    22/100 < 1-small-middle-large := by linarith

theorem gap (D P Q : ℝ) (h : 22/100 * (1/11) ≤ P + Q)
    (hp : P ≤ D) (hq : Q ≤ 25*D) : 1/1400 < D := by linarith

theorem tail (a b c L : ℝ) (h : L ≤ a+b+c) (ha : a ≤ L-1/1400)
    (hb : b ≤ 1/2000) : 1/5000 < c := by linarith

theorem sieve_error : (1:ℝ)/2 + 1/200000 < 1 := by norm_num

#print axioms medium_fraction
#print axioms gap
#print axioms tail
#print axioms sieve_error
end WindowLoss1052
