# A weak abc reduction for the H2 branch

[Upstream PR 275092](https://github.com/lefttosolve2/open-math-agents/pull/275092)
contains one Lean reduction at commit
[4c201239942e](https://github.com/steven-khimba/open-math-agents/commit/4c201239942e0bb8f55a999629ca83860805447e).
The local upstream checker accepted the file on the pinned Lean 4.33.1
project with only propext, Classical.choice and Quot.sound. This is a
conditional result. The child labels below belong to this new reduction.

* H1 asks for positive primitive triples to satisfy c ≤ K rad(abc)².
  The [classical Lean result](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean)
  gives a real constant at ε = 1. Rounding up gives the natural constant.
  The [effective version](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean)
  provides a cutoff. Neither OAI module is an allowed upstream import.
* H2 and H3 ask to bound X, the larger of 2^A and z^e, in the binary
  and odd dominant cases respectively. Ties go to the binary case.
  One may assume that whenever X+b = u q, 0 < b ≤ u and q ≥ 2,
  every D = 2^i z^j dividing u(q+1) satisfies (2 q D)^5 ≤ X^8.

Start with X+1 = u q. At any depth, if q+1 = k r with k ≥ 2,
then X+(b+u) = (u k)r and 0 < b+u ≤ u k. Thus the restriction
covers all paths and includes powers already collected along them.
If D divides q+1 then D² ≤ 2qD gives the earlier D^5 ≤ X^4 bound.

For D w = u(q+1), the primitive triple obtained from X+(b+u) = D w
by removing the gcd g has radical dividing 2 z ((b+u)/g) w. Write
K' = (2·1269)² K. Since 2q(b+u) ≤ 8X and Dw ≤ 3X, H1 gives
(2 q D)² ≤ 576 K' X³. Above (576 K')^5 we have (2 q D)^5 ≤ X^8.
The proof also bounds n by (B+2)^(B+3) if both components are ≤ B.

For example, if every quotient up to q and the complete successor q+1
have only 2 and z as prime divisors, take D = u(q+1) > X. This forces
(2q)^5 < X³. More generally, if w is the part of u(q+1) coprime to 2z,
then (2q)^5 < X³ w^5. A large q therefore requires other prime factors.

The unresolved mathematical question is how to exclude arbitrarily large
solutions in which all these divisors remain small. The abc estimate
alone does not supply that exclusion.

## Stronger bound from the full exponent range

[H2ABCSideProduct.lean](../../experiments/H2ABCSideProduct.lean)
uses the classical statement with ε = 1/m for arbitrary positive
integer m. Raising the inequality to m and rounding up the constant
gives c^m ≤ K rad(abc)^(m+1). For X+b = u q and u(q+1) = 2^i z^j w
as above, the shift is b+u. Removing the gcd cancels m of the m+1
powers saved from b+u. Since q(b+u) ≤ 4X, this gives

    q^(m+1) ≤ C X w^(m+1).

There is no dependence on the depth in C. For any fixed positive d,
take m = 2d−1. If X w^d ≤ q^d then X² w^(2d) ≤ C X w^(2d).
Cancelling proves X ≤ C. Thus in an unbounded family, even the best
choice of path cannot make q/w grow as a fixed positive power of X
along a subsequence with X tending to infinity. In particular a path
with w = 1 must end below X^(1/d) for all sufficiently large X.
The remaining issue is to force such a large ratio from unitary
perfection. This argument alone gives no such lower bound.

## Lean interfaces

The [4.33.1 interface](../../experiments/H2ABCBridge.lean) translates
the classical and effective bounds to the submitted H1 using
Nat.radical_eq_prod_primeFactors. It was checked against the exact
H1 in the PR with both inputs treated as hypotheses.

The [4.34.1 standalone port](../../experiments/H2ABCPaths.lean)
uses the product definition in OAI.NumberTheory.ABC.Basic. It includes
the pinned definitions of unitary perfection and of the small-base
target. Its theorem of_classical handles the pairwise-coprime set
in the OpenAI statement. Run the linked check in a checkout with the
classical Main module already built:

    python3 -B experiments/h2_abc_link.py ../abc-downstream/standalone

This checks both using_classical and linked_bound. The linked check
is separate from the upstream PR and cannot import extra modules into it.

## Direct link verified

On 12 December the standalone project built the classical Main module.
Both linked checks passed. The [single-file replay](https://github.com/steven-khimba/open-math-agents/tree/55871fe4d4e4b32c67fbc20bb639d14e258c424d/abc-replay)
was compiled again, with output recorded in axioms.txt. In this environment
H1 has been supplied by the actual theorem. H2 and H3 remain assumptions
of using_classical. The independent linked_bound theorem requires neither
H2 nor H3. This does not change the hypothesis list in the upstream PR.
