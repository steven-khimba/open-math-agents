import Mathlib
namespace Uniform1052

theorem leaf_deficit {u v b x y z : ℕ} (hu : 2 ≤ u) (hv : u ≤ v) (hb : 2 ≤ b)
    (hx : x < u) (hy : y < v) (hz : z ≤ b*x*y+1) :
    z + 1 + b*v ≤ b*u*v := by
  have h : x*y ≤ (u-1)*(v-1) := Nat.mul_le_mul (by omega) (by omega)
  have he : (u-1)*(v-1)+v+1 ≤ u*v := by
    generalize hi : u-1=i
    generalize hj : v-1=j
    have hui : u=i+1 := by omega
    have hvj : v=j+1 := by omega
    rw [hui,hvj]
    have : 1 ≤ i := by omega
    nlinarith
  have H := Nat.mul_le_mul_left b (show x*y+v+1 ≤ u*v by omega)
  simp only [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc] at H
  omega

theorem propagate {w x b d : ℕ} (hb : 2 ≤ b) (h : x+1+d ≤ w)
    {z : ℕ} (hz : z ≤ b*x+1) : z+1+b*d ≤ b*w := by
  have H := Nat.mul_le_mul_left b h
  simp only [Nat.mul_add, Nat.mul_one] at H
  omega

#print axioms leaf_deficit
#print axioms propagate
end Uniform1052
