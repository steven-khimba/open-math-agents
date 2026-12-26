import Mathlib.Tactic
namespace ReturnResidues1052

theorem pole_sum {a denominator q ε error : ℝ} (hh : ε*a ≤ denominator)
    (he : error < ε*a) (hs : denominator ≤ q+error) :
    0 < q := by linarith

theorem second_pole {vA vu vf vd : ℤ} (ha : vA = -1)
    (hu : vu = 0) (hf : 1 ≤ vf) (hd : vd = vu+vA-vf) :
    vd ≤ -2 := by omega

theorem local_cost {h δ q e : ℝ} (hs : h ≤ δ+e)
    (ht : δ+q ≤ h+e) : q ≤ 2*e := by linarith

theorem pole_conflict {L z e : ℝ} (hl : e < L) (hp : 2*L ≤ z)
    (hs : z ≤ L+e) : False := by linarith

theorem product_units {d a b u v : ℤ}
    (h : d ∣ a-u) (g : d ∣ b-v) : d ∣ a*b-u*v := by
  have he : a*b-u*v = b*(a-u)+u*(b-v) := by ring
  rw [he]
  exact dvd_add (dvd_mul_of_dvd_right h b) (dvd_mul_of_dvd_right g u)

#print axioms pole_sum
#print axioms second_pole
#print axioms local_cost
#print axioms pole_conflict
#print axioms product_units
end ReturnResidues1052
