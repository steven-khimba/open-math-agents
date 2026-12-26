import Mathlib.Tactic
import Mathlib.NumberTheory.FLT.MasonStothers
open Polynomial UniqueFactorizationMonoid
namespace ParentExclusion1052
variable {k : Type*} [Field k] [CharZero k] [DecidableEq k]

theorem pairBound (f g G A B : k[X]) (hf : f ≠ 0) (hg : g ≠ 0)
    (hG : G ≠ 0) (hA : A ≠ 0) (hB : B ≠ 0)
    (hp : 0 < f.natDegree) (hne : f ≠ g)
    (fg : IsCoprime f g) (ab : IsCoprime A B)
    (sf : f+1 = G*A) (sg : g+1 = G*B) :
    min f.natDegree g.natDegree + 1 ≤
      (radical (f*B * (-(g*A)))).natDegree := by
  have fa : IsCoprime f A := by
    exact ⟨-1,G,by rw [← sf]; ring⟩
  have gb : IsCoprime g B := by
    exact ⟨-1,G,by rw [← sg]; ring⟩
  have co : IsCoprime (f*B) (-(g*A)) :=
    ((fg.mul_right fa).mul_left (gb.symm.mul_right ab.symm)).neg_right
  have sum : f*B + -(g*A) + (B-A) = 0 := by
    linear_combination B*sf - A*sg
  have nz : B-A ≠ 0 := by
    intro he
    apply hne
    rw [sub_eq_zero.mp he] at sg
    exact add_right_cancel (sf.trans sg.symm)
  have fdeg : f.natDegree = G.natDegree + A.natDegree := by
    rw [← natDegree_mul hG hA, ← sf, ← C_1, natDegree_add_C]
  have gdeg : g.natDegree = G.natDegree + B.natDegree := by
    rw [← natDegree_mul hG hB, ← sg, ← C_1, natDegree_add_C]
  rcases Polynomial.abc (mul_ne_zero hf hB) (neg_ne_zero.mpr (mul_ne_zero hg hA))
      nz co sum with h|h
  · have hh := h.1
    rw [natDegree_mul hf hB] at hh
    have ub := natDegree_le_of_dvd
      (radical_mul_dvd (a := f*B * (-(g*A))) (b := B-A))
      (mul_ne_zero radical_ne_zero radical_ne_zero)
    rw [natDegree_mul radical_ne_zero radical_ne_zero] at ub
    have loss := natDegree_radical_le (a := B-A)
    have diff := natDegree_sub_le B A
    omega
  · have he := congrArg natDegree (eq_C_of_derivative_eq_zero h.1)
    rw [natDegree_mul hf hB, natDegree_C] at he
    omega

theorem pooled (R b l D L U V A B W H : ℝ)
    (pos : 0 < l) (cover : b ≤ D*l) (deg : 2*D+2 ≤ L)
    (u : U ≤ L*l) (v : V ≤ H)
    (tu : (L-1)*l ≤ U-A) (yv : H ≤ b+V-B)
    (ty : (L-1)*l+H ≤ W)
    (all : 1+W-A-B ≤ R) : 1+H+b ≤ R := by
  have := mul_nonneg (sub_nonneg.mpr deg) pos.le
  linarith

#print axioms pairBound
#print axioms pooled
end ParentExclusion1052
