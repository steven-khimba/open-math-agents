import Mathlib.Tactic
namespace VojtaTwoSteps1052

-- The two log differentials differ by a factor 1/(u+1).
theorem form_ratio {u du : ℚ} (hu : u ≠ 0) (hs : u+1 ≠ 0) :
    du / u - du / (u+1) = (du / u) / (u+1) := by
  field_simp
  ring

theorem affine_join (x a c b d : ℚ) (ha : a ≠ 0) :
    b * (a * (x+c) + d) = (b*a) * (x + (c+d/a)) := by
  field_simp
  ring

theorem affine_step {x v a c i d : ℚ} (ha : a ≠ 0) (hi : i ≠ 0)
    (hd : d ≠ 0) (he : v+1 = a*(x+c)) :
    i*(v+1)/d + 1 = i*a/d * (x + (c + d/(i*a))) := by
  rw [he]
  field_simp
  ring

-- Clearing denominators on the one edge that has an unrestricted cofactor.
theorem child_dvd {m i a b s t d : ℕ} (h : m*(d*b*t) = i*a*s) :
    m ∣ i*a*s := ⟨d*b*t, h.symm⟩

-- A congruence at the child shift survives specialisation of monomials.
theorem shift_specialise {a b d : ℤ} (h : d ∣ a+b) (n : ℕ) :
    d ∣ a^n - (-b)^n := by
  apply dvd_trans _ (sub_dvd_pow_sub_pow a (-b) n)
  simpa only [sub_neg_eq_add] using h

theorem discrepancy {h n e c δ : ℝ} (hn : n ≤ h+δ)
    (hv : h+e ≤ n+δ) (he : c ≤ e+δ) : c ≤ 3*δ := by linarith

#print axioms form_ratio
#print axioms affine_join
#print axioms affine_step
#print axioms child_dvd
#print axioms shift_specialise
#print axioms discrepancy
end VojtaTwoSteps1052
