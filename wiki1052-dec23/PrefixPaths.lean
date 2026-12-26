import Mathlib.Tactic
namespace PrefixPaths1052

theorem height_cancel {h c n gain ε : ℝ} (h1 : h ≤ n + ε)
    (h2 : n ≤ 2*c + h - gain + ε) : gain ≤ 2*c + 2*ε := by linarith

theorem whole_decrease {x y : ℕ} (h : 2*y ≤ x+1) (hx : x>1) : y < x := by omega

theorem prefix_ratio {c f t : ℚ} (hf : f ≠ 0) (h : c = f*t) :
    c/f-1 = t-1 := by rw [h, mul_div_cancel_left₀ _ hf]

theorem child {x : ℚ} (hx : 0 < x) :
    (1/(x+1))/(1-1/(x+1)) = 1/x := by
  have h : 0 < x+1 := by linarith
  have h1 : 0 < 1-1/(x+1) := by
    rw [sub_pos, div_lt_iff₀ h]
    linarith
  rw [div_eq_div_iff h1.ne' hx.ne']
  field_simp
  ring

theorem series_error {z : ℚ} (hz : z < 1) (n : ℕ) :
    1/(1-z) - ∑ i ∈ Finset.range n, z^i = z^n/(1-z) := by
  have h : 0 < 1-z := by linarith
  have hsum := geom_sum_mul z n
  field_simp
  nlinarith

theorem no_cancellation {ι : Type} (s : Finset ι) (x : ι → ℚ)
    (h : ∀ i ∈ s, 0 < x i) (hne : s.Nonempty) :
    ∑ i ∈ s, x i ≠ 0 := (Finset.sum_pos h hne).ne'

#print axioms height_cancel
#print axioms whole_decrease
#print axioms prefix_ratio
#print axioms child
#print axioms series_error
#print axioms no_cancellation
end PrefixPaths1052

namespace PrefixPaths1052
theorem rate_window {k x r : ℝ} (hx : 0 < x) (h : x ≤ k) (hr : 2*k < r) :
    ∃ j : ℕ, k < j*x ∧ j*x < r := by
  refine ⟨⌊k/x⌋₊+1, ?_, ?_⟩
  · push_cast
    exact (div_lt_iff₀ hx).mp (Nat.lt_floor_add_one (k/x))
  · have hf := (le_div_iff₀ hx).mp (Nat.floor_le (div_nonneg (hx.le.trans h) hx.le))
    push_cast
    nlinarith

theorem separate_depths {i j k : ℕ} (h : i < j)
    (hmod : i % (k+1) = j % (k+1)) : i+k < j := by
  have hi := Nat.mod_add_div i (k+1)
  have hj := Nat.mod_add_div j (k+1)
  have hd : i/(k+1) < j/(k+1) := by
    by_contra! hbad
    have := Nat.mul_le_mul_left (k+1) hbad
    omega
  have := Nat.mul_le_mul_left (k+1) (show i/(k+1)+1 ≤ j/(k+1) by omega)
  rw [Nat.mul_add, Nat.mul_one] at this
  omega
#print axioms rate_window
#print axioms separate_depths
end PrefixPaths1052
