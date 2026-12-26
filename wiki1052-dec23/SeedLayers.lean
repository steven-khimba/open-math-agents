import Mathlib.Tactic
namespace SeedLayers1052

theorem kept {s₀ s₁ f m k e : ℕ} (hm : m+f ≤ 2*s₁+2*e)
    (hf : f ≤ s₁+e) (hk : k ≤ s₀+2*f+e) :
    k+m ≤ 3*(s₀+s₁)+4*e := by omega

theorem layers {α β : Type*} (D : Finset α) (P : Finset β)
    (order : β → α) (h : ∀ d ∈ D, ∃ p ∈ P, order p = d) :
    D.card ≤ P.card := by
  classical
  have hs : D ⊆ P.image order := by
    intro d hd
    exact Finset.mem_image.mpr (h d hd)
  exact (Finset.card_le_card hs).trans Finset.card_image_le

theorem lift {a d D E : ℕ} (h : d ∣ a)
    (hE : E ≤ (a/d)*D) : d*E ≤ a*D := by
  calc d*E ≤ d*((a/d)*D) := Nat.mul_le_mul_left d hE
       _ = a*D := by rw [← mul_assoc, Nat.mul_div_cancel' h]

theorem spacing {G : Type*} [Group G] (u : G) (t j g : ℕ)
    (h : u^(t+g) = u^(t+j+g)) : orderOf u ∣ j := by
  rw [show t+j+g=t+g+j by omega, pow_add u (t+g) j] at h
  exact orderOf_dvd_of_pow_eq_one (mul_left_cancel (a := u^(t+g))
    (h.symm.trans (mul_one _).symm))

#print axioms kept
#print axioms layers
#print axioms lift
#print axioms spacing
end SeedLayers1052
