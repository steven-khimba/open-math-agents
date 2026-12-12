import Consequences
import OAI.NumberTheory.ABC.Main

-- OpenAI, The abc conjecture, 11 December 2026
-- https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean
open Filter
namespace Results
theorem abcBound : ConstantABC := OAI.NumberTheory.ABC.abc.variants.lt_constant_mul
#print axioms abcBound

theorem weakHall : (∀ ε : ℝ, ε > 0 → Hall.HallConjectureExp (2⁻¹ - ε)) := ABCConsequences.weakHall abcBound
#print axioms weakHall

theorem powerPlusOne : Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1) := ABCConsequences.powerPlusOne abcBound
#print axioms powerPlusOne

theorem factorialPlusOne : Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1) := ABCConsequences.factorialPlusOne abcBound
#print axioms factorialPlusOne

theorem factorialMinusOne : Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1) := ABCConsequences.factorialMinusOne abcBound
#print axioms factorialMinusOne

theorem consecutivePowerfulPart : (∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0)) := ABCConsequences.consecutivePowerfulPart abcBound
#print axioms consecutivePowerfulPart
end Results
