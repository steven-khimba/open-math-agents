import Mathlib.Tactic
namespace ForkPowers1052

theorem affine_minor (u r s : ℝ) :
    (-r^2*u*s)*(u-s) = (r^2*u)*(u-s) - (r*u)^2 + (r^2*u*s)*(1-u+s) := by ring

theorem fork_shape (A B C D G R X Y : ℤ) :
    G*(A*X-B)*(C*Y-D)-R =
      G*A*C*X*Y - G*A*D*X - G*B*C*Y + (G*B*D-R) := by ring

theorem scale_bound (i j E : ℝ) (hi : 0 < i)
    (he : E ≤ i/10)
    (abc : 9/10*(i+j) ≤ (i+j)/2+2*i+E) : j ≤ 5*i := by linarith

theorem tail_rewrite (A B C D X Y : ℤ) :
    A*X*Y-B*X-C*Y+D+(B*X-D)=(A*X-C)*Y := by ring

theorem integral_gap (x : ℤ) (h : |(x:ℝ)| < 1) : x=0 := by
  have hh : |x| < 1 := by exact_mod_cast h
  rw [abs_lt] at hh
  omega

#print axioms affine_minor
#print axioms fork_shape
#print axioms scale_bound
#print axioms tail_rewrite
#print axioms integral_gap
end ForkPowers1052
