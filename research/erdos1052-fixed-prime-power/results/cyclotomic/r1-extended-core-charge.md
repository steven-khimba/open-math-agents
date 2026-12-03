# Further exact charge bounds for the 17 and 53 cores

In Hargrave's R1 family, let \(w\) be the number of copies of the
repeated prime supplied by the binary side. The [core-side replay](r1-core-extended-check.py)
excludes the following additional lanes for all even core exponents.

| \(q\) | Additional excluded \(w\) |
| --- | --- |
| 17 | 22 |
| 53 | 26, 37, 48, 59, 63, 67, 70, 71, 74, 81, 85, 92, 93 |

For \(q=17\), the next possible lane after 22 is 31. For \(q=53\),
combining these exclusions with the
[earlier packet exclusions](r1-aurifeuillean-charge.md) and the
gain test gives \(w\ge78\). In particular all five charge cases
where the earlier packet computation forced prime \(m\) are
excluded except \(q=17,w=31\), which remains to be resolved.
The underlying input restriction is [Hargrave's Theorem H](https://doi.org/10.5281/zenodo.24709184).

The replay uses the previously verified integer enumeration. It
has no finite cap truncating an enumerated branch. A purported
prime may be rejected only when a primality test proves
compositeness. Thus spurious prime candidates can add work but
cannot produce an empty answer improperly. The proof of the
integer search is in the [core charge note](r1-core-charge.md).

## A larger-cutoff search

The [GMP variant](r1-core-charge-gmp.cpp) also uses a path covering
bound on the next prime. Let \(x\) be the next ordinary prime above
a known prefix with \(k\) open slots. Every future vertex lies on an
upward path from an open slot or from a new ordinary leaf. Assign
a vertex to at least one such path, allowing overlaps for the upper
bound. A path starting at \(p\) has gain at most \((p+1)/(p-1)\);
the \(k\) existing slots therefore contribute a reciprocal increment
at most \(2k/(x-1)\).

A new leaf is \(2^b q^j-1\). Its residue 1 modulo 3 fixes the
parity of \(b\) for each \(j\). Let \(J\) be the first integer
with \(q^J\ge x+1\). For \(j<J\), summing the caps of all leaves
with fixed \(j\) gives at most \(8/(3(x-1))\) per \(j\),
using the progression in \(b\) of common difference two.
For \(j\ge J\), start at \(b=1\) if necessary as an
overapproximation. The combined increment is at most
\(4q/[3(q-1)(q^J-1)]\). The normalization \(1+q^{-e}\) adds
at most \(1/(x-1)\) since \(q^e+1\ge2x\). In particular the
sum of all increments is at most
\[
  \frac{6k+8J+9}{3(x-1)} .
\]
This covers all charge values on the new leaves. Insert a
known upper bound on the next \(x\) to bound \(J\), and use
\(\prod_i(1+s_i)\le(1-\sum_i s_i)^{-1}\) when the sum is below
one. It gives the additional exact candidate cutoff implemented
in the GMP variant.

## Exact elimination of a two-vertex tail

The last two remaining units of dyadic budget can be consumed
in one vertex, or in two vertices using one unit each. For two
vertices, split the current open product \(U\) into the child
products \(D_1,D_2\) taken by the new vertices and the retained
product \(R=U/(D_1D_2)\). Write \(e_0=w+J_0\) for the residual
charge plus the charge spent so far, and \(A=8U-q^{e_0}\).
Write the two future charges as \(i,j\), with \(X=q^i,Y=q^j\).

If the second vertex supplies the first as an ordinary divisor,
the final seed equation is
\[
 AXY = 4RD_2Y+2R+1 .
\]
Thus \(Y\) must divide \(2R+1\); enumerate those powers of \(q\)
and solve linearly for \(X\). If the two future vertices are both
roots, the equation becomes
\[
 AXY = 4RD_1X+4RD_2Y-2R+1 .
\]
The smaller of \(X,Y\) divides \(2R-1\). Try each candidate for
that smaller power in both positions and solve linearly for the
other. A zero denominator in the linear equation cannot yield a
solution, since the accompanying numerator is odd. Verify the
candidate primes, ordering and even total exponent after every
solution.

More generally, any fixed finite tail with its parent assignment
and shift exponents \(b_v\) fixed gives a multiaffine polynomial
in the variables \(q^{j_v}\). Unique supply ensures the two
subtrees of any vertex use disjoint variables. The seed equation
has the form \(2\prod_{\rm roots} p - q^{e_0}\prod_v q^{j_v}-1\).
While any variables remain, its constant coefficient is odd,
including after substituting any of the odd powers. If this
coefficient is \(c_0\), some remaining exponent is at most
\(v_q(c_0)\), since otherwise reduction modulo
\(q^{v_q(c_0)+1}\) contradicts the equation. This yields an
exact finite recursive calculation on each fixed tail shape.
It avoids enumerating large prime values to solve its final
steps. Neither this calculation nor the replay bounds \(w\)
uniformly.
