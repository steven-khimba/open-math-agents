import FormalConjectures.Wikipedia.ABC
import FormalConjectures.Wikipedia.Hall
import FormalConjectures.ErdosProblems.«935»
import FormalConjectures.ErdosProblems.«936»
import Mathlib.NumberTheory.Primorial


open Filter
namespace StandaloneCheck
namespace Hall
def HallIneq (C : ℝ) (e : ℝ) : Prop :=
  ∀ x y : ℤ, y ^ 2 ≠ x ^ 3 → |y ^ 2 - x ^ 3| > C * (|x| : ℝ) ^ e
def HallConjectureExp (e : ℝ) : Prop := ∃ C : ℝ, C > 0 ∧ HallIneq C e
end Hall
def Nat.Full (k n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n
abbrev Nat.Powerful : ℕ → Prop := (2).Full
def Erdos936.EventuallyNotPowerful (a : ℕ → ℕ) : Prop :=
  atTop.Eventually (fun n => ¬ (a n).Powerful)
noncomputable def Erdos367.B (r n : ℕ) : ℕ :=
  ∏ i ∈ n.factorization.support with r ≤ n.factorization i, i ^ n.factorization i

def ConstantABC : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c →
    ({a, b, c} : Set ℕ).Pairwise Nat.Coprime → a + b = c →
    (c : ℝ) < K * ((∏ p ∈ (a * b * c).primeFactors, p : ℕ) : ℝ) ^ (1 + ε)

theorem weakHall : ((∀ ε : ℝ, ε > 0 → Hall.HallConjectureExp (2⁻¹ - ε))) = (type_of% @Hall.weak_hall_conjecture) := rfl
#print axioms weakHall
theorem powerPlusOne : (Erdos936.EventuallyNotPowerful (fun n => 2 ^ n + 1)) = (type_of% @Erdos936.erdos_936.variants.two_pow_add_one) := rfl
#print axioms powerPlusOne
theorem factorialPlusOne : (Erdos936.EventuallyNotPowerful (fun n => n.factorial + 1)) = (type_of% @Erdos936.erdos_936.variants.factorial_add_one) := rfl
#print axioms factorialPlusOne
theorem factorialMinusOne : (Erdos936.EventuallyNotPowerful (fun n => n.factorial - 1)) = (type_of% @Erdos936.erdos_936.variants.factorial_sub_one) := rfl
#print axioms factorialMinusOne
theorem consecutivePowerfulPart : ((∀ ℓ : ℕ, 2 ≤ ℓ → Tendsto (fun n : ℕ => ((Erdos367.B 2 (∏ m ∈ Finset.Icc n (n + ℓ), m) : ℕ) : ℝ) / (n : ℝ) ^ (ℓ + 1)) atTop (nhds 0))) = (type_of% @Erdos935.erdos_935.parts.iii) := rfl
#print axioms consecutivePowerfulPart
theorem abcBound : (ConstantABC) = (type_of% @ABC.abc.variants.lt_constant_mul) := rfl
#print axioms abcBound
end StandaloneCheck
