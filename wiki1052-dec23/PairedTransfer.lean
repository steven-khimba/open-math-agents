import Mathlib.Tactic
namespace PairedTransfer1052

theorem lower_composition (a b c d m q : ℤ) :
    c*m*q*a + (c*(m*q*b+1)+d)+1 =
      (c*m*(a+b))*q + (c+d+1) := by ring

theorem quotient_identity {q u f i j a b c d e : ℤ}
    (h : u*(d*q+e)^2 = i^2*f*(j*(a*q-b)+c)) :
    (f*a*i^2*j-u*d^2*q-2*u*d*e)*q = f*i^2*(b*j-c)+u*e^2 := by
  linear_combination -h

theorem small_divisor {q u f i j a d e : ℤ}
    (hg : i ∣ d*q+e) :
    i ∣ (f*a*i^2*j-u*d^2*q)-u*d*e := by
  obtain ⟨k,hk⟩ := hg
  refine ⟨f*a*i*j-u*d*k, ?_⟩
  linear_combination -u*d*hk

theorem elimination {q a b f d e m : ℤ}
    (h₁ : m ∣ q*(f-d)-e) (h₂ : m ∣ a*q-b) :
    m ∣ b*f-(b*d+a*e) := by
  have hd := dvd_sub (dvd_mul_of_dvd_right h₁ a) (dvd_mul_of_dvd_right h₂ (f-d))
  have he : a*(q*(f-d)-e)-(f-d)*(a*q-b)=b*f-(b*d+a*e) := by ring
  rw [he] at hd
  exact hd

theorem term_positive {u d e N : ℤ} (hu : 0 < u) (hd : 0 < d)
    (he : 0 < e) (hN : 2*u*d*e < N) : 0 < N-u*d*e := by
  have h : 0 < u*d*e := by positivity
  linarith

#print axioms lower_composition
#print axioms quotient_identity
#print axioms small_divisor
#print axioms elimination
#print axioms term_positive
end PairedTransfer1052
