import FormalConjectures.ErdosProblems.«1052»
import Mathlib
open Finset
namespace Even1052
noncomputable section
def seed (a : ℕ) := (2^a+1 : ℕ).primeFactors
def quo (n a : ℕ) := n / (2^a * (2^a+1))
def extra (n a : ℕ) := (n.primeFactors.erase 2) \ seed a
def X (n p : ℕ) := p ^ n.factorization p
def D (n p : ℕ) := (X n p + 1) / 2
def ratio (n p : ℕ) : ℝ := 1 + 1 / (X n p : ℝ)
structure Hyp (n a : ℕ) : Prop where
  up : Erdos1052.IsUnitaryPerfect n
  val : padicValNat 2 n = a
  pos : 0 < a
  even : Even a
  card : (quo n a).primeFactors.card ≤ 3
end
end Even1052
