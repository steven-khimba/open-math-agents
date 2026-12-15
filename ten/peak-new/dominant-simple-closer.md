# The dominant simple closer: restrictions and surviving supplier

Status: exact paper deductions and an independent review of
[`ten/growth/README.md`](../growth/README.md).  The growth theorem is sound
and gives a power saving for a bounded number of repeated bases.  A local
repeated-supplier construction shows why it does not yet eliminate the
dominant simple closer at unrestricted repeated width.

## Exact closing equations

Suppose a simple row `p` is the first row making the prefix closed.  Write
the preceding reduced half abundance as

\[
             \frac{2^s p}{O},\qquad d=O-2^s p,
\]

and the next closed defect as `f`.  In the adjacent-cut notation one has
`B=p`, `W=G=1`, and

\[
 p+1=2^tD,qquad d=2^s+Df.                            \tag{1}
\]

Thus, if `d,f<=M`,

\[
             2^s<M,qquad D\le M,qquad p=2^tD-1.    \tag{2}
\]

In the hypothetical `M=O(a)` sequence isolated by the linear theorem, the
closed suffix after this row has cost `o(a)`, while `s=O(log a)`.  Hence

\[
             t=a-o(a),qquad p\ge2^{a-o(a)}.          \tag{3}
\]

The explicit entry inequality also gives `k=log_2 a+O(1)` preceding rows
and only `O(1)` of them have dyadic cost greater than one.

## A repeated supplier has odd exponent

Assume the simple column at `p` is supplied directly by a repeated row
`q^e`, so `p | q^e+1`.  Let the order of `q` modulo `p` be `2h`.  Then
`h|e` and `e/h` is odd.  For `t>=3`, equation (2) gives `p=7 mod 8`, hence

\[
             v_2(p-1)=1.

\]

Since `2h | p-1`, `h` is odd, and therefore `e` is odd.  In particular
`e>=3`, and the repeated row's dyadic cost is `v_2(q+1)`.  Moreover

\[
 h\mid\frac{p-1}{2}=2^{t-1}D-1,qquad
 \left(\frac q p\right)=-1.                          \tag{4}

\]

The second assertion follows because `(p-1)/(2h)` is odd.  Quadratic
reciprocity then gives

\[
 \left(\frac p q\right)=
 \begin{cases}
 -1,&q=1\pmod4,\\
 +1,&q=3\pmod4.
 \end{cases}                                         \tag{5}

\]

These are useful exact progression screens, but they do not bound `t`.

There is also a receiver-count restriction.  For every divisor `m>1` of
the odd exponent `e`, Zsigmondy's theorem supplies a primitive prime divisor
of `q^(2m)-1`; it has order `2m` and divides `q^m+1`, hence `q^e+1`.
Different `m` give different receiver primes.  All occur among the closed
set of `k+1` rows.  Consequently

\[
             \tau(e)-1\le k.                         \tag{6}

\]

Thus a polynomially bounded base `q` forces
`e=Omega(a/log a)` by (3), while (6) forces that large exponent to have few
divisors.  A large prime exponent survives both restrictions.

## Why the Mersenne endpoint survives locally

The extreme case `D=1` is not eliminated by local order or size arguments.
Let

\[
             p=2^t-1

\]

be a Mersenne prime with odd `t>=3`.  Then `p=1 mod 6`, so the cyclic group
modulo `p` has an element `u` of order six.  Of the `p` lifts of `u` modulo
`p^2`, exactly one satisfies `z^3=-1 mod p^2`, because the derivative
`3u^2` is nonzero modulo `p`.  Choose any other lift and combine it by CRT
with `z=1 mod 4`.  Dirichlet's theorem supplies infinitely many primes `q`
in the resulting class modulo `4p^2`.  Every such prime satisfies

\[
 q=1\pmod4,qquad v_p(q^3+1)=1.                       \tag{7}

\]

Hence the cost-one repeated cube `q^3` supplies exactly the one copy needed
by the simple Mersenne row `p`.  Two small exact controls are

```text
17^3 + 1 = 2 * 3^3 * 7 * 13,
37^3 + 1 = 2 * 19 * 31 * 43.
```

This construction does not close the other receiver columns and is not a
unitary-perfect family.  It proves that the dominant Mersenne closer cannot
be excluded merely from the size of `p`, its near-total dyadic cost, the
oddness of the repeated exponent, or exact-once supply at `p`.

## Independent check of the growth penalty

The finite argument in [`ten/growth/README.md`](../growth/README.md) is
valid.  The key points checked independently are:

1. The reciprocal-tail inequality gives the claimed group and
   `H_(j+i) <= (i+1)H_j+i(i+1)`.
2. A good singleton gives `log_2 E_j <= epsilon H_j+2` for the *raw*
   shortfall.  Both displayed gcd divisibilities follow from the exact raw
   update `E_j x=U_j+E_(j+1)`.
3. After sorting, no later simple row can receive an odd factor of `x+1`,
   because its base exceeds `x`, whereas every odd factor of `x+1` is below
   `x`.  Once the earlier-row output is removed, the only destinations are
   the repeated bases and the closing row `p`.
4. Reusing one destination in two good additions would put both large
   packets in the gcd of their successors.  The raw-defect gcd bound rules
   this out with more than the stated constant margin.
5. The run count and final word estimate correctly give

\[
 a\ll M^{5/8}+(\log(2M))^2M^{1-\epsilon/(4L)},
 \quad L=r+3,
 \quad \epsilon=(256L2^L)^{-1}.                      \tag{8}

\]

It follows that an unbounded `M=O(a)` family with a dominant simple closer
must have

\[
             r\ge(1-o(1))\log_2\log_2 a.             \tag{9}

\]

This is a genuine quantitative restriction.  It is not a complete
elimination because repeated width may grow, and equations (6)--(7) show
that neither the direct supplier exponent nor local multiplicative order
currently supplies a uniform bound for that width.

## Remaining target

To eliminate the dominant simple closer, combine (9) with a theorem that
prices growing repeated width in dyadic cost or abundance.  A uniform cap
on repeated receiver exponents would suffice, as would a result forcing a
positive fraction of the receivers in (6) to be simple.  The existing
shared-capacity ledger permits unbounded exponent at each repeated base and
therefore does not provide this step.
