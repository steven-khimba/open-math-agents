# A nearly quadratic normalised budget at an odd prime-power index

Fix an odd prime \(\ell\) and a positive integer \(u\)
coprime to \(\ell\). Write \(g=\ell^j\), \(a=2ug\),
and \(\kappa=a/\ell\). Let \(M=2^{v_2(a)}\).
Call an odd row high if its base is 1 modulo \(2Mg\)
and does not divide \(2^\kappa+1\). This removes
old seed primes even when they happen to lie in the
high congruence class. Let \(D\) be the odd product
paid from high to low, \(I\) its reverse, and \(C_L\)
the total dyadic cost of low odd rows.

Put \(b'=C_L-1-\kappa\) and \(Q=2^{\max(b',0)}I\).
For every fixed \(\eta>0\), for all sufficiently large
\(j\), a unitary perfect number with \(Q\le g^{2-\eta}\)
must satisfy one of the following exact relations:

1. \(b'=0\), \(D=I=1\), and the low rows together with
   \(2^\kappa\) form a smaller unitary perfect number.
2. There is a nontrivial return \(I>1\) and either
   \[
   \gamma(D-1)=2^{b'}(I-1),\quad b'\ge0,\quad
   \gamma=\ell,\quad 2^{b'}<\gamma,
   \]
   or
   \[
   I-1=\gamma 2^{-b'}(D-1),\quad b'<0.
   \]
   Here \(\gamma=\ell\) if \(\ell\mid 2^\kappa+1\),
   and \(\gamma=1\) otherwise.

In particular, with no return \(I=1\), every case
other than descent has \(b'>(2-\eta)\log_2 g\) for
all sufficiently large \(j\). The bound is asymptotic
and uses the Subspace Theorem.

## Normalising away the old seed

Every binary seed prime not dividing \(2^\kappa+1\)
has order for 2 with dyadic part \(2M\) and odd part
divisible by \(g\). It is therefore high. LTE shows
that the total old seed contribution to the low rows
is exactly \(\gamma(2^\kappa+1)\): the only possible
lift from the odd multiplier \(\ell\) is at \(\ell\)
itself. The low rows are nonempty because the high
abundance tends to 1 by the harmonic bound from the
spacing \(2Mg\) between high bases.

The cut identity and the high abundance give
\[
\gamma D=2^{b'}I(1+\epsilon),\qquad
1+\epsilon=\frac{(1+2^{-a})A(H)}{1+2^{-\kappa}},
\qquad -2^{-\kappa}<\epsilon\ll_{u,\ell}\log g/g.
\]
Use high-base spacing and the bound of \(a+1\) on
the number of odd rows for the upper estimate.
Each high row costs one and its odd successor
is 1 modulo \(Mg\), as are the parts sent high.
Thus \(D\equiv I\equiv1\bmod g\).

For \(b'\ge0\), set \(T=2^{b'}\) and
\(k=\gamma D-TI\); then \(T+k-\gamma\equiv0\bmod g\).
For \(b'<0\), set \(T=2^{-b'}\) and
\(k=\gamma TD-I\); then \(\gamma T-k-1\equiv0\bmod g\).
In both cases \(T\ll Q\), since in the latter case
\(\gamma TD=I(1+\epsilon)\). Also
\[
|k|\ll Q\log g/g\ll g^{1-\eta/2}.
\]
The lower estimate on \(\epsilon\) implies \(k\ge0\)
for large \(j\), as \(Q2^{-\kappa}<1\).
If \(k=0\) the negative branch is impossible by
parity, and the nonnegative branch gives \(T=1\).
Then \(\gamma D=I\) and disjoint high and low prime
supports imply \(\gamma=D=I=1\).

## The small budget forces an exact affine relation

Use the [\(p\)-adic Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf#page=24)
at places \(\infty,2,\ell\). For \(k>0\), take
\((T,k,1)\), coordinate forms at \(\infty,2\), and
at \(\ell\) take the relevant congruence form and
the first and third coordinate forms. These three
forms are independent since the second coordinate
has nonzero coefficient in the congruence.
Their product of absolute values over the three
places is at most \(k/g\), using \(T|T|_2=1\).
This is a fixed negative power of the height, since
\(T,k\ll g^2\). Thus the triples lie in finitely
many proper rational subspaces.

On a subspace with unbounded \(T\), its linear
relation gives \(k=\rho T+\sigma\) for fixed rationals.
Substitute this into the congruence and apply the
two-dimensional Subspace Theorem to \((T,1)\), again
using coordinate forms at \(\infty,2\) and the
resulting affine form and the second coordinate at
\(\ell\). A nonzero coefficient of \(T\) would give
independent forms with product \(O(g^{-1})\), hence
finitely many values of \(T\). If the coefficient
is zero but the constant is nonzero, its valuation
is bounded. Therefore the affine form vanishes
identically on any remaining unbounded sequence.
If \(T\) is bounded instead, the congruence itself
is an equality because \(k=o(g)\).

For \(b'\ge0\) this gives \(k=\gamma-T\);
for \(b'<0\) it gives \(k=\gamma T-1\).
Rearranging gives the two asserted relations.
If \(k>0\) and \(I=1\), either relation forces \(D=1\);
the normalised cut then has \(1+\epsilon=\gamma/2^{b'}\),
which tends to 1 only for \(\gamma=1,b'=0\), a
contradiction. Finally when \(b'=0\) and
\(\gamma=D=I=1\), the low cut is the exact abundance
identity for the low rows with binary row \(2^\kappa\).
