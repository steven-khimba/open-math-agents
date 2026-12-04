# Bounding repeated supply by gaps between outputs

The accepted [OEIS A006093 reduction](https://github.com/lefttosolve2/open-math-agents/pull/156430)
uses pairwise common divisors in its
[`residual_product` lemma](https://github.com/lefttosolve2/open-math-agents/blob/b711e6a454522090c129acb8e7c2625ddde88a4e/reductions/oeis-a006093.R2.H2.R2.H2.R1.lean).
Its hypothesis that each prime power occurs in a second row is
unavailable for unitary perfect numbers. The following weaker
conclusion uses only the divisibility of differences by shared
prime powers. The accepted [Erdős 388 reduction](https://github.com/lefttosolve2/open-math-agents/pull/147499)
also uses a product of displacements to collect divisibility.

Let $w_i=(x_i+1)/2^{v_2(x_i+1)}$ be the odd outputs of a
finite collection of odd prime-power rows. Define
\[
R=\frac{\prod_i w_i}{\operatorname{lcm}_i w_i}.
\]
For each prime $p$, $v_p(R)=\sum_i v_p(w_i)-\max_i v_p(w_i)$.
Thus $p\mid R$ exactly when at least two rows in this
collection supply $p$.

Suppose $w_i\ne w_j$ for distinct indices. Then
\[
R\mid \prod_{i<j}|w_i-w_j|.
\]
For each $p$, choose $i_0$ of maximal valuation. For every
$j\ne i_0$, $p^{v_p(w_j)}\mid w_j-w_{i_0}$. These are
different factors in the product and together account for
all of $v_p(R)$. In particular, if all rows have the same
dyadic cost and their odd outputs lie in an interval of
length $H$, every prime $p>H$ gets supply from at most
one row in the collection. Fixed offsets $w_i=T+b_i$
give a repeat-mass bound independent of $T$.

There is a polynomial version for a prescribed family. If
$w_i=F_i(T)$, with $F_i\in\mathbb Z[X]$ and with all
pairwise resultants nonzero, then
\[
 R\mid \prod_{i<j}|\operatorname{Res}(F_i,F_j)|.
\]
Indeed, an integral polynomial Bézout identity for the
resultant shows that
\(\gcd(F_i(T),F_j(T))\mid\operatorname{Res}(F_i,F_j)\).
The same maximal-valuation proof applies, even at a
specialisation where two outputs coincide.

This gives an exact sieve for a group of suppliers in a
prescribed family. For example, a prime larger than the
output diameter cannot have two cost-one suppliers
within that group. A split can still obtain supply from
the binary row or from outside the group. The
[almost-full upward chain bound](erdos1052-upward-supplier-height.md#two-consecutive-lifts-leave-logarithmic-room-outside-the-chain)
limits how many rows can be exceptional by dyadic cost or
chain membership. Using the displacement sieve to
exclude the chain would still require controlling the
gaps between ordinary outputs or their overlap with those
exceptional suppliers. The transfer argument here is
mathematical and has not been formalised in Lean.

## Other checked results from the scout pass

- [Erdős 451](https://github.com/lefttosolve2/open-math-agents/pull/175152)
  supplies `Erdos451Moments.box_card` for exactly counting
  independent residue constraints by CRT. For order conditions in
  1052, first fix a residue modulo the largest power of two
  dividing any modulus, then apply CRT if the odd parts are pairwise
  coprime. Shared odd factors require a separate consistency check.
- [OEIS A082449](https://github.com/lefttosolve2/open-math-agents/pull/106528)
  supplies a depth induction for a descending prime factor tree.
  Replacing factors of $p-1$ with odd factors of $p+1$ gives the
  descent needed on simple rows. To extract a path to a particular
  part of the transfer graph, restrict the children to those reaching
  that part and retain the path as a witness. This supplies no bound
  on the maximal depth.
- The [odd-perfect-number reduction](https://github.com/lefttosolve2/open-math-agents/pull/28420)
  supplies a forced-receiver pruning pattern. Its unitary analogue
  uses $p^d+1\mid p^e+1$ when $d\mid e$ and $e/d$ is odd.
  It applies when a forced receiver is absent or its capacity is
  already exhausted.
