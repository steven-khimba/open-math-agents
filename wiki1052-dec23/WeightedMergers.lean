import Mathlib.Tactic
namespace WeightedMergers1052

-- The contribution at a retained destination is cancelled by its own weight.
theorem cancel {e b w l : ℚ} (he : e ≠ 0)
    (h : l = b/e + w/e) : b + w - l*e = 0 := by
  rw [h, ← add_div, div_mul_cancel₀ _ he]
  ring

-- If all coordinates of a row vector start between zero and one,
-- so do the coordinates after one propagation step.
theorem preserve {ι : Type} (s : Finset ι) (x w : ι → ℚ) (b : ℚ)
    (hx : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hb : 0 ≤ b) (h : b + ∑ i ∈ s, w i ≤ 1) :
    0 ≤ b + ∑ i ∈ s, x i * w i ∧ b + ∑ i ∈ s, x i * w i ≤ 1 := by
  constructor
  · exact add_nonneg hb (Finset.sum_nonneg fun i hi => mul_nonneg (hx i hi).1 (hw i hi))
  · apply le_trans _ h
    exact add_le_add le_rfl (Finset.sum_le_sum fun i hi =>
      mul_le_of_le_one_left (hw i hi) (hx i hi).2)

-- Scalar form of the linear system comparing beta with log(X+1).
theorem correction {β z t w x l : ℝ} (hb : β = t+w*x)
    (hz : z = t+w*l) (hw : 0 ≤ w) (h : l ≤ x) :
    z ≤ β ∧ β-z = w*(x-l) := by
  constructor
  · nlinarith
  · rw [hb,hz]
    ring

-- The lower approximation to a positive sum stays strictly below the target.
theorem strict_lower {s t x e : ℝ} (hs : s ≤ t) (ht : t < x)
    (h : x-t ≤ e) (h' : t-s ≤ e) :
    0 < x-s ∧ x-s ≤ 2*e := by constructor <;> linarith

-- Frozen summands already reach the limiting value.
theorem frozen {a b d : ℝ} (h : a = d) (hb : 0 ≤ b)
    (hs : a+b < d) : False := by linarith

-- Greedily removing all paths with a common vertex.
theorem packing {m b k n : ℕ} (hm : m ≤ n*(1+b*k))
    (h : 0 < m) : 0 < n ∧ m ≤ n+n*b*k := by
  constructor
  · by_contra! h'
    have hz : n = 0 := by omega
    rw [hz, zero_mul] at hm
    omega
  · nlinarith

-- A near-unit fraction of small height cannot have a positive gap
-- smaller than the inverse of its denominator, on either side.
theorem integer_gap (u v : ℕ) (h : u ≠ v) :
    1 ≤ |(u:ℝ) - v| := by
  rcases lt_or_gt_of_ne h with h₁ | h₂
  · have hb : (u:ℝ)+1 ≤ v := by exact_mod_cast Nat.succ_le_of_lt h₁
    linarith [neg_le_abs ((u:ℝ)-v)]
  · have hb : (v:ℝ)+1 ≤ u := by exact_mod_cast Nat.succ_le_of_lt h₂
    linarith [le_abs_self ((u:ℝ)-v)]

-- Large-exponent and small-base targets are charged separately.
theorem residual_mass {c h ε large small retained : ℝ}
    (ht : c*ε*h/2 ≤ large+small+retained)
    (hl : large ≤ c*ε*h/8) (hs : small ≤ c*ε*h/8) :
    c*ε*h/4 ≤ retained := by linarith

-- The cost of reachable intermediate endpoints after fixing a finite cutoff.
theorem medium_count {ι : Type} (s : Finset ι) (w b : ι → ℝ)
    (cap : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hb : ∀ i ∈ s, b i ≤ cap) :
    ∑ i ∈ s, w i * b i ≤ (∑ i ∈ s, w i) * cap := by
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hb i hi) (hw i hi))

#print axioms integer_gap
#print axioms residual_mass
#print axioms medium_count
#print axioms cancel
#print axioms preserve
#print axioms correction
#print axioms strict_lower
#print axioms frozen
#print axioms packing
end WeightedMergers1052
