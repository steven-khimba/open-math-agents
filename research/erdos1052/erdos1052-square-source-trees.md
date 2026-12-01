# Cost bounds for branching square sources with one receiving base

Start at a square physical row of a unitary perfect number. Follow its
simple descendants, stopping where copies are sent to repeated bases.
Each successive factor on a simple column belongs to at most one row,
so this gives a rooted tree of physical rows. At a row \(w\), introduce
a terminal leaf for its product of odd factors sent to repeated bases,
when this product exceeds one. Any leaf reached by a purely dyadic
successor has terminal value one. At every physical node the recurrence
is \(w=2^{c_w}\prod_j w_j-1\), with \(c_w=v_2(w+1)\ge1\) and the
product over its children, including a terminal value when present.

**Theorem.** Fix the number \(r\) of terminal leaves and \(0<\eta\le1\).
Suppose all terminal values are powers \(D_i=Q^{u_i}\) of the same odd
integer \(Q>1\), with \(\eta U\le u_i\le U=\max_j u_j\). Write
\(C=\sum_w c_w\). Then
\[
 U\log Q\ll_{r,Q,\eta} C+1.
 \tag{1}
\]
The constant may be ineffective. If \(2^C\prod_i D_i\) is itself a
square, the bound is elementary and **uniform in \(Q\)**. This covers
varying receiving primes, for example when all terminal multiplicities
and the total cost are even. The source prime may vary in either case.
The leaves here are copies sent to repeated bases, so the hypotheses
exclude purely dyadic leaves and branches ending at other receivers.

Each node is smaller than its multiplier times the product of its
children. Thus the log size of the square source is at most
\(C\log2+\sum_i\log D_i\), which by (1) is \(O(C+1)\). Distinct
repeated sources have disjoint simple descendant sets because simple
rows have unique suppliers. Consequently the sum of the log sizes of
the square sources covered by (1) is \(O(a+1)\) when the hypotheses
hold uniformly and \(a=v_2(n)\). The same statement with a uniform
constant for moving receiving primes holds in the square leading case.
For exactly two arms, there is also a
[more precise bound on shared terminal factors](erdos1052-square-source-two-arms.md).

## The polynomial from a tree

In place of its actual value, substitute \(d_i z^{k_i}\) at terminal
leaf \(i\), where \(d_i,k_i\ge1\) are integers. Let \(F(z)\) be the
integer polynomial at the root. Its degree and leading coefficient are
\[
 k=\sum_i k_i,\qquad L=2^C\prod_i d_i.
\]
The polynomial before substitution is affine separately in each
terminal value, by the recurrence on disjoint subtrees. Thus the
exponents occurring in \(F\) are subset sums of the \(k_i\). Writing
\(h=\min_i k_i\), every nonleading exponent is at most \(k-h\), and
there are at most \(2^r-1\) nonleading terms.

