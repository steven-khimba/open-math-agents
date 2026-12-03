import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.Squarefree.Basic

/-!
# Graham's theorem (1989): statement

Unitary perfect numbers whose odd part is squarefree are exactly 6, 60 and 87360.
The definitions of `properUnitaryDivisors` and `IsUnitaryPerfect` are copied verbatim from
`FormalConjectures/ErdosProblems/1052.lean`.
-/

namespace ThmA

/-- A proper unitary divisor of `n` is a divisor `d` of `n` such that `d` is coprime to `n/d`,
and `d < n`. -/
def properUnitaryDivisors (n : ℕ) : Finset ℕ :=
  {d ∈ Finset.Ico 1 n | d ∣ n ∧ d.Coprime (n / d)}

/-- `n > 0` is unitary perfect if it is the sum of its proper unitary divisors. -/
def IsUnitaryPerfect (n : ℕ) : Prop :=
  ∑ i ∈ properUnitaryDivisors n, i = n ∧ 0 < n

/-- Graham's theorem: if `n = 2^a * m` is unitary perfect with `m` odd and squarefree,
then `n ∈ {6, 60, 87360}`. -/
def GrahamTheorem : Prop :=
  ∀ n a m : ℕ, IsUnitaryPerfect n → n = 2 ^ a * m → Odd m → Squarefree m →
    n = 6 ∨ n = 60 ∨ n = 87360

end ThmA
