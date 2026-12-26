import Mathlib.Tactic
namespace ForkRigidity1052

theorem unit_children (o x y : ℤ) (ho : 2 ≤ o) (hx : 1 ≤ |x|)
    (hy : 1 ≤ |y|) (h : |o*x*y-1| = 1) :
    o = 2 ∧ |x| = 1 ∧ |y| = 1 ∧ x*y = 1 := by
  have he : |o*x*y| ≤ 2 := by
    rw [abs_le]; have := abs_le.mp h.le; omega
  rw [abs_mul, abs_mul, abs_of_pos (by omega : 0 < o)] at he
  have hb : o ≤ o*|x| := by nlinarith
  have hc : o*|x| ≤ o*|x| * |y| := by nlinarith
  have hd : o = 2 := by omega
  subst o
  have he' : |x| = 1 := by omega
  rw [he'] at he
  have hf : |y| = 1 := by omega
  have hg : |x*y| = 1 := by rw [abs_mul, he', hf]; norm_num
  rw [mul_assoc] at h
  have ha := abs_le.mp h.le
  rcases abs_choice (x*y) with g | g <;> exact ⟨rfl, he', hf, by omega⟩

theorem collapse (b m : ℤ) (hb : |b-1| < m) (hm : m ∣ b-1) : b = 1 := by
  by_contra h
  have h0 : 0 < |b-1| := abs_pos.mpr (by omega)
  have hd : m ∣ |b-1| := by
    rcases abs_choice (b-1) with g | g <;> rw [g] <;> first | exact hm | exact dvd_neg.mpr hm
  have := Int.le_of_dvd h0 hd
  omega

theorem trunk (q r t : ℤ) :
    2*(1+t*(q*r-1))-1 = 1+(2*t)*(q*r-1) := by ring

#print axioms unit_children
#print axioms collapse
#print axioms trunk
end ForkRigidity1052
