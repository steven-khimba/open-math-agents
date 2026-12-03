import Mathlib

/-- The two-step remainder identity at a switch between distinct unary roots. -/
theorem defect_switch_identity (c u v d₀ d₁ d₂ t₀ t₁ z : ℤ)
    (h₀ : t₀ * d₀ = c * v + d₁)
    (h₁ : t₁ * d₁ = c * u + d₂)
    (hz : c * u * v = z + d₁) :
    t₀ * t₁ * d₀ * d₁ - c * z =
      c * d₁ + c * v * d₂ + c * u * d₁ + d₁ * d₂ := by
  calc
    t₀ * t₁ * d₀ * d₁ - c * z =
        (t₀ * d₀) * (t₁ * d₁) - c * z := by ring
    _ = (c * v + d₁) * (c * u + d₂) - c * z := by rw [h₀, h₁]
    _ = c * (c * u * v) - c * z + c * v * d₂ + c * u * d₁ + d₁ * d₂ := by
      ring
    _ = _ := by rw [hz]; ring

/-- The remainder update when adding a neutral leaf with gain (m)/(m-1). -/
theorem defect_leaf_identity (c q b t : ℤ) :
    c * (q * (t - 1)) - t * b = t * (c * q - b) - c * q := by
  ring
