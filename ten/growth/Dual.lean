import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Dual

theorem differences (x u v e f : ℕ) (hu : u+e=v)
    (hf : u*(x+1)+f=v*x) (hx : ¬ x ∣ v) :
    e*(x+1)=u+(e+f) ∧ e*x+e=v+f ∧ e≠f := by
  have he : e*x=u+f := by
    rw [← hu] at hf
    nlinarith
  refine ⟨by nlinarith,by omega,?_⟩
  intro eq
  apply hx
  exact ⟨e,by rw [mul_comm,he,← eq,hu]⟩

theorem abc_margin (H err logRad constant : ℚ)
    (hp : 0 < H) (he : err ≤ H/10000) (hc : constant+1 ≤ H/100)
    (abc : H-1-err ≤ constant+101/100*(logRad+2*err)) :
    95/100*H ≤ logRad := by linarith

theorem two_unproductive (H P w : ℚ) (hp : 0 < H)
    (hg : 19*P ≤ 10*H) (rad : 95/100*H ≤ w)
    (upper : w ≤ P+P/16+H/16) : False := by linarith

theorem two_heavy (H x y w : ℚ) (hp : 100 ≤ H)
    (hx : H/5 ≤ x) (hy : y ≤ H+2) (rad : 95/100*H ≤ w)
    (upper : w ≤ H - 15/16*x + y/16) : False := by linarith

theorem later_heavy (H Q X : ℚ) (b : ℕ) (hp : 100 ≤ H)
    (hq : Q ≤ H+3) (hx : 32*H ≤ X) (h : X=b*Q) : 16 ≤ b := by
  by_contra! hsmall
  have hb : (b:ℚ) < 16 := by exact_mod_cast hsmall
  have hb0 : (0:ℚ) ≤ b := by positivity
  nlinarith

theorem count (k g b n p h : ℕ) (hk : k=g+b) (hn : n≤b+1)
    (prod : g ≤ 2*p + 8*n) (injection : p ≤ h+1)
    (spacing : 3*h ≤ g+6*n+3*b) : k ≤ 43*b+42 := by omega

#print axioms differences
#print axioms abc_margin
#print axioms two_unproductive
#print axioms two_heavy
#print axioms later_heavy
#print axioms count
end Dual

namespace Dual
theorem boundary_count (k g b n p h z : ℕ) (hk : k=g+b) (hn : n≤b+1)
    (prod : g ≤ 2*p + 8*n) (injection : p ≤ h+z)
    (spacing : 3*h ≤ g+6*n+3*b) : k ≤ 43*b+36+6*z := by omega
#print axioms boundary_count
end Dual

namespace Dual
theorem sharper_abc (H err logRad constant : ℚ)
    (hp : 0 < H) (he : err ≤ H/128) (hc : constant+1 ≤ H/100)
    (abc : H-1-err ≤ constant+101/100*(logRad+2*err)) :
    95/100*H ≤ logRad := by linarith

theorem sharper_pair (H P w : ℚ) (hp : 0 < H)
    (hg : 19*P ≤ 10*H) (rad : 95/100*H ≤ w)
    (upper : w ≤ P+P/8+H/8) : False := by linarith

theorem sharper_heavy (H x y w : ℚ) (hp : 100 ≤ H)
    (hx : H/5 ≤ x) (hy : y ≤ H+2) (rad : 95/100*H ≤ w)
    (upper : w ≤ H - 11/12*x + y/12) : False := by linarith

theorem sharper_recipient (H Q X : ℚ) (b : ℕ) (hp : 100 ≤ H)
    (hq : Q ≤ H+3) (hx : 14*H ≤ X) (h : X=b*Q) : 12 ≤ b := by
  by_contra! hsmall
  have hb : (b:ℚ) < 12 := by exact_mod_cast hsmall
  have hb0 : (0:ℚ) ≤ b := by positivity
  nlinarith

theorem block_penalty : 2 * (1023:ℕ)^720 ≤ 1024^720 := by
  set_option exponentiation.threshold 2048 in
    decide +kernel
#print axioms sharper_abc
#print axioms sharper_pair
#print axioms sharper_heavy
#print axioms sharper_recipient
#print axioms block_penalty
end Dual

namespace Dual
theorem weighted_escape (H B paid output : ℚ) (hp : 100 ≤ H)
    (hb : 32*B ≤ H) (he : paid ≤ 16/512*(H+2)+2)
    (ho : H/8 ≤ output) : paid+B < output := by linarith

theorem weighted_splice (L K P B C W : ℚ)
    (h₁ : P ≤ L+C) (h₂ : P ≤ B+C)
    (h₃ : 32768*(W-P) ≤ 32767*(K-L)+C) :
    32768*W ≤ 32767*K+B+32769*C := by linarith
#print axioms weighted_escape
#print axioms weighted_splice
end Dual
