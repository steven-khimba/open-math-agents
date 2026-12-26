import Mathlib.Tactic
namespace Routing1052

-- The odd part of the exponent does not change the root -1.
theorem transfer {R : Type*} [CommRing R] (x : R) (k m : ℕ)
    (h : x^k = -1) : x^(k*(2*m+1)) = -1 := by
  rw [pow_mul, h, pow_add, pow_mul]
  simp

-- The multiplicative order has one more factor of two.
theorem order_step (d k e : ℕ) (hk : k ∣ e)
    (hd : d ∣ 2*e) (hn : ¬d ∣ e) (hp : ∃ s : ℕ, k = 2^s) :
    2*k ∣ d := by
  obtain ⟨s, rfl⟩ := hp
  obtain ⟨u, hu⟩ := hd
  have odd_u : ¬2 ∣ u := by
    rintro ⟨v,rfl⟩
    exact hn ⟨v, by nlinarith⟩
  have hh : 2^(s+1) ∣ d*u := by
    rw [← hu, pow_succ, mul_comm (2^s)]
    exact mul_dvd_mul_left 2 hk
  rw [mul_comm 2, ← pow_succ]
  exact ((Nat.prime_two.coprime_iff_not_dvd.mpr odd_u).pow_left (s+1)).dvd_of_dvd_mul_right hh

theorem three_sets (s h g b t loss : ℝ)
    (hin : s - loss ≤ h) (hout : h - b ≤ g)
    (hsize : s + h + g ≤ t) :
    3*s ≤ t + 2*loss + b := by linarith
#print axioms transfer
#print axioms order_step
#print axioms three_sets
end Routing1052
