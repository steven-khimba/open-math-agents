# Large roots require complex unary paths or many forks

Fix an odd core \(q^e\). Consider either an R1 Aurifeuillean
packet with a prime \(\ell\mid m=a/2\) tending to infinity,
or the Fermat packet \(2^{2^t}+1\) along \(t\to\infty\).
In the first case set \(L=\ell\) and in the second set
\(L=2^t\).

Given a root \(p\) of the stated packet, split its ordinary
subtree at branching vertices, leaves, and charged vertices.
The intervening neutral unary stretches consist of maps
\(x\mapsto 2^g x-1\) in the upward direction. Allow the
following descriptions of a stretch:

- A single neutral unary shift, with arbitrary positive \(g\).
- The concatenation of two descriptions.
- An arbitrary positive number of repeats of one description.

The size of a description counts operation and shift nodes
in the expression, with each repeated subexpression counted
once. This includes a bounded number of periodic blocks of
bounded period length, with both the gap values and repeat
counts allowed to grow. It also permits nested repetitions.

If the number of ordinary leaves and the total size of
these descriptions are bounded along a sequence, then
\(\log p=o(L)\). Equivalently, a sequence of roots with
\(\log p\ge\varepsilon L\) for any \(\varepsilon>0\) must
escape every simultaneous bound on leaves and description
size. The lengths of individual unary stretches are
unrestricted in this assertion.

## Compressing the root formula

A word of neutral shifts acts by \(f(x)=Ax-C\), where
\(A=2^{\sum g}\) and \(1\le C\le A-1\).
Concatenation composes affine maps. Repetition \(n\) times
gives

\[
 f^n(x)=Zx-C\frac{Z-1}{A-1},\qquad Z=A^n .
\]

Both \(A\) and \(Z\) are powers of 2. Thus each repeat
adds one S-unit parameter \(Z\) and a possible denominator
\(A-1\). The formula after clearing that denominator and
the bound \(f^n(x)\ge Z(x-1)+1\) are
[checked in Lean](PeriodicSupplierBlock.lean).
For a word that actually occurs in the subtree,
\(A\le Z\le p\), where the last inequality follows by
starting from an ordinary prime \(x\ge3\) and bounding
the endpoint by the root \(p\). This applies to every
subexpression, since its expanded word occurs within
the corresponding stretch.

There are at most \(e\) charged ordinary vertices. For
these vertices, the leaves and the forks, keep the exact
polynomial formula \(v=2^bq^j\prod w-1\), where the
product is over ordinary children. On a subsequence
with fixed description shapes, the entire root value is
a fixed rational function \(P/D\) in boundedly many
\(\{2,q\}\)-unit parameters. Its numerator \(P\) is a
polynomial, and its denominator can be chosen as a
product of the expressions \(A-1\) from repeat nodes,
with repetitions allowed. All parameters have
logarithmic heights \(O(L)\). In particular the repeat
parameters \(Z\) are bounded by \(p\) in the actual
evaluation, even for nested repetitions.

## Why the variable denominators cause no lost primitive factors

Use the same [torus irreducibility for R1](r1-primitive-subtree-irreducibility.md)
or [Fermat torus irreducibility](fermat-subtree-irreducibility.md)
with this polynomial \(P\) in place of the old expanded
root polynomial. The evaluated \(P=Dp\) shares the
prime \(p\) with the appropriate seed polynomial.
If the two polynomials acquire a common factor on a
connected escaping torus, the seed polynomial divides
the restricted \(P\) in the rational Laurent ring.
After evaluation, it divides \(D_0Dp\) outside
\(\{2,q\}\) for a fixed integer \(D_0\).

No primitive seed prime divides an evaluated factor
\(A-1\). Indeed, this would make its order for base 2
divide \(\log_2 A\), whereas

\[
 \log_2 A\le\log_2 p
 \begin{cases}
 \le \ell+O(1)<4\ell & \text{in R1},\\
 \le 2^t+O(1)<2^{t+1} & \text{for Fermat}.
 \end{cases}
\]

The order in the respective lines is \(4\ell\) or
\(2^{t+1}\). Primitive seed primes also escape the
fixed integer \(D_0\). Thus every primitive seed prime
must divide \(p\), counted with multiplicity. It
follows that the entire packet seed is the single
prime \(p\), after removing the initial factor 5
when applicable in R1.

## The limiting gain still comes from finitely many fixed vertices

