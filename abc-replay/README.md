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

* [exact_shift_bound](Linked.lean#L615) allows several branches at once.
  Start at X+1 and repeatedly replace a factor q by q+1. If the result
  is X+b = 2^i z^j w and b Q ≤ X with X w^d ≤ Q^d, then X is bounded
  solely in terms of the fixed positive integer d.
* [frontier_bound](Linked.lean#L641) gives a sufficient condition without
  computing b. For k replacements, take (k+1)Q ≤ X and require each q
  to be at least 2(k+1)Q. The induction bounds each increase by
  2X divided by this threshold. Again require X w^d ≤ Q^d.

### Why combine branches?

Take X = 2^21 and z = 3. Then X+1 = 9 · 43 · 5419.
The prime successors outside 2 and 3 give two trees. The first takes
43 to 11. The second takes 5419 to 5 and 271, then 271 to 17.
For each endpoint q the cofactor w of the single path includes every
unprocessed sibling, including the other root.

| q | w after stripping 2 and 3 |
|---|---|
| 43 | 5419 · 11 |
| 11 | 5419 |
| 5419 | 43 · 5 · 271 |
| 271 | 43 · 5 · 17 |
| 17 | 43 · 5 |
| 5 | 43 · 271 |

Each w exceeds q, so no positive d works on these individual paths.
Replacing all six primes yields 2^12 · 3^6 = X + 888832. Now w = 1,
Q = 2 and d = 21 work in exact_shift_bound. Lean checks the six
replacements and the numerical inequalities at the end of the file.
This uses the exact shift, as the minimum prime 5 is too small for the
sufficient threshold in frontier_bound. This example tests the criteria
only. We have no proof of a uniform d for all large candidates.

The theorems use only propext, Classical.choice and Quot.sound.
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

## When combining branches cannot work

[power_transfer_bound](Linked.lean#L708) is independent of abc. Write
X = a^n > 1 and X+b = a^i M w. The exact test bQ ≤ X and
X w^d ≤ Q^d, with b,d positive, implies **X < M^d**. Indeed Q > 1,
so b < X. This rules out i ≥ n by divisibility. Now a^i divides b,
so a^i Q ≤ bQ ≤ X < a^i M w. Cancelling gives Q < M w.

Consider the simple successor trees of a unitary perfect number with
only one repeated odd prime power z^e. Stop at 2 and z. A simple prime
occurs in the successor product just once, because that product is 2N.
Thus after replacing any ancestor-closed subset of simple rows from one
source, the remaining ordinary primes form a squarefree product w.

Let J count the copies of z in the binary seed and its simple trees,
and S the copies of 2 in the odd seed and its simple trees. On the binary
side M ≤ z^J. On the odd side M ≤ 2^S. These bounds are comparable.
After all replacements the odd product is 2^S z^(e-J), since there are
e copies of z in total. Dividing by z^e gives the abundance of the odd
source and its trees, strictly between one and two because the binary
source has abundance greater than one. Hence z^J < 2^S < 2 z^J.
On either side a successful test requires X < (2 z^J)^d.

For example, when z^e = 3^19 and the fixed odd closure consumes at
least five copies, the binary product has M = 3^j with j ≤ 14.
[nineteen_ceiling](Linked.lean#L731) gives A < 23d for X = 2^A,
using 3^14 < 2^23. The closure count is an input to this application.

### Taking the true radical

For cuts with a prime source base and i < n the primitive triple after
cancelling a^i has output c = M w, since neither M nor w contains a.
The squarefree w divides the radical R of the triple. Therefore c ≤ M R,
and [radical_ceiling](Linked.lean#L769) proves c R^d ≤ c^d implies
c ≤ M^d. For i ≥ n the source cancels completely and the output is at
most two by the abundance bound. Thus for bounded J, these primitive
triples already satisfy a linear radical estimate, even when X grows.
This does not exclude other additive identities or settle bounded J.

The Lean proofs cover the arithmetic inequalities with the displayed
inputs. The application to the two trees above is a counting argument
on paper. The test at X = 2^21 remains valid, but cannot establish a
fixed exponent d across an unbounded family with bounded J.
