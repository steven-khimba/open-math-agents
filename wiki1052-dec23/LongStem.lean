import Mathlib.Tactic
namespace LongStem1052

-- The first omitted weight cannot be supplied by a later first leaf.
theorem missing (q err s b : ℝ) (herr : err < q/6)
    (hs : 3*q/2 ≤ s) (h : s ≤ b + err) : 4*q/3 < b := by linarith

theorem unit_step (x : ℤ) (e : ℕ) :
    2 * (2^e * (x-1) + 1) - 1 = 2^(e+1) * (x-1) + 1 := by
  ring

theorem second_step (z : ℤ) (e : ℕ) :
    2 * (2^e * (z-2) + 1) - 1 = 2^(e+1) * (z-2) + 1 := by
  ring

theorem collision {p : ℕ} [Fact p.Prime] (x : ZMod p) (hx : x ≠ 1)
    (hpow : ∀ u : ZMod p, u ≠ 0 → ∃ j : ℕ, 1 ≤ j ∧ j ≤ p-1 ∧ (2 : ZMod p)^j = u) :
    ∃ j : ℕ, 1 ≤ j ∧ j ≤ p-1 ∧ (2 : ZMod p)^j * (x-1) + 1 = 0 := by
  have hn := sub_ne_zero.mpr hx
  obtain ⟨j,hj,hp,h⟩ := hpow (-(x-1)⁻¹) (by simp [hn])
  refine ⟨j,hj,hp,?_⟩
  rw [h, neg_mul, inv_mul_cancel₀ hn, neg_add_cancel]

theorem parity_power (T d E : ℕ) (r : ℕ) (ht : 0 < T)
    (hd : d^(r+1) ≤ T) (he : T ≤ E*d) : T^r ≤ E^(r+1) := by
  apply Nat.le_of_mul_le_mul_right _ ht
  rw [← pow_succ]
  calc
    T^(r+1) ≤ (E*d)^(r+1) := Nat.pow_le_pow_left he _
    _ = E^(r+1) * d^(r+1) := by rw [mul_pow]
    _ ≤ E^(r+1) * T := Nat.mul_le_mul_left _ hd

#print axioms missing
#print axioms unit_step
#print axioms second_step
#print axioms collision
#print axioms parity_power
end LongStem1052
