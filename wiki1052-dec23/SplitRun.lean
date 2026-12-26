import Mathlib.Tactic
namespace SplitRun1052

theorem two_cuts {q p h e : ℝ} (low : h + p ≤ q + e)
    (first : q ≤ 3/2*p + e) (second : q ≤ 3/2*h + e) :
    h+p ≤ 8*e ∧ q ≤ 7*e := by constructor <;> linarith

theorem split_identities (p u b c v t : ℤ) :
    let q := u*(1 + t*(b*p-c-1))-v
    let r := u-v
    q = u*t*(b*p-c-1) + r ∧ q+(u*t*(c+1)-r) = u*b*t*p := by
  dsimp
  constructor <;> ring

theorem fixed_merge {a b d : ℚ} (fix : a-b=d) (hd : d≠0)
    (x u v : ℚ) :
    1+v*((a*(1+u*(x-1))-b)/d-1) = 1+(a/d)*(u*v)*(x-1) := by
  field_simp
  rw [← fix]
  ring

theorem modulus_transfer {A D z y : ℤ} (q : ℤ)
    (hc : D*(y-1)=A*(z-1)) (hy : q ∣ y-1) :
    q ∣ A*(z-1) := by
  rw [← hc]
  exact dvd_mul_of_dvd_right hy D

theorem fork_negative (f g h : ℝ) (hf : 1 ≤ f) (hg : 1 ≤ g)
    (hh : 0 ≤ h) : 1-f-g-h+1 ≤ 0 := by linarith

theorem selected_valuation (n v s : ℕ) (h : n=v+s) :
    2^n = (2:ℕ)^v*2^s := by rw [h,pow_add]

theorem secondary_exponent :
    (34234:ℚ)/36937 > 92682/100000 := by norm_num

theorem three_copies {h p x e : ℝ} (hh : 3*p ≤ h)
    (h1 : (9/10)*h ≤ p+x+e) (h2 : (9/10)*h ≤ p+(h-x)+e) :
    h ≤ 15*e := by linarith

theorem recurrence {z z' y f c : ℝ} (hc : 1 ≤ c) (hy : 0 ≤ y)
    (hf : 1 ≤ f)
    (bound : z' ≤ z+c*(y+f*z)) :
    z'+y ≤ (1+c*f)*(z+y) := by
  have : 0 ≤ c*(f-1)*y := by
    have hc' : 0 ≤ c := by linarith
    have hf' : 0 ≤ f-1 := by linarith
    positivity
  linarith

#print axioms two_cuts
#print axioms split_identities
#print axioms fixed_merge
#print axioms modulus_transfer
#print axioms fork_negative
#print axioms selected_valuation
#print axioms secondary_exponent
#print axioms three_copies
#print axioms recurrence
end SplitRun1052
