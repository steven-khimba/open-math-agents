# A return deficit unless the lowest dyadic terms collide

Let \(p^E\) be an odd repeated component of a unitary perfect
number, with \(E=2^t\) and \(t\ge1\). Start from its odd successor
\[
 L=\frac{p^E+1}{2}.
\]
A simple prime supplied by this row belongs to its simple forest.
A simple descendant continues in that forest until it supplies
a repeated prime. Simple columns have unique suppliers, so the
trees descending from distinct simple roots are disjoint.
Use complete trees, including simple branches with no repeated
output. Let \(C\) be their total dyadic cost, \(H\) the total
valuation they return to \(p\), and \(D\) the product of all
their transfers to other repeated bases. Let \(K\) be the maximum
cumulative dyadic cost along a path from a simple root through a
row returning to \(p\), or zero if there is no such row. Let \(R\) be the odd
product supplied directly to repeated bases by the source row
itself. The simple roots \(z_i\) satisfy
\(R\prod_i z_i=L\). There is no direct return to \(p\)
from its own row.

Put \(\nu=v_2(p^2-1)-1\) and \(s=v_2(L-1)=t+\nu-1\).
There is a dichotomy.

- An even number of the explicit lowest-order terms below have
  the same valuation \(\mu<s\).
- With \(u=2^{\max(0,t-K-1)}\), the amount returned obeys
  \[
    H\log p
      \le \left(1-\frac{u}{E}\right)\log(L/R)+C\log3.
    \tag{1}
  \]
  In particular \(E-H\ge u-C\log_p3\).

This allows arbitrary branching, arbitrary transfers to other
repeated bases and arbitrarily many simple roots. The collision
alternative depends on actual valuations at the source layer.
It cannot be discarded simply by counting prime factors.

## The exact lowest-order terms

For each simple vertex \(v\), write its row equation as
\[
  x_v=2^{c_v}\prod_{w\text{ simple child}}x_w
                    \prod_{j\text{ at }v} r_j^{h_j}-1,
\]
where the factors \(r_j^{h_j}\) are its nontrivial repeated
transfers, one per receiving base. Replace all those factors by
one and evaluate upwards, obtaining a positive odd integer at
each vertex. Define \(B\) as the product of the resulting
simple-root values, without \(R\). In particular
\(1\le B\le 2^C\). Here \(B=1\) holds exactly when every
simple row costs one, since a baseline value of one forces
its cost to be one and every child baseline to be one.

Restore the transfers with marker \(T_j=r_j^{h_j}-1\).
Also introduce a marker \(r^b-1\) for each prime-power factor
\(r^b\) of \(R\). Expanding the total product in these markers
gives \(L-1\) as a multilinear polynomial with constant
\(B-1\). For a nonempty marker set \(J\), the coefficient of
\(\prod_{j\in J}T_j\) has valuation equal to the sum of the
costs of the vertices in the union of its root-to-marker paths.
A marker in \(R\) has an empty path. The coefficient contains
one factor \(2^{c_v}\) at each selected ancestor, including the
selected marker's own vertex. The remaining factors are
unselected side baselines, which are odd. This also follows
directly by induction since every transfer marker belongs to
just one vertex or one direct factor.

Thus the candidate lowest terms are the constant, with valuation
\(v_2(B-1)\) when \(B>1\), and the singleton markers, of valuation
\[
  \lambda_j=P_j+v_2(r_j^{h_j}-1),
\]
where \(P_j\) is the dyadic cost along the root path through the
marker, or zero for a direct factor. Any term with two or more
markers has valuation strictly greater than the least valuation
of its singleton terms, because its union includes each path
and every other marker is even. Let \(\mu\) be the least
candidate valuation. Since the full sum has valuation \(s\),
\(\mu\le s\). If \(\mu<s\) an even number of candidates must
attain \(\mu\) to cancel modulo \(2^{\mu+1}\). If \(\mu=s\)
there must be an odd number. In particular, if \(B>1\) and
\(C\le s\), the constant forces the first alternative because
\(v_2(B-1)<C\).

## From no low collision to a bound on the return

