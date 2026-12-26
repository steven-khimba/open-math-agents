import Mathlib.Tactic
namespace OrderGap1052

theorem overlap (q d D : ℕ) (h : d ∣ q-1) (hq : 1 ≤ q)
    (hp : D ∣ q+1) : Nat.gcd d D ∣ 2 := by
  have a := dvd_trans (Nat.gcd_dvd_left d D) h
  have b := dvd_trans (Nat.gcd_dvd_right d D) hp
  have c := Nat.dvd_sub b a
  rwa [show q+1-(q-1)=2 by omega] at c

theorem spacing (p q d D : ℕ) (h : p < q) (hd : d ∣ q-p)
    (hD : D ∣ q-p) (hg : Nat.gcd d D ≤ 2) :
    d * D ≤ 2*(q-p) := by
  have a := Nat.le_of_dvd (by omega : 0 < q-p) (Nat.lcm_dvd hd hD)
  rw [← Nat.gcd_mul_lcm]
  exact Nat.mul_le_mul hg a

theorem gap (L A x y loss rem : ℝ)
    (h1 : A+x+rem ≤ L+loss) (h2 : A+y ≤ L+loss) :
    A+(x+y+rem)/2 ≤ L+loss := by linarith

#print axioms overlap
#print axioms spacing
#print axioms gap
end OrderGap1052
