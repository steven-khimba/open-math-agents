import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace E938.Orbit
variable {K : Type*} [CommRing K]

/-- t=s+a and T=t^p, S=s^p, A=a^p. Y and Z are the normalised
high parts at inverse points. No division in this identity. -/
theorem separation (t T S A Y Z k v u w : K)
    (ht : T=S+A) (hp : t*(Y+Z)^2=T)
    (hy : t*Y^2=2*k*v+u) (hz : t*Z^2=2*k*v+w)
    (hs : S=u+w) (hu : u*w=1) :
    8*k*v*T=A^2-4 := by
  have hm : t*(Y-Z)^2*T=S^2-4 := by
    have hd : t*(Y-Z)*(Y+Z)=u-w := by linear_combination hy - hz
    rw [← hp, hs]
    calc
      _ = (t*(Y-Z)*(Y+Z))^2 := by ring
      _ = _ := by rw [hd]; linear_combination -4*hu
  have ha : T+t*(Y-Z)^2=8*k*v+2*S := by
    linear_combination -hp + 2*hy + 2*hz - 2*hs
  linear_combination hm - T*ha + (T-S+A)*ht

/-- Cross coefficient of the transformed primitive, with U,V the
values of its high part and a,b the p-th powers of the points. -/
theorem polar (I J U V a b : K) (hi : I+a*U=0) (hj : J+b*V=0) :
    I+J+a*V+b*U=(a-b)*(V-U) := by
  linear_combination hi + hj

/-- The nonzero common value forces the same p-th power of the
orbit invariant. -/
theorem injective [IsDomain K] (x y c d : K) (hd : d ≠ 0)
    (hx : c*x=d) (hy : c*y=d) : x=y := by
  have hc : c ≠ 0 := by
    intro z
    apply hd
    rw [← hx, z, zero_mul]
  exact mul_left_cancel₀ hc (hx.trans hy.symm)
#print axioms separation
#print axioms polar
#print axioms injective
end E938.Orbit
