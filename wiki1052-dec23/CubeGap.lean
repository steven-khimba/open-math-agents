import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CubeGap1052

theorem cube (z : ℤ) :
    z^3 + 1 = (z+1)*(z^2-z+1) := by ring

theorem residue (p z R M J y B D : ℤ)
    (up : p^4+R=M*z^2)
    (down : z^2-z+1=J*y)
    (chain : y+D=B*p^3) :
    p^3*(p-M*J*B) = M*z-M-R-M*J*D := by
  linear_combination up + M*down + M*J*chain

theorem impossible (p z R M J y B D : ℤ)
    (up : p^4+R=M*z^2)
    (down : z^2-z+1=J*y)
    (chain : y+D=B*p^3)
    (pos : 0 < M*z-M-R-M*J*D)
    (small : M*z-M-R-M*J*D < p^3) : False := by
  have eq := residue p z R M J y B D up down chain
  have hp : 0 < p^3 := by linarith
  have hk : 0 < p-M*J*B := by
    by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos hp.le h]
  have hk' : 1 ≤ p-M*J*B := by omega
  linarith [mul_le_mul_of_nonneg_left hk' hp.le]

theorem exact_obstruction (p z R M J y B D : ℤ)
    (hp : 3 ≤ p) (hz : 3 ≤ z)
    (hr : 0 < R) (hrm : R < M) (hj : 0 < J)
    (hd : 0 < D) (hdb : D < B)
    (up : p^4+R=M*z^2)
    (down : z^2-z+1=J*y)
    (chain : y+D=B*p^3) : False := by
  have hm : 1 ≤ M := by omega
  have hb : 1 ≤ B := by omega
  have hp2 : 9 ≤ p^2 := by nlinarith
  have hzp : z ≤ p^2 := by
    by_contra! h
    have hh : p^2+1 ≤ z := by omega
    nlinarith [mul_nonneg (sub_nonneg.mpr hm) (show 0 ≤ z^2-1 by nlinarith),
      mul_nonneg (show 0 ≤ z-(p^2+1) by omega) (show 0 ≤ z+(p^2+1) by omega)]
  have hbig : 2*z < p^3-1 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sq_nonneg p)]
  have hy : 2*z*B < y := by nlinarith [mul_lt_mul_of_pos_right hbig (show 0 < B by omega)]
  have hweight : 2*(J*B) < z := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ z by omega)
    nlinarith [mul_lt_mul_of_pos_left hy hj]
  have hcost : J*D ≤ z-2 := by
    have h := mul_lt_mul_of_pos_left hdb hj
    omega
  have pos : 0 < M*z-M-R-M*J*D := by
    nlinarith [mul_le_mul_of_nonneg_left hcost (show 0 ≤ M by omega)]
  have eq := residue p z R M J y B D up down chain
  have hk : M*J*B < p := by
    by_contra! h
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ p^3 by omega)
      (sub_nonpos.mpr h)]
  have hmp : M < p := by
    have hh : 1 ≤ J*B := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left hh (show 0 ≤ M by omega)]
  apply impossible p z R M J y B D up down chain pos
  nlinarith [mul_lt_mul_of_pos_right hmp (show 0 < z by omega),
    mul_le_mul_of_nonneg_left hzp (show 0 ≤ p by omega),
    mul_nonneg (show 0 ≤ M*J by nlinarith) (show 0 ≤ D by omega)]

#print axioms exact_obstruction
#print axioms cube
#print axioms residue
#print axioms impossible
end CubeGap1052
