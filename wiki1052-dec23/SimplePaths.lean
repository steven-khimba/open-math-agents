import Mathlib.Tactic
namespace SimplePaths1052
theorem remove_odd (k : ℕ) (s t : ℤ) (hs : s%2=1)
    (h : (2:ℤ)^k ∣ s*t) : (2:ℤ)^k ∣ t := by
  induction k generalizing t with
  | zero => simp
  | succ k ih =>
    rw [pow_succ'] at h ⊢
    have d : 2 ∣ s*t := dvd_trans (dvd_mul_right _ _) h
    have dt : 2 ∣ t := by
      have hh := Int.emod_eq_zero_of_dvd d
      rw [Int.mul_emod, hs, one_mul, Int.emod_emod] at hh
      omega
    obtain ⟨r, hr⟩ := dt
    rw [hr, show s*(2*r)=2*(s*r) by ring] at h
    rw [hr]
    exact mul_dvd_mul_left _ (ih r ((mul_dvd_mul_iff_left (by decide : (2:ℤ) ≠ 0)).mp h))

theorem square_split (x y : ℤ) (k : ℕ)
    (hx : x%2=1) (hy : y%2=1)
    (h : 2*2^k ∣ (y+x)*(y-x)) :
    2^k ∣ y-x ∨ 2^k ∣ y+x := by
  obtain ⟨r, hr⟩ : ∃ r : ℤ, y-x=2*r := ⟨(y-x)/2, by omega⟩
  obtain ⟨s, hs⟩ : ∃ s : ℤ, y+x=2*s := ⟨(y+x)/2, by omega⟩
  by_cases ho : s%2=1
  · rw [hs,mul_assoc] at h
    exact Or.inl (remove_odd k s _ ho
      ((mul_dvd_mul_iff_left (by decide : (2:ℤ) ≠ 0)).mp h))
  · rw [mul_comm (y+x),hr,mul_assoc] at h
    exact Or.inr (remove_odd k r _ (by omega)
      ((mul_dvd_mul_iff_left (by decide : (2:ℤ) ≠ 0)).mp h))

#print axioms square_split

theorem square_gap (x y m : ℤ) (hx : 0 < x) (hxy : x < y)
    (small : x+y < m) (h : m ∣ y-x ∨ m ∣ y+x) : False := by
  rcases h with h | h
  · have := Int.le_of_dvd (show 0 < y-x by omega) h
    omega
  · have := Int.le_of_dvd (show 0 < y+x by omega) h
    omega

theorem square_product (x y E m : ℤ)
    (h : m ∣ x^2+E) (k : m ∣ y^2+E) : m ∣ (y+x)*(y-x) := by
  rw [← sq_sub_sq, show y^2-x^2 = (y^2+E)-(x^2+E) by ring]
  exact dvd_sub k h

theorem suffix (A E o : ℤ) (ho : 2 ≤ o)
    (he : 1 ≤ E) (hb : E ≤ 2*A-1) :
    1 ≤ o*E+1 ∧ o*E+1 ≤ 2*(o*A)-1 := by
  constructor <;> nlinarith

#print axioms square_gap
#print axioms square_product
#print axioms suffix
end SimplePaths1052
