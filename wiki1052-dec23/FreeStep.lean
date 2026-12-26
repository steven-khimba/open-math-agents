import Mathlib.Tactic
namespace FreeStep1052

theorem bracket {A B h c K x y z : ℝ} (hc : 0 < c) (hk : 0 ≤ K)
    (ha : A ≤ K*x) (hb : B ≤ K*y) (hh : c*h ≤ A)
    (hz : (1+1/c)*x+y ≤ z) : A+B+h ≤ K*z := by
  have hh' : h ≤ (1/c)*A := by
    rw [one_div, inv_mul_eq_div]
    exact (le_div_iff₀ hc).mpr (by rwa [mul_comm])
  calc
    _ ≤ (1+1/c)*A+B := by linarith
    _ ≤ (1+1/c)*(K*x)+K*y := add_le_add (mul_le_mul_of_nonneg_left ha (by positivity)) hb
    _ = K*((1+1/c)*x+y) := by ring
    _ ≤ K*z := mul_le_mul_of_nonneg_left hz hk

theorem substituted_gap (z Q A B : ℕ) (hz : 1 < z)
    (h : Q ∣ z-1) (hs : z+B=A) : Q < A := by
  have hle : Q ≤ z-1 := Nat.le_of_dvd (by omega) h
  omega

theorem three_terms (P z U v F G t h : ℕ)
    (hz : z+G = F*2^t+1) (hp : P+v = U*(2^h*(z-1)+1))
    (hpos : 1 ≤ z) (hu : v ≤ U) :
    P + (U*G)*2^h = (U*F)*2^(t+h)+(U-v) := by
  have h1 : z-1+G=F*2^t := by omega
  have h2 : (P+v)+(U*G)*2^h = (U*F)*2^(t+h)+U := by
    rw [hp, pow_add]
    calc
      _ = U*(2^h*(z-1+G)+1) := by ring
      _ = _ := by rw [h1]; ring
  omega

theorem degree_gap (N m g : ℕ) (hm : m ∣ N)
    (hg : g=m ∨ g=2*m) (hlt : g < N) : 3*g ≤ 2*N := by
  obtain ⟨k,hk⟩ := hm
  by_cases h : k ≥ 3
  · have hb : 3*m ≤ N := by nlinarith
    omega
  · have h2 : k ≤ 2 := by omega
    interval_cases k <;> omega

theorem double_gap (N m : ℕ) (h : 3*m ≤ N) : m ≤ N-2*m := by omega

theorem trade :
    let r : ℚ := 100000/51381
    let eta : ℚ := 1/20000
    let x := 1/(6*r*(2/3+eta/2))
    1/2+x*(r*(1+eta/2)-1) = 2/3+x*(r/3-1) ∧
    1/3+x*(1-r/3) > 37845/100000 := by norm_num

theorem tree_trade :
    let r : ℚ := 100000/36937
    let eta : ℚ := 1/20000
    let x := 1/(6*r*(2/3+eta/2))
    1/2+x*(r*(1+eta/2)-1) = 2/3+x*(r/3-1) ∧
    1/3+x*(1-r/3) > 34234/100000 := by norm_num

#print axioms bracket
#print axioms substituted_gap
#print axioms three_terms
#print axioms degree_gap
#print axioms double_gap
#print axioms tree_trade
#print axioms trade
end FreeStep1052
