import Mathlib

/-- Eliminate both updated roots in the endpoint ledger for a two-block switch. -/
theorem endpoint_defect_switch (c u v a b d₀ d₁ d₂ m₀ m₁ z : ℤ)
    (h₀ : m₀ * d₀ = c * v * a + d₁)
    (h₁ : m₁ * d₁ = c * u * b + d₂)
    (hz : c * u * v = z + d₁) :
    m₀ * m₁ * d₀ * d₁ - c * a * b * z =
      c * a * b * d₁ + c * v * a * d₂ + c * u * b * d₁ + d₁ * d₂ := by
  calc
    m₀ * m₁ * d₀ * d₁ - c * a * b * z =
        (m₀ * d₀) * (m₁ * d₁) - c * a * b * z := by ring
    _ = (c * v * a + d₁) * (c * u * b + d₂) - c * a * b * z := by rw [h₀, h₁]
    _ = c * a * b * (c * u * v) - c * a * b * z +
        c * v * a * d₂ + c * u * b * d₁ + d₁ * d₂ := by ring
    _ = _ := by rw [hz]; ring