If \(\mu=s\), every self-return marker at a vertex satisfies
\(v_2(p^{h_j}-1)\ge s-P_j\ge s-K\).
For all \(h\ge1\), LTE gives \(v_2(p^h-1)\le\nu+v_2(h)\),
with equality when \(h\) is even. Thus \(u\mid h_j\) for every
self return. The choice of \(u\) is precisely
\(2^{\max(0,s-K-\nu)}\) and divides \(E\).

For each simple tree, replace \(p^{h_j}\) in its row equations
by \(X^{h_j/u}\). Evaluate recursively so the root is an integer
polynomial \(F_i(X)\) and \(F_i(p^u)=z_i\). Its reduction modulo
2 is the nonzero constant 1, since every outer row coefficient
is even. Let \(C_i\) be the cost of the tree and \(D_i\)
its repeated output product excluding \(p\). The coefficient
norm satisfies \(\|F_i\|_1\le 3^{C_i} D_i\). Indeed at each
vertex an upper bound is its dyadic multiplier times its
other repeated factors times the children's coefficient norms,
plus one. The product before adding one is at least two,
and \(2^{c_v}+1\le3^{c_v}\). Inducting gives the claimed bound.

The resultant of \(F_i(X)\) and \(X^{E/u}+1\) is an odd
integer. This follows by reducing the resultant modulo 2
with the second polynomial monic, or taking the norm of
\(F_i\) in the quotient by that monic polynomial. The two
polynomials share the value \(X=p^u\) as a root modulo \(z_i\),
so \(z_i\) divides the resultant. Taking the product of
\(F_i\) over the roots of \(X^{E/u}+1\) on the unit circle
now gives
\[
 z_i\le\bigl(3^{C_i}D_i\bigr)^{E/u}.
\]
Multiply over roots to obtain
\(\log(L/R)\le (E/u)(C\log3+\log D)\).

The tree recurrence itself also gives
\(\prod_i z_i\ge p^H D\). At each vertex the dyadic
multiplier is at least two, hence its value is at least
the product of all its children and repeated transfers.
Therefore \(\log D\le\log(L/R)-H\log p\).
Substitution gives (1), with the empty forest included.
Since \(L/R<p^E\), (1) implies \(E-H\ge u-C\log_p3\).

One may also prune subtrees with no return to \(p\) after finding
\(u\). Retain only the paths to self-return sites, absorb each
discarded child value into the other output factor at its retained
parent, and let \(U\) be the product of wholly discarded roots.
The same norm calculation and lower bound on root values give
(1) with \(C\) replaced by retained cost and \(L/R\) replaced
by \(L/(RU)\). The cutoff at the discarded children changes
neither the evaluated root polynomials nor the return exponents.


For bounded \(K\) and total cost \(C=o(E)\), the no-low-collision
case therefore loses at least the fraction \(2^{-K-1}-o(1)\)
of the source's valuation. The number of return sites can grow.
It is their path costs, rather than their number, that enter the
exponential in \(u\). With large \(K\) or when lowest terms cancel,
the bound may give little information. The general [external deficit bound](erdos1052-compressed-suppliers.md#size-of-a-repeated-component-at-fixed-external-valuation)
still applies, but allows a logarithmic deficit even for
a growing power-of-two exponent.

## Exact local examples

For \(3^8+1=2\cdot17\cdot193\), take both odd factors simple,
with \(17+1=2\cdot3^2\), \(193+1=2\cdot97\) and
\(97+1=2\cdot7^2\). The source layer has valuation \(s=4\).
The return at 17 is the only singleton attaining valuation four,
and the transfer at 97 has valuation six. Taking 193 as a direct
repeated recipient instead also leaves the unique lowest term
at 17.

For \(7^4+1=2\cdot1201\), take the simple path
\(1201\to601\to43\to11\to3\), with a single repeated return
of 7 from 601. The simple costs are \(1,1,2,2,2\).
The structural baseline is \(169\), whose difference from one
has valuation three. The 7 marker also has valuation three,
while \(1201-1\) has valuation four. Thus low cancellation
occurs in an exact prime-power layer and actual successor
path. The examples describe local graphs before completing
the remaining balance conditions. The [replay](erdos1052-layer-return-replay.py)
checks all the displayed equalities and both alternatives.