The bound on the number of leaves bounds the total
branching excess \(\sum_v(\#\mathrm{children}(v)-1)_+\),
which equals the number of leaves minus one in a tree.
This ensures finitely many ordinary leaf and fork
positions.

On a subsequence, each leaf and each exceptional vertex
either stays fixed or escapes. The same can be arranged
for every neutral stretch, in the stronger sense that its
fixed initial segment is constant and every other vertex
eventually exceeds every fixed cutoff. Prove this by
induction on its description when the entering prime
\(r\) is fixed. A single shift is fixed or escapes across
a subsequence. For concatenation, once the first part
escapes, so does the second. For repetition, apply
induction to the first copy. If it escapes, all later
copies escape. If it stays fixed, the whole first copy is
a fixed finite word, since the actual vertices increase
strictly between two fixed endpoints. Modulo \(r\) its
affine map is a permutation. Returning to residue zero
takes at most \(r\) copies. Therefore a valid prime
stretch starting at \(r\) can use only boundedly many
copies in this case. Pass to a fixed repeat count.

This leaves a fixed finite downward-closed set \(F\).
The other vertices have limiting gain 1: cover them by
the upper parts of the bounded number of leaf-to-root
paths. A path starting at \(U\) has gain at most
\((U+1)/(U-1)\) since each next vertex is at least
\(2U-1\), and the starting primes tend to infinity.
The exact full gain, when the packet seed is the
single prime \(p\), is \(2^Bq^J/p\) with \(J\le e\).
Pass to fixed \(J\) and to a fixed excess \(B-L=B_0\),
using \(p\sim2^L/c\) with \(c=1\) or the R1 factor 5.
The limit is \(c2^{B_0}q^J=\rho(F)\). A nonempty
\(F\) has its largest prime in the reduced denominator
of its gain, whereas the left side has dyadic
denominator. Hence \(F\) is empty. This forces
\(c=1\) and \(J=B_0=0\). The neutral untouched packet
is impossible in R1 by the
[neutral ladder argument](t1-aurifeuillean-limits.md).
For a Fermat seed the proposed exact gain would be
\(2^L/(2^L+1)<1\).

There is therefore no common factor on an escaping
torus. Induct down through the exceptional subtori in
the [outside-\(S\) gcd estimate](https://arxiv.org/pdf/1903.03876#page=6),
exactly as in the two uncompressed proofs. The gcd
has logarithm \(o(L)\) under the bounded description
and branching hypotheses, proving the claim about \(p\).

## Another compressible class from shift sums

The same conclusion holds when, on each neutral unary
stretch, the set of prefix shift sums
\(E=\{s_1,\ldots,s_n\}\), \(s_i=g_1+\cdots+g_i\), is
a disjoint union of boundedly many proper additive boxes
of bounded dimension. A box has the form
\(a+\sum_i [0,N_i)d_i\), where \(d_i,N_i\) are positive
integers and different tuples give different sums.
The stretch acts by

\[
 x\longmapsto 2^{s_n}x-\sum_{s\in E}2^{s_n-s}.
\]

A box with largest element \(M\) contributes
\[
 2^{s_n-M}\prod_i
   \frac{2^{N_i d_i}-1}{2^{d_i}-1}
\]
to this offset. Omit the dimensions with \(N_i=1\).
In every remaining dimension,
\(d_i\le s_n\) and \(N_i d_i\le2s_n\). Moreover
\(2^{s_n}\le p\), by the same growth inequality.
Thus this representation has boundedly many S-unit
parameters of logarithmic height \(O(L)\), and a
denominator whose factors are coprime to every
primitive seed prime by the order bound.

To establish the fixed-vertex step, pass to a subsequence
on which each box parameter is fixed or escapes.
Locally in the nonnegative integers, a box becomes
empty if its minimum escapes. A dimension with escaping
step contributes only its zero term. A bounded step
with escaping length contributes all nonnegative
multiples of the step. The local limit is consequently
a finite union of finite sets and translates of
finitely generated additive submonoids of
\(\mathbb N\). Every such submonoid with positive
generator \(d\) is eventually periodic modulo \(d\):
each of its attained residue classes contains all
elements in that class above its first attained one.
The union is therefore eventually periodic.

If a stretch enters at a fixed prime and the local
limit of its shift sums were infinite, all finite
prefixes of that infinite gap word would give fixed
prime vertices. Its tail would have periodic gaps.
The affine map of one period is a permutation modulo
the first prime of the periodic part, so a later
period would return to residue zero at a strictly
larger vertex. This is impossible. The local limit
must be finite, and the same finite-set gain and
seed gcd arguments now apply.
