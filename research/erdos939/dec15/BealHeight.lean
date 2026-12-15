import OAI.NumberTheory.Beal.SpectralBound.Inequality
import OAI.NumberTheory.Beal.Cyclic.LocalEstimate
import OAI.NumberTheory.Beal.Cyclic.Bridge
import OAI.NumberTheory.Beal.Cyclic.Rational

/-! Extract the height theorem used at the beginning of openai/math's Beal
proof. The cutoff here is 2^74, distinct from the manuscript's 2^42. -/
namespace Erdos939
open OAI.NumberTheory.Beal OAI.NumberTheory.Beal.Cyclic

theorem heightBounds : RationalBounds :=
  rationalBounds (global_of_spectral @Spectral.inequality localBridge)

#print axioms heightBounds
end Erdos939
