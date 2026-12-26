import Mathlib.Tactic
namespace SpineMatching1052

theorem affine_step {x y a p q : ℚ} (h : x = a*y-1) :
    p*x-q = (p*a)*y-(q+p) := by rw [h]; ring

theorem normalise {x a b : ℚ} (hx : 0 < x) (hb : 0 ≤ b)
    (hy : 0 < a*x-b) : 1/x ≤ a/(a*x-b) := by
  apply (div_le_div_iff₀ hx hy).2
  linarith

theorem square_bound {ι : Type} (s : Finset ι) (f : ι → ℚ)
    (i : ι) (hi : i ∈ s) (x : ℚ) (hx : 0 < x) (hf : 1/x ≤ f i) :
    (1/x)^2 ≤ ∑ j ∈ s, (f j)^2 := by
  have hn : 0 ≤ 1/x := by positivity
  exact le_trans (pow_le_pow_left₀ hn hf 2)
    (Finset.single_le_sum (f := fun j => (f j)^2) (fun j _ => sq_nonneg _) hi)

theorem local_contact {z n d e γ : ℝ} (h : z+n-d ≤ e)
    (he : e < γ) (hz : 0 ≤ z) (hn : d ≤ n) :
    z < γ ∧ n-d < γ := by constructor <;> linarith

theorem second_rate {a t M : ℝ} (ha : -2*a ≤ -t+2*M)
    (ht : 2*a+2*M < t) : False := by linarith

theorem change_basis {r p q x y : ℚ} (hp : p ≠ 0) (hq : q ≠ 0)
    (hx : x = p*y/q) (hr : r = y*q/q) : x*q/p = r := by
  rw [hr,hx]
  field_simp

#print axioms affine_step
#print axioms normalise
#print axioms square_bound
#print axioms local_contact
#print axioms second_rate
#print axioms change_basis
end SpineMatching1052
