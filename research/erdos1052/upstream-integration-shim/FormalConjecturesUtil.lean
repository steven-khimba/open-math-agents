module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Tactic
public meta import FormalConjecturesUtil.Attributes.Basic

/-!
Minimal compilation umbrella used only by
`check-upstream-global-identity-adapter.sh`.

The genuine upstream Erdős 1052 source imports `FormalConjecturesUtil`, whose
normal umbrella imports all of Mathlib and project extensions. This checkout
does not contain all of those oleans. The problem and R1 sources need only the
surface below. The check script compiles this file into an isolated temporary
`LEAN_PATH`; it never replaces the repository module.
-/
