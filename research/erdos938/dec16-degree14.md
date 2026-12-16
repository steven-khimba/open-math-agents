# Composite cover degree 14 is excluded

## Result and scope

Assume the homogeneous binary radical inequality used in
[`covers.md`](covers.md), and consider a fixed algebraic intruder component in
the actual (D=23) Pell conic.  In the minimal parametrisation of
[`small-covers.md`](small-covers.md), its degree (n) cannot equal (14).

This closes one concrete composite degree.  It does not exclude other
composite degrees, a witness varying outside every fixed algebraic relation,
or solve Erdős 938.

## Why the finite calculation is exhaustive

For (n=14), [`outside.md`](outside.md) proves that every root of the two
factors is a (23)-adic unit.  As (23\nmid 2n), the normalisation in
`small-covers.md` applies.  If

\[
 W=F^2D^3,\qquad 2\deg F+3\deg D=4n,
\]

then the odd-part degree (d=\deg D) is even.  The already proved (d=0,2)
exclusions leave precisely

\[
 d\in\{4,6,8,10,12,14,16,18\}.
\]

Conjugation reverses the reductions of (F,D), up to their prescribed
signs.  The logarithmic-derivative recurrence in `residue_covers.py`
therefore enumerates every possible pair over \(\mathbf F_{23}\), imposing
both coefficient gaps of (W).  The degree-14 run finds seven pairs:

\[
\begin{array}{c|rrrrrrrr}
d&4&6&8&10&12&14&16&18\\ \hline
\#&4&0&1&0&0&2&0&0.
\end{array}
\]

The new checker independently multiplies (F^2D^3), verifies every gap,
and computes the exact linearised lifting matrix over \(\mathbf F_{23}\).
Every matrix has full column rank, including variables for both leading
coefficients.  Hence two characteristic-zero lifts of the same residual pair
must agree: subtract them, divide by the least common power of (23), and
reduce to obtain a vector in the kernel.

## Eliminating the seven residual pairs

For the three pairs with (d=8) or (14), both residual factors use only
powers of (Z^8) or (Z^7), respectively.  Substitution by the corresponding
root of unity preserves the normalisation, gaps, and residual pair.  Lifting
uniqueness forces the exact factors to have the same symmetry.  After the
shift by (Z^{-2n}) that recovers (Q), all exponents then have gcd at least

\[
 \gcd(28,8)=4\quad\hbox{or}\quad\gcd(28,7)=7.
\]

This contradicts minimal parametrisation, which requires
\(\gcd(n,\operatorname{supp}Q)=1\).

For each of the four pairs with (d=4), both residual factors are reciprocal.
Reversal therefore gives another lift of the same residual pair, and lifting
uniqueness forces exact reciprocity.  Thus

\[
 Q(v)=Q(\rho^2/v),\qquad (\rho^2)^n=\eta^{-m_0}.
\]

If (e) is the gcd of the nonzero exponents of (Q), coefficient ratios give
\((\rho^2)^e\in K=\mathbf Q(\sqrt{23})\).  Minimality gives
\(\gcd(e,n)=1\), so Bézout gives \(\rho^2\in K\).  The normalisation
\(\rho\equiv1\pmod{\sqrt{23}}\) selects a positive unit power
\(\rho^2=\eta^j\).  Therefore (jn=-m_0), so (n\mid m_0).  But (m_0)
is odd on the relevant Pell orbit, whereas (n=14), a contradiction.

## Reproduction

From `erdos938` run:

```sh
python3 dec16-degree14.py > dec16-degree14.log
```

The complete enumeration takes about ninety seconds on the development
machine.  The saved log is deterministic and contains the residual counts,
all seven exact ranks, and the final classification.

## Comparison with the previous boundary

The previous ledger classified degrees at most (12) and all prime degrees
under the stated radical hypothesis, while explicitly leaving composite
degrees open.  This argument advances that boundary by excluding the first
even composite degree not covered by the low-degree classification.  It does
not provide a uniform composite-degree argument.
