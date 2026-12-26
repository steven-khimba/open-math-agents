import Mathlib.Tactic
namespace FiveDispersion1052

-- A common odd prime power dividing both squares plus one divides
-- one of their sum and difference when the prime is 5.
theorem collision (q r m : ℕ) (hq : 5^m ∣ q^2+1)
    (hr : 5^m ∣ r^2+1) (lt : q < r) : 5^m ≤ 2*r := by
  by_cases hm : m = 0
  · subst m
    simp only [pow_zero]
    omega
  have hp : Nat.Prime 5 := by norm_num
  have hn : ¬5 ∣ q := by
    intro hd
    have hc : 5 ∣ q^2+1 := dvd_trans (dvd_pow_self 5 hm) hq
    have he : 5 ∣ q^2 := dvd_pow hd (by decide : 2 ≠ 0)
    have : 5 ∣ 1 := (Nat.dvd_add_right he).mp hc
    norm_num at this
  have prod : 5^m ∣ (r+q)*(r-q) := by
    have h := Nat.dvd_sub hr hq
    have hx : (r+q)*(r-q) = r^2+1-(q^2+1) := by
      rw [← Nat.sq_sub_sq]
      omega
    rwa [hx]
  by_cases hd : 5 ∣ r+q
  · have hn' : ¬5 ∣ r-q := by
      intro hk
      have h := Nat.dvd_sub hd hk
      rw [show r+q-(r-q)=2*q by omega] at h
      rcases hp.dvd_mul.mp h with h|h
      · norm_num at h
      · exact hn h
    have h := (hp.coprime_iff_not_dvd.mpr hn').pow_left m
    have le := Nat.le_of_dvd (show 0<r+q by omega) (h.dvd_of_dvd_mul_right prod)
    omega
  · have h := (hp.coprime_iff_not_dvd.mpr hd).pow_left m
    have le := Nat.le_of_dvd (show 0<r-q by omega) (h.dvd_of_dvd_mul_left prod)
    omega

-- Sum the consecutive bounds with the first site charged to its successor.
theorem chain (first last total cost : ℝ)
    (h : 2*(total-last) ≤ total-first+cost)
    :
    first+total ≤ 2*last+cost := by linarith

#print axioms collision
#print axioms chain
end FiveDispersion1052
