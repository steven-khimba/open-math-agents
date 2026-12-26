import Mathlib.Tactic
namespace ThirdReturn1052

theorem ledger (g a f v z c b m u t w : ℝ)
    (h : g = 3*a+f+v+z+1-c-b+m) (hr : m+u=t+w) :
    g = 3*a+t+w+v+z+f+1-c-b-u := by linarith

theorem residue {K : Type*} [Field K] (x y : K) (m d : ℕ) (j : ℤ)
    (hx : x = 1) (hy : y^d = -1) :
    (x^m * y^j)^(2*d) - 1 = 0 := by
  have hh : y^(2*d) = 1 := by rw [Nat.mul_comm, pow_mul, hy]; norm_num
  rw [hx, one_pow, one_mul, ← zpow_natCast, ← zpow_mul, mul_comm j,
      zpow_mul, zpow_natCast, hh, one_zpow, sub_self]

theorem spread (a t s c δ err : ℝ) (total : t+s+c=a+1)
    (gap : 3*a+t+δ*a ≤ 4*a+err) (small : c+err ≤ δ*a/2) :
    δ*a/2 ≤ s := by linarith

#print axioms ledger
#print axioms residue
#print axioms spread
end ThirdReturn1052
