import Mathlib.Tactic
namespace SeedBoxes1052

theorem det (g u v a b c x y z : ℤ)
    (h₁ : g ∣ u*a+v*x-1) (h₂ : g ∣ u*b+v*y-1) (h₃ : g ∣ u*c+v*z-1) :
    g ∣ (b-a)*(z-y)-(c-b)*(y-x) := by
  obtain ⟨i,hi⟩ := h₁
  obtain ⟨j,hj⟩ := h₂
  obtain ⟨k,hk⟩ := h₃
  refine ⟨(c*y-b*z)*i+(a*z-c*x)*j+(b*x-a*y)*k,?_⟩
  linear_combination (c*y-b*z)*hi +(a*z-c*x)*hj +(b*x-a*y)*hk

theorem exact (g t : ℤ) (h : g ∣ t) (ha : -g < t) (hb : t < g) : t = 0 := by
  obtain ⟨k,hk⟩ := h
  rcases lt_trichotomy k 0 with l|l|l
  · nlinarith [show k ≤ -1 by omega]
  · simp [l] at hk; exact hk
  · nlinarith [show 1 ≤ k by omega]

theorem low_bit (i j : ℕ) (u v : ℤ) (hu : Odd u) (hv : Odd v)
    (he : 2^i*u = 2^j*v) : i = j := by
  have aux : ∀ (a b : ℕ) (x y : ℤ), Odd x → 2^a*x = 2^b*y → a ≥ b := by
    intro a b x y hx eq
    by_contra! h
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (show a+1 ≤ b by omega)
    rw [hk,pow_add,pow_succ,mul_assoc,mul_assoc] at eq
    have e := mul_left_cancel₀ (by positivity : (2:ℤ)^a ≠ 0) eq
    obtain ⟨m,hm⟩ := hx
    rw [hm] at e
    omega
  exact le_antisymm (aux j i v u hv he.symm) (aux i j u v hu he)

theorem proportional (g u v a x b y : ℤ)
    (ha : g ∣ u*a+v*x-1) (hb : g ∣ u*b+v*y-1) (he : a*y=b*x) :
    g ∣ b-a := by
  obtain ⟨i,hi⟩ := ha
  obtain ⟨j,hj⟩ := hb
  refine ⟨a*j-b*i,?_⟩
  linear_combination a*hj-b*hi-v*he

#print axioms det
#print axioms exact
#print axioms low_bit
#print axioms proportional
end SeedBoxes1052
