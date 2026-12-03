# Large open shifts require separate components with small leaves

Take a numerical cut \(F\) of an ordinary supplier
forest at \(Y=2^x\) under a fixed odd core \(q^e\).
The whole forest may be a finite binomial packet
with bounded odd denominator and gain below 2,
or an infinite forest of fixed rational gain.

Mark any nonempty collection of its terminal
components. Each marked terminal \(p_i\) has a
representation
\[
                p_i=Q_i2^{k_i}-R_i,\qquad
                Q_i,R_i>0,\quad R_i\le2^{k_i-1}.
\]
Put \(K=\min k_i\) and \(J=\sum_i\log_2(Q_i R_i)\).
Discard any unmarked whole cut components whose
least leaf exceeds \(2^l\), where \(l\le x\), and
call the remaining downward cut \(F'\).
Suppose \(K\to\infty\), \(B_{F'}=O(K)\), and
\(J=o(K)\). The dyadic span \(B_{\mathrm{unmarked}}\)
of the **unmarked components that still remain in
\(F'\)** satisfies
\[
 B_{\mathrm{unmarked}}\ge
          \min\{l,\ x-\log_2(x+1)\}-O(J+1).
\tag{1}
\]
There is no bound on the number, width, or size
of the discarded components. In particular,
if all unmarked components have least leaf
above \(2^l\) and \(l/(J+1)\to\infty\), the
marked configuration is impossible.

## Proof

Removing the chosen components changes the
log gain by \(O_e(2^{-l})\), regardless of
how many components are discarded. Indeed their
neutral leaves have distinct Mersenne exponents
and their charged leaves number at most \(e\).
Covering each vertex by an upward path from a
leaf bounds its contribution by the geometric
reciprocal sum from that leaf. The original
[numerical-cut tail](limit-abundance.txt) costs
\(O_e((1+x)2^{-x})\), so the entire log gain
still missing from \(F'\) lies below
\[
                  O_e(2^{-l}+(1+x)2^{-x}).
\tag{2}
\]

In \(F'\), the exact normalized deficit \(D\)
and exponent \(B=B_{F'}+O(1)\) are those of
the [positive terminal fold argument](positive-terminal-folds.md#contracted-subtrees-and-arbitrary-positive-dyadic-defects).
The proof of its algebraic bound uses only a
downward cut. Thus \(B_{F'}=O(K)\) and \(J=o(K)\)
give
\[
\log_2D\ge \sum_i k_i-O(J+1).
\]
The number of marks is automatically bounded:
their distinct subtrees consume at least
\(\sum_i(k_i-O(1))\) dyadic bits by cancellation,
and their total core charge is fixed. At a proper
cut the exact log gain is at least \(cD2^{-B}\).
At a whole finite cut the deficit would be 1,
contrary to the same lower bound for large \(K\).
Using (2) now gives
\[
 B_{F'}\ge
 \sum_i k_i+\min\{l,\ x-\log_2(x+1)\}-O(J+1).
\]

The marked components themselves spend at most
\(\sum_i k_i+O(J+1)\) bits. To see this, write
their exact cancellation identity as
\(2^{B_i}q^{J_i}=p_i\rho_i\). Since the whole
gain is bounded, \(\sum_i\log_2\rho_i=O(1)\);
also \(\log_2p_i\le k_i+\log_2Q_i\).
Subtracting their span proves (1).

## An immediate consequence

The hypothesis does not require the marked
subtrees to have large leaves. In particular
take one terminal \(p=Q2^k-1\) with
\(\log_2Q=o(l)\) and \(k\to\infty\). If its
component contains every ordinary leaf below
\(2^l\) in the numerical cut, discard every
other component. The remaining cut has span
\(O(k)\) whenever \(\log_2 Q=o(l)\) and \(l=O(k)\).
If also \(l\to\infty\) and
\(l\le x-\log_2(x+1)\), (1) is a contradiction.
Thus even when the high-shift component itself
contains small leaves, another small-leaf
component is needed in the cut. The conclusion
allows arbitrarily many additional spectator
components.

Equivalently, let \(L\) be the least leaf of any
other component of the numerical cut, or \(+\infty\)
if none exists. With constants depending only on
the packet parameters and the rational target when
applicable, a marked \(p=Q2^k-1\) in fact satisfies
\[
 Q\ \gg\
 \left(L^{-1}+(x+1)2^{-x}+2^{-E}\right)^{-1}
\tag{3}
\]
for sufficiently large \(k\). Omit \(2^{-E}\)
in the infinite rational case. In particular, at
the numerical cut \(Y=p\), one has \(L\ll Q\)
as soon as \(2^k/(1+\log_2p)\) is sufficiently
large. With no other component present, the
same comparison forces \(2^k=O(1+\log_2p)\).
This allows all other components to be arbitrarily
large and to have arbitrarily many leaves.

## A direct rational grid for the sharper bound

Let \(\Gamma\) be the total rational gain in the
infinite case. In the finite binomial case let
\(\Gamma=\rho(\mathrm{packet})(1+2^{-E})\).
It is a rational with bounded denominator:
ordinary cancellation writes it as a bounded
core factor times \(M2^{B_{\rm packet}-E}\).
The total gain bounds and the fixed core bound
\(B_{\rm packet}-E\) on both sides.

Retain only the component at \(p=Q2^k-1\), with
span \(B_p\) and charge \(J_p\). Its exact gain
\(\rho_p\) exceeds the rational
\[
                  V=\frac{2^{B_p-k}q^{J_p}}{Q},
\]
since
\(\rho_p-V=\rho_p/(Q2^k)\). Also
\(B_p\ge k\), so the reduced denominator of \(V\)
divides \(Q\). Thus \(\Gamma-V\ge1/(cQ)\)
where \(c\) is the bounded denominator of \(\Gamma\).
All omitted components have least leaf at least
\(L\), or have vertices above \(Y\), hence
\(\Gamma-\rho_p\ll L^{-1}+(x+1)2^{-x}+2^{-E}\)
as in (2). Multiplying by \(Q\) and subtracting the
error \(\rho_p2^{-k}\) proves (3). At \(Y=p\),
the finite error also satisfies \(Q2^{-E}=O(2^{-k})\),
since \(p\le2^E+1\).

More generally, for any number of marked terminal
components in \(F'\), let \(U\) be the product
of unmarked terminals of \(F'\), and put
\(G=\prod_i Q_i\), \(d_i=R_i/(Q_i2^{k_i})\).
If \(\sum_i k_i\le B_{F'}\), rounding the marked
labels up to \(Q_i2^{k_i}\) gives a rational
\(V\) of denominator dividing \(UG\). Its
separation from \(\Gamma\) gives the exact
comparison
\[
 \frac{1}{cUG}\ \le\
       \Gamma-\rho(F')+\rho(F')\sum_i d_i .
\]
Here \(V=\rho(F')\prod_i(1-d_i)<\rho(F')\)
and \(1-\prod_i(1-d_i)\le\sum_i d_i\).
This is a low-precision variant of the fold
argument that imposes no bound on the number of
marked components or the dyadic span of the cut.

For example, set \(K=\min_i k_i\) and
\(W=\sum_i R_i/Q_i\). The previous inequality
implies
\[
 \log_2(UG)\ \ge\
 \min\{l,\ x-\log_2(x+1),\ E,\ K-\log_2 W\}-O(1).
\]
Ignore \(l\) when no components were discarded,
and ignore \(E\) in the infinite case. If every
terminal is marked, \(U=1\). Hence if all the
marked labels have \(K\to\infty\), \(W=2^{o(K)}\),
and the cutoff retains precision \(K-o(K)\),
their odd parts must satisfy
\(\sum_i\log_2 Q_i\ge K-o(K)\).
This last restriction allows the number of
terminals and the ratio \(B_{F'}/K\) to grow.
