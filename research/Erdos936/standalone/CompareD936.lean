/-
Erdős 936 · Lean formalisation by Steven Kearney <steven@khimba.ai>
Developed with OpenAI Codex, 12 December 2026. Apache-2.0.
Adapted definitions from the Formal Conjectures Authors. See D936.lean for source credits.
-/
import FormalConjectures.ErdosProblems.«936»
/-! Compare the four standalone Erdős 936 targets against Formal Conjectures. -/
open Filter
namespace Copy936
def Nat.Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n
abbrev Nat.Powerful : ℕ → Prop := (2).Full
def Erdos936.EventuallyNotPowerful (a : ℕ → ℕ) : Prop :=
  atTop.Eventually (fun n => ¬ (a n).Powerful)

theorem two_pow_add_one : (Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1)) =
    (type_of% @_root_.Erdos936.erdos_936.variants.two_pow_add_one) := rfl
#print axioms two_pow_add_one
theorem two_pow_sub_one : (Erdos936.EventuallyNotPowerful (fun n => 2 ^ n - 1)) =
    (type_of% @_root_.Erdos936.erdos_936.variants.two_pow_sub_one) := rfl
#print axioms two_pow_sub_one
theorem factorial_add_one : (Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1)) =
    (type_of% @_root_.Erdos936.erdos_936.variants.factorial_add_one) := rfl
#print axioms factorial_add_one
theorem factorial_sub_one : (Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1)) =
    (type_of% @_root_.Erdos936.erdos_936.variants.factorial_sub_one) := rfl
#print axioms factorial_sub_one
end Copy936
