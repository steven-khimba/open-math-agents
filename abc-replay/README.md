# Erdős 1052 with the OpenAI abc theorem

[Linked.lean](Linked.lean) connects the classical abc theorem to the
small-base reduction in [PR 275092](https://github.com/lefttosolve2/open-math-agents/pull/275092).
The standalone version uses Lean 4.34.1. The upstream checker uses 4.33.1
and disallows importing OAI, so the PR keeps weak abc explicit.

## What Lean checked

* [using_classical](Linked.lean#L572) proves that H2 and H3 together imply
  finiteness for the sole repeated odd prime z below 1269 with exponent
  at least three. OpenAI's theorem supplies H1. Both remaining bounds,
  [H2](Linked.lean#L113) and [H3](Linked.lean#L123), are open.
* [linked_bound](Linked.lean#L578) has no abc assumption. Fix a positive
  integer d. Take X a positive power of 2 or of z with 0 < z < 1269.
  Suppose X+b = u q, 0 < b ≤ u, q ≥ 2 and u(q+1) = 2^i z^j w.
  If X w^d ≤ q^d then X is bounded by a constant depending only on d.
  This applies at arbitrary depth because a step q+1 = k r, k ≥ 2,
  replaces (b,u,q) by (b+u,u k,r) and preserves the inequalities.
  We have no proof that every large unitary perfect number supplies
  a path meeting this last inequality for one fixed d.

Both theorems use only propext, Classical.choice and Quot.sound.
See the [local output](axioms.txt). This does not resolve Erdős 1052.

## Replay

Set FILE to the absolute path of Linked.lean. In the lean directory
of [openai/math at 0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean),
with its dependencies installed, run

    lake build OAI.NumberTheory.ABC.Main
    lake env lean -j2 -DautoImplicit=false "$FILE"

The local check used the classical module and its dependencies in a
smaller Lake project with Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612.
Only the classical theorem is needed. The effective version is unused.