All coefficients of \(F/L\) are uniformly bounded in terms of \(r\).
To see this, collapse each unbranched stretch into \(x\mapsto Bx-K\)
with \(0<K<B\), as in the
[unbranched formula](erdos1052-square-source-path-cost.md#the-exact-path-equation).
An affine stretch followed by a fork combines into
\(B\prod_j F_j-K\) with \(0<K<B\). Normalising by its leading
coefficient gives the product of the normalised child polynomials
minus a constant of absolute value at most one. A collapsed leaf has
coefficient sum at most two. Induction at a fork with \(s\ge2\) children
and terminal counts \(r_j\) bounds the absolute coefficient sum by
\(\prod_j 3^{2r_j-1}+1\le3^{2r-1}\), where \(r=\sum_j r_j\).
Also \(F\) has a simple positive root. Each nonconstant subtree is
positive and strictly increasing above its largest nonnegative root.
At a fork, the product of child values vanishes at the greatest of
those roots, then increases strictly to infinity. Subtracting the
positive constant produces a new root strictly above it, with positive
derivative. An affine stretch obeys the same argument. The initial
monomials have their nonnegative root at zero, and the same induction
starts there using their strict increase on positive arguments.

## Sparse square-root approximation

Hold the \(k_i\) fixed and assume \(k/h\) is bounded. Suppose \(F(M)=X^2\)
for positive integers \(M,X\). Put \(b=\lfloor k/2\rfloor\),
\(\rho=k-2b\), and \(t=\lceil k/(2h)\rceil\). Let
\(R(z)\) be the polynomial obtained by truncating the binomial series
for \(z^b\sqrt{F(z)/(Lz^k)}\) after order \(t\) and dropping negative
powers of \(z\). The first correction inside the square root is
\(O_r(z^{-h})\). Consequently
\[
 \frac{X}{\sqrt{L M^\rho}}=R(M)+O_{r,t}(1/M).
 \tag{2}
\]
The polynomial \(R\) is monic of degree \(b\) and has a bounded
number \(J=J(r,t)\) of nonzero coefficients, each bounded in terms of
\(r,t\). These bounds are independent of the magnitudes of the
\(k_i\). Indeed, each of the \(t\) powers in the truncation multiplies
at most \(2^r-1\) monomials at a time. The denominators of the
coefficients divide \(A=(2t)!L^t\), since the normalised coefficients of
\(F\) have denominator dividing \(L\).

Write \(L M^\rho=dB^2\) with \(d\) squarefree. There is an exponent
\(K=K(r,t)\), independent of the magnitudes of the \(k_i\), for which
\[
 M\ll L^K
 \tag{3}
\]
in either of two settings. The first is \(d=1\), with arbitrary prime
support. The second requires \(L,M\) supported on a fixed set of
primes. In the second setting the implicit constant can depend on
that set and the fixed \(k_i\).

For \(d=1\), the numbers \(AX\) and \(ABR(M)\) are integers.
Equation (2) makes their difference \(O_r(AB/M)\), which tends to zero
along a sequence with \(M/L^K\to\infty\) if \(K>2t+1\). Thus they
would be equal for sufficiently large members. But
\(F(z)-Lz^\rho R(z)^2\) is a nonzero polynomial, since \(F\) has a
simple positive root. Clearing denominators by \(A^2\) gives an
integer polynomial with coefficient bound \(O_{r,t}(LA^2)\).
The elementary root bound gives \(M\ll_{r,t}L^{2t+1}\), a
contradiction.

In the fixed-support case we may now assume \(d>1\) and pass to a
fixed \(d\) and a fixed set of exponents \(j\) of the nonzero
coefficients \(b_j\) of \(R(z)\). Put \(Z_j=AB b_j M^j\) and
\(Y=AX\). Apply the
[archimedean and p-adic Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)
to these integers using the unnormalised product of local absolute
values. At infinity use the forms
\(Y-\sqrt d\sum_j Z_j\) and the coordinates \(Z_j\). At the finite
places of the fixed support, enlarged by the primes of \((2t)!\),
use the coordinate forms. Each \(Z_j\) contains the smooth factor
\(BM^j\) and \(Y\) contains the smooth factor \(A\). Cancelling their
finite absolute values against the real estimates from (2) bounds the
product of all the forms by
\[
 O_{r,t}(A^J B/M)\ll_{r,t} L^{tJ+1/2}M^{-1/2}.
\]
Take, for example, \(K=4(tJ+2)\). If \(M/L^K\to\infty\), the product
is \(O(M^{-1/4})\), while the maximum coordinate is at most a fixed
power of \(M\) because the \(k_i\) are fixed. The Subspace Theorem
therefore gives finitely many proper rational subspaces containing
these vectors beyond a finite initial segment. If using the form over
a number field, intersect its exceptional subspaces with the rational
space.

On any one such subspace, divide its equation by the leading
coordinate \(ABM^b\). By (2), \(Y/(ABM^b)\to\sqrt d\), and the
coordinates of lower degree tend to zero in this normalisation.
Irrationality of \(\sqrt d\) makes the coefficients of \(Y\) and of
the leading coordinate zero. A relation between the remaining
coordinates is also impossible. The coefficient \(b_j\) of the
highest degree present is either zero or at least \(1/A\) in absolute
value, and we omitted zero coefficients. It dominates the lower
degrees because \(A/M\to0\). This proves (3).

## Selecting the integer growth rates

Suppose (1) fails along a sequence, so \(C+1=o(U\log Q)\). If \(U\)
stays bounded, pass to fixed \(u_i\) and choose \(M=Q\), \(d_i=1\) and
\(k_i=u_i\). Then \(\log L=o(\log M)\) and (3) contradicts the
sequence. This case is only needed when \(Q\) is allowed to vary.

Otherwise pass to \(U\to\infty\) and \(u_i/U\to\alpha_i\in[\eta,1]\).
By simultaneous rational approximation, choose a large positive
integer \(v\) with \(\lvert v\alpha_i-k_i\rvert<\xi\) for integers
\(k_i\), where \(\xi>0\) can be arbitrarily small. Then
\(\max k_i/\min k_i\le2/\eta\). Set \(m=\min_i\lfloor u_i/k_i\rfloor\),
\(M=Q^m\), and \(d_i=Q^{u_i-k_i m}\). If
\(\lambda=\min_i\alpha_i/k_i\), then \(m/U\to\lambda\). Write
\(\lambda=(1+\theta)/v\) with
\(\lvert\theta\rvert\le\xi/\min_i k_i\). It follows that
\(0\le\alpha_i/\lambda-k_i\ll_\eta\xi\), and hence
\[
 \frac{\log L}{\log M}
 =\frac{C\log2}{m\log Q}+\sum_i\frac{u_i-k_i m}{m}
 \le O_{r,\eta}(\xi)+o(1).
\]
The value of \(t\), and therefore the power \(K\) in (3), is bounded
in terms of \(r,\eta\) independently of the accuracy of this
approximation. Choose \(\xi\) small enough that the last ratio is
eventually below \(1/(2K)\). Then \(M/L^K\to\infty\), contradicting
(3). For fixed \(Q\), the support condition is automatic. In the
uniform case, the leading square condition is exactly \(d=1\), since
\(L M^k=2^C\prod_i D_i\). This proves the claimed theorem.

## Arbitrary terminal sizes at a fixed source and fixed support

When the source base \(p\) and the set of terminal primes \(S\) are
both fixed, there is a simpler cost bound for a bounded number \(r\)
of terminal leaves, even when the source exponent is odd. The
individual \(D_i\) can use any combination of primes in \(S\) and have
arbitrarily unequal sizes. Terminal values one are allowed. Then
\[
 \max_i \log D_i\ll_{p,S,r} C+1,
 \qquad \log(p^{e_p})\ll_{p,S,r} C+1.
\]

Suppose instead that \(T=\max_i\log D_i\) grows with \(C+1=o(T)\).
Pass to a subsequence so each \(\log D_i/T\) converges. Call the
terminal variables with positive limiting ratio large, and freeze
the other terminal variables at their actual values. The large set
is nonempty. Let \(H\) be the product of those large values. The
multiaffine root polynomial in the large variables has a leading
monomial \(A H\) with positive integer coefficient \(A\). Each
subtree with no large leaf is now a positive constant, and each
physical row with a large descendant is strictly below its own
leading monomial, by induction using the positive product and
the subtracted one. Thus \(p^{e_p}=A H-B\) with \(B>0\).

The coefficient bound for the collapsed tree, before the small
values are substituted, bounds the resulting coefficient sum by
\(3^{2r-1}2^C\prod_{\mathrm{small}}D_i=\exp(o(T))\). Every term
in \(B\) omits at least one large variable, whose logarithm is at
least a fixed positive multiple of \(T\). Hence \(A=\exp(o(T))\)
and \(B/H\) is bounded by a negative fixed power of \(H\).

Apply the Subspace Theorem to \((p^{e_p},AH)\), with difference
and first coordinate at infinity and coordinate forms at the finite
places of \(S\cup\{p\}\). The smooth factors \(p^{e_p},H\) cancel
against the real product and leave at most \(B/H\). Thus on an
infinite subsequence the two coordinates have fixed rational ratio.
Since the ratio tends to one it must be one, contradicting \(B>0\).
The bound on the source follows from \(p^{e_p}<2^C\prod_iD_i\).
