# Return bounds at arbitrary rational scales

Let \(p^E\) be an odd repeated component of a unitary perfect
number. The [complete simple forest of this source](erdos1052-layer-return-collisions.md)
has simple roots \(z_i\mid p^E+1\), total dyadic cost \(C\),
and contributes exponent \(H=\sum_j h_j\) back to \(p\).
Here \(j\) indexes the individual simple rows sending a positive
power \(p^{h_j}\) to \(p\). Let \(D\) be the product of their
other repeated outputs, including outputs at rows that do not
return to \(p\). Let \(R\) contain all factors of the odd successor
that are sent directly to repeated bases, with multiplicity.
Then \(Z=\prod_i z_i=\operatorname{odd}(p^E+1)/R\).

For every integer \(A\ge1\),
\[
 H \ \le\ \left(1-\frac1A\right)\log_p Z+C\log_p3+
       \frac EA\sum_j\left\|\frac{A h_j}{E}\right\|,       \tag{1}
\]
where \(\|x\|\) is distance to the nearest integer. This uses
exact divisibility by the simple roots. It permits arbitrary
branching and does not require the lowest dyadic terms to survive,
nor does \(A\) have to divide \(E\). In terms of the deficit
\(d=E-H\), it implies
\[
 d+C\log_p3 \ \ge\ \frac EA
       \left(1-\sum_j\left\|\frac{A h_j}{E}\right\|\right). \tag{2}
\]
A direct repeated output gives extra weight on the right of (2)
through the replacement of \(E\) by \(\log_p Z\) in (1).

## Proof by removing the \(p\)-part of a resultant

Choose arbitrary nonnegative integers \(k_j\), and put
\(\delta_j=h_j-Ek_j/A\). In the recurrence for the \(i\)-th tree,
replace its \(j\)-th self return \(p^{h_j}\) by
\(p^{h_j}X^{k_j}\). Keep all other transfers fixed. This gives
an integer polynomial \(F_i\) with \(F_i(1)=z_i\) and
\(F_i\equiv1\bmod2\). Set
\[
 G(X)=p^E X^A+1.
\]
At \(X=1\) the reductions of both polynomials vanish modulo
\(z_i\). Thus the integer \(T_i=\operatorname{Res}(G,F_i)\) is
divisible by \(z_i\). It is odd and nonzero because \(G\) reduces
to a monic polynomial modulo 2 and \(F_i\) reduces to 1.
The degree-drop issue for \(F_i\) does not affect the resultant
modulo 2, by the root formula with \(G\) having odd leading
coefficient.

Write \(C_i\) for the cost and \(D_i\) for the other repeated
output of the tree. Before substituting the monomials, expand
the root recurrence as a polynomial in the independent
self-return markers. The sum of the absolute coefficients
is at most \(3^{C_i}D_i\). At each vertex the dyadic multiplier
and the other repeated powers multiply the child coefficient
norms, with an additional one from subtracting one in the
recurrence. This gives the bound by induction using
\(2^c+1\le3^c\). Each marker occurs at most once in a monomial.

Let \(m_i\) and \(M_i\) be the least and greatest of the sums
\(\sum_{j\in J}\delta_j\) over marker subsets \(J\) that occur
in this expansion. At a complex root \(\xi\) of \(G\), the
magnitude of \(p^{h_j}\xi^{k_j}\) is \(p^{\delta_j}\).
At a root in \(\overline{\mathbb Q}_p\) its valuation is also
\(\delta_j\), since in the respective absolute values \(\xi\)
has magnitude \(p^{-E/A}\) and valuation \(-E/A\).
Consequently
\[
 \begin{aligned}
 \log |T_i| &\le E\deg(F_i)\log p+
        A(C_i\log3+\log D_i+M_i\log p),\\
 v_p(T_i) &\ge E\deg(F_i)+A m_i.
 \end{aligned}
\]
The shared term \(E\deg(F_i)\) comes from the leading
coefficient of \(G\) in the root formula. Remove the entire
\(p\)-part of the nonzero integer \(T_i\). This removes none
of its factor \(z_i\), since \(z_i\ne p\), and cancels that
shared term from the upper bound. Thus
\[
 \log z_i\le A\bigl(C_i\log3+\log D_i+(M_i-m_i)\log p\bigr).
\]

Multiply over the roots and use \(Z\ge p^H D\), which follows
by cancelling simple rows in the product of the exact successor
equations. This gives the stronger form of (1) with
\(\sum_i(M_i-m_i)\) in place of its final term.
The range is at most \(\sum_j|\delta_j|\), since every monomial
uses just a subset of the markers. Choosing each \(k_j\) to be
the nearest integer to \(Ah_j/E\) yields (1).
One may also choose different scales at different roots and
sum the individual inequalities. Empty trees and constant
polynomials satisfy the same estimates.

## What the choices of scale test

When \(A=E/u\) with \(u\) a power of two dividing \(E\), (1)
charges the distance of each \(h_j\) to a multiple of \(u\).
If all are divisible by \(u\), it recovers the earlier
whole-layer bound that used the absence of a low collision
to force that divisibility. Here a collection of exceptions
is charged only for its rounding distances. This includes
exponents just below a multiple of \(u\).

The scales with odd denominators give genuinely different
constraints. As a normalised profile, three equal shares of
\(1/3\) have \(\sum_j\|2^k h_j/E\|=1\) for every \(k\)
and escape all dyadic scales in (2). The scale \(A=3\) has sum
zero. More generally, if the transfer exponents are all close
to multiples of \(E/A\) in the sense that their total absolute
rounding error is at most \(\eta E/A\), then
\[
 d\ge (1-\eta)E/A-C\log_p3.
\]
This test is independent of the number of sites and applies
to many different shares of the same denominator. It can force
a deficit proportional to \(E\) even at growing width when
\(A\) is fixed, \(\eta<1\) stays bounded away from one, and
\(C=o(E)\).

For \(A=1\), since \(H\le E\), the rounding sum can be
written as \(H-\sum_j(2h_j-E)_+\) in exponent units.
Equation (1) therefore gives
\[
 \sum_j(2h_j-E)_+\le C\log_p3.
\]
In particular no single return site can exceed \(E/2\) by
more than \(C\log_p3/2\), regardless of the positions of
the other sites or the bases to which they send.

## A profile that passes the scale tests

The residue term alone cannot force a positive fraction of \(E\)
to remain unreturned. For \(E=2^t\) take the formal exponents
\(h_i=E/2^i\), \(1\le i\le t\), whose deficit is one. For every
positive integer \(A\), the infinite sum
\(\sum_{i\ge1}\|A/2^i\|\) is at least one.
Indeed its term at \(i=v_2(A)+1\) is \(1/2\), and each later
term is at least half the previous one, by
\(\|2x\|\le2\|x\|\). The tail beyond \(t\) is at most \(A/E\).
Therefore the right side of (2) is at most one at every scale.
Truncating earlier gives the same conclusion with the
corresponding larger deficit. Splitting any exponent into
smaller positive pieces only increases the sum of distances,
by the triangle inequality for distance modulo one.

These are exponent profiles only. In particular they assert
neither primality of the supporting rows nor the exact source
factorisation. A family with increasing width and no rational-scale
clustering still needs a different argument.

The [exact replay](erdos1052-rational-scale-returns.py)
checks prime divisibility after removal of the \(p\)-part,
including both cancelling and non-cancelling local layers.
