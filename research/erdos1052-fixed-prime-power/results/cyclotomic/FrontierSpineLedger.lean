import Mathlib

/-- The selected positive difference in the three-coordinate switch proof. -/
theorem frontier_three_coordinate_difference (c u v a b d₀ d₁ d₂ m₀ m₁ w : ℤ)
    (h₀ : m₀ * d₀ = c * v * a + d₁)
    (h₁ : m₁ * d₁ = c * u * b + d₂)
    (hw : c * u * v = w + d₁) :
    m₀ * m₁ * d₀ * d₁ - c * a * b * w - m₁ * d₁ ^ 2 =
      c * a * b * d₁ + c * v * a * d₂ := by
  calc
    m₀ * m₁ * d₀ * d₁ - c * a * b * w - m₁ * d₁ ^ 2 =
        (m₀ * d₀ - d₁) * (m₁ * d₁) - c * a * b * w := by ring
    _ = (c * v * a) * (c * u * b + d₂) - c * a * b * w := by
      rw [h₀, h₁]
      ring
    _ = c * a * b * (c * u * v - w) + c * v * a * d₂ := by ring
    _ = _ := by rw [hw]; ring

/-- A spine step absorbs an old spectator divisor before applying its dyadic and odd shift. -/
theorem frontier_graft_defect (α β p p' side x w m : ℤ) (hp : p = p' * side) :
    α * p' * (m * side * x - 1) - β * (m * w) =
      m * (α * p * x - β * w) - α * p' := by
  rw [hp]
  ring

/-- The visible single-spine tail controls the defect when the omitted factor is at most 1+t. -/
theorem frontier_spine_defect_bound (c x d t : ℝ) (hx : 0 < x)
    (hd : 0 ≤ d) (ht : 0 ≤ t)
    (h : d * (x - 1) ≤ (c * x - d) * (1 + x * t)) :
    d ≤ c + c * x * t := by
  have hn : 0 ≤ d * x * t := mul_nonneg (mul_nonneg hd hx.le) ht
  have hm : d * x ≤ (c + c * x * t) * x := by nlinarith
  exact le_of_mul_le_mul_right hm hx

#print axioms frontier_three_coordinate_difference
#print axioms frontier_graft_defect
#print axioms frontier_spine_defect_bound
