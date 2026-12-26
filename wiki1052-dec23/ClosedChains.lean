import Mathlib.Tactic
namespace ClosedChains1052

-- In a binary sum below one, the next weight is at most the
-- remaining deficit after it has been added.
theorem dyadic_gap (S q : ℕ) (h : S+1 < q) : 1 ≤ q-(S+1) := by omega

theorem half_gap {u v w : ℝ} (h : u = v+w) (hw : w ≤ v) :
    u ≤ 2*v := by linarith

theorem digit_bound (n : ℕ) (r : ℕ → ℝ) (hr : r 0 = 1)
    (h : ∀ i < n, r i ≤ 2 * r (i+1)) :
    1 ≤ 2^n * r n := by
  induction n with
  | zero => simp [hr]
  | succ n ih =>
    have prev := ih (fun i hi => h i (by omega))
    have step := mul_le_mul_of_nonneg_left (h n (by omega))
      (show (0:ℝ) ≤ 2^n by positivity)
    rw [pow_succ]
    linarith

theorem path_count {rows leaves longest g R : ℕ}
    (h : g ≤ rows+3) (hleaves : leaves ≤ R)
    (hrows : rows ≤ leaves * longest) : g ≤ R * longest+3 := by
  have ht := Nat.mul_le_mul_right longest hleaves
  omega

theorem fourth_uniform (e : ℝ) (he : 0 ≤ e) :
    e*(e+2)*(3*e^2+6*e-4)/240 ≤ 3*(e*(e+2)/12)^2 := by
  have h : 0 ≤ e*(e+2)*(2*e^2+4*e+4) := by positivity
  linarith

theorem fourth_add {u v x y : ℝ} (hx : x ≤ 3*u^2) (hy : y ≤ 3*v^2) :
    x + 6*u*v + y ≤ 3*(u+v)^2 := by linarith

theorem upper_tail {p t : ℝ} (h : 3/4 ≤ t) (hcs : t^2 ≤ 3*(2*p)) :
    3/32 ≤ p := by nlinarith
-- x is 2^k and z is 2^g modulo a divisor of 2^k+1.
theorem forbidden_step {R : Type*} [CommRing R] (x z c : R)
    (hx : x = -1) (hz : z = -1) (hc : 2*c = x^2) :
    c*(z-1)+1 = 0 := by
  rw [hx] at hc
  rw [hz, show (-1:R)-1 = -2 by ring, show c*(-2)+1 = 1-2*c by ring, hc]
  ring

theorem odd_exponent {R : Type*} [CommRing R] (x : R) (n : ℕ)
    (hx : x = -1) : x^(2*n+1) = -1 := by
  rw [hx, pow_succ, pow_mul]
  simp

#print axioms forbidden_step
#print axioms odd_exponent
#print axioms dyadic_gap
#print axioms half_gap
#print axioms digit_bound
#print axioms path_count
#print axioms fourth_uniform
#print axioms fourth_add
#print axioms upper_tail
def wt (e : ℕ) : ℚ := 1 / 2^e

theorem integral_prefix (e : ℕ) (l : List ℕ) (h : ∀ i ∈ l, i ≤ e) :
    ∃ z : ℕ, (2:ℚ)^e * (l.map wt).sum = z := by
  induction l with
  | nil => exact ⟨0, by simp⟩
  | cons i l ih =>
    obtain ⟨z,hz⟩ := ih (fun j hj => h j (by simp [hj]))
    have hi := h i (by simp)
    have hw : (2:ℚ)^e * wt i = 2^(e-i) := by
      unfold wt
      rw [one_div, ← pow_sub₀ (2:ℚ) (by norm_num) hi]
    refine ⟨2^(e-i)+z, ?_⟩
    simp only [List.map_cons, List.sum_cons, mul_add, hw, hz]
    push_cast
    rfl

-- The list starts with the smallest weight. Every weight is counted,
-- including duplicates at the same scale on different paths.
theorem dyadic_list (l : List ℕ) (hs : l.Pairwise (· ≥ ·))
    (h : (l.map wt).sum < 1) :
    1 ≤ 2^l.length * (1-(l.map wt).sum) := by
  induction l with
  | nil => simp
  | cons e l ih =>
    rw [List.pairwise_cons] at hs
    simp only [List.map_cons, List.sum_cons] at h
    have he : 0 < wt e := by unfold wt; positivity
    have hl := ih hs.2 (by linarith)
    obtain ⟨z,hz⟩ := integral_prefix e l hs.1
    have hp : (0:ℚ) < 2^e := by positivity
    have hw : (2:ℚ)^e * wt e = 1 := by unfold wt; field_simp
    have ht := mul_lt_mul_of_pos_left h hp
    rw [mul_add, hw, hz, mul_one] at ht
    have ht' : 1+z < 2^e := by exact_mod_cast ht
    have hb : (1:ℚ)+z+1 ≤ 2^e := by exact_mod_cast Nat.succ_le_of_lt ht'
    have hm : 1-(l.map wt).sum ≤ 2*(1-(wt e+(l.map wt).sum)) := by
      apply le_of_mul_le_mul_left _ hp
      linarith
    have step := mul_le_mul_of_nonneg_left hm (show (0:ℚ) ≤ 2^l.length by positivity)
    simp only [List.map_cons, List.sum_cons, List.length_cons, pow_succ]
    linarith

#print axioms integral_prefix
#print axioms dyadic_list
end ClosedChains1052
