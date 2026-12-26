import Mathlib.Tactic
namespace TwoFreeTree1052

theorem join_expansion (U v A B c d x y : ℤ) :
    U*(A*x-c)*(B*y-d)-v-1 =
    U*A*B*x*y-U*A*d*x-U*B*c*y+(U*c*d-v-1) := by ring

theorem join_remainder {U v c d : ℕ} (hu : v < U) (hc : 0 < c) (hd : 0 < d) :
    v+1 ≤ U*c*d ∧ (U*c*d=v+1 → c=1 ∧ d=1 ∧ v+1=U) := by
  have h1 : U ≤ U*c := Nat.le_mul_of_pos_right U hc
  have h2 : U*c ≤ U*c*d := Nat.le_mul_of_pos_right (U*c) hd
  refine ⟨by omega, ?_⟩
  intro eq
  have hc' : c = 1 := by
    by_contra h
    have hh : 2 ≤ c := by omega
    nlinarith
  subst c
  simp at eq h1 h2
  have hd' : d = 1 := by
    by_contra h
    have hh : 2 ≤ d := by omega
    nlinarith
  exact ⟨rfl, hd', by omega⟩

theorem successive_expansion (A B C D E x y : ℤ) :
    A*((B*x-C)*y-D)-E-1 =
    A*B*x*y-A*C*y-(A*D+E+1) := by ring

theorem two_negative {a b : ℝ} (ha : 1 ≤ a) (hb : 1 ≤ b) :
    ¬ 0 < 1-a-b+1 := by linarith

theorem fork_indices (i j k : ℕ) (h : 0 < k) :
    (k+i)+(k+j) ≠ i+j+k := by omega

theorem small_product (u v : ℕ) (hu : 2 ≤ u) (hv : 2 ≤ v)
    (h : u*v ≤ 5) : u=2 ∧ v=2 := by
  have ha : 2*u ≤ 5 := by nlinarith
  have hb : 2*v ≤ 5 := by nlinarith
  omega

theorem separated_indices (u v a b r : ℕ) (ha : a < r) (hb : b < r)
    (he : u*r+a=v*r+b) : u=v ∧ a=b := by
  have huv : u=v := by
    rcases lt_trichotomy u v with h|h|h
    · have h1 : (u+1)*r ≤ v*r := Nat.mul_le_mul_right r h
      rw [add_mul, one_mul] at h1
      omega
    · exact h
    · have h1 : (v+1)*r ≤ u*r := Nat.mul_le_mul_right r h
      rw [add_mul, one_mul] at h1
      omega
  subst v
  exact ⟨rfl, by omega⟩

theorem terminal_count (m a h : ℕ)
    (hhi : h*(2*(a+1)) ≤ (a+1)*m) :
    m ≤ 2*(m-h) := by
  have ha : 0 < a+1 := by omega
  have hh : h*2 ≤ m := by
    apply le_of_mul_le_mul_right _ ha
    nlinarith
  omega

theorem power_gap (b : ℝ) (hb : 2 ≤ b) (g r : ℝ)
    (hg : 1/(b-1) ≤ g) (hr : 1-1/(2*b) ≤ r+1-g) :
    1/(2*b) ≤ r := by
  have hi : 1/b ≤ 1/(b-1) := one_div_le_one_div_of_le (by linarith) (by linarith)
  have he : 1/b=2*(1/(2*b)) := by
    have : 0 < b := by linarith
    field_simp
  linarith

theorem exponents :
    let beta : ℚ := 36937/100000
    let eta : ℚ := 1/20000
    let q := (2+eta)/(4*beta)
    1 < q ∧ (3/4+q*(18468/100000)) < 1 ∧ 3/4+(24999/100000) < (1:ℚ) := by
  norm_num

#print axioms join_expansion
#print axioms join_remainder
#print axioms successive_expansion
#print axioms two_negative
#print axioms fork_indices
#print axioms small_product
#print axioms separated_indices
#print axioms terminal_count
#print axioms power_gap
#print axioms exponents
end TwoFreeTree1052
