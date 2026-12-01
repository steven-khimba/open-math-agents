# One-return gaps in noninitial prime-index layers

## Exponent shapes for all prime transfers

Write \(a=km\) with \(m\) odd. If the binary transfer is an odd
prime \(q\notin\{3,5\}\), then every solution has one of the
following exponent shapes:
\[
 a=2^s,\qquad a=\ell,\qquad a=2\ell ,
\]
where \(\ell\) is an odd prime. The restrictions hold
pointwise even when \(q\) varies.

- At \(k=1\), every noninitial layer
  [spends transfer](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer).
  There is only one unit, so \(m=1\) or an odd prime.
- At \(k\ge4\), the [initial layer spends transfer](erdos1052-fork-and-layer-bounds.md#pure-binary-layers-without-a-terminal-cap),
  and so does every prime-power index by the
  [negative-layer certificate](erdos1052-pure-prime-square.md).
  Thus \(m=1\).
- At \(k=2\) and \(q\notin\{3,5\}\), the initial chain
  \(5\to3\) is simple and contributes \(8/5\). A pure
  positive layer would itself contribute at least \(8/5\)
  and is therefore impossible. The only possible pure
  negative index is 3, by the
  [split-seed theorem](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2).
  So either \(m=1\), \(m\) is prime, or \(m=9\).
  At \(m=9\), the top seed is \(4033=37\cdot109\).
  The prime 109 would supply 5 if simple, so it must be
  the repeated \(q\). But 37 and 19 must then be simple,
  and \(37\to19\) also supplies 5 through \(19+1=20\).
  The initial seed already supplies simple 5.
- At \(k=2\) and \(q=3\) or 5 the initial layer already
  spends the unit. Every prime-power layer must then be
  pure. Only \(m=1\) and \(m=3\) are possible, since the
  only pure prime-power index is 3.

In the surviving odd-prime and twice-prime exponent shapes,
the noninitial prime-index layer receives the sole return.
The following bound needs no terminal cap.

## An index restriction for twice-prime exponents

If \(q>5\), \(a=2\ell\), and \(\ell\ne3\), then
\(\ell\equiv1\bmod1290240\). The initial pure chain
\(5\to3\) contributes \(8/5\). The
[low-layer split](erdos1052-semiprime-shapes.md#excluding-ell2-and-3ell-at-k2)
therefore shows that an index layer spending only one
unit must have \(\ell\equiv\pm1\bmod8\). The case
\(\ell=7\) gives the seed \(3277=29\cdot113\), both
factors 2 modulo 3. Both would have to be repeated
or they would supply a second simple 3.

For \(\ell\ge17\), put \(B'=(\ell-1)/2\) and \(z=2^{B'}\).
The divided plus half \(S_\ell^+/5\), if pure, has
abundance \((5/4)/(1+1/z+1/(2z^2))\). This is in the
pure no-3 gap \([1.245,1.252)\), so the sole unit is
spent in that half. The minus half is pure and has
abundance
\[
  A=\frac1{1-1/z+1/(2z^2)}.
\]
Every vertex is above \(z\), since \(A<1+1/(z-1)\).
Also \(1-1/z\le z\log A<1\), using the quadratic
Taylor polynomial of \(\exp(-1/z)\) for the upper
bound. If \(B'\) is odd, the Mersenne path bound
\(z\log A\le2z/[3(z-1)]\) is too small. Hence \(B'\)
is even and \(\ell\equiv1\bmod8\).

The normalized
[finite-scale certificate](erdos1052-pure-prime-square.md#what-the-first-dyadic-scales-must-contain)
applies to this half. To check its starting vertices,
without terminal \(2z-1\) the normalized path sum
is at most \(z/[3(z-1)]\). If its parent is absent
or differs from \(4z-3\), the next successor on that
path is at least \(8(2z-1)\). A multiplier 4 would
give a composite parent modulo 3, and a multiplier 6
would supply 3 below the vertex lower bound. The
terminal's contribution is at most \(z/(2z-1)\) and
the later log tail at most \(2z/(16z-10)\). Even
adding \(z/[3(z-1)]\) is too small for \(z\ge256\).
So the two compulsory vertices of that certificate
are present. Since \(4\mid B'\), the certificate
requires \(1260\mid B'\) and excludes each dyadic
part of \(B'\) from 4 through 1024. Thus
\(2048\cdot315\mid B'\), as claimed.

## The quantitative layer gap

Put $T_q=q/2^{\lfloor\log_2q\rfloor}$. For base $k=1,2$, the
simple-forest abundance in the prime-index layer is

$$
A_\ell=\operatorname{mantissa}\left(
T_q\frac{1+2^{-k}}{1+2^{-k\ell}}\right).
$$

Its limit is

$$
W_{q,k}=\operatorname{mantissa}(T_q(1+2^{-k})).
$$

Away from a dyadic boundary the normalization is constant and

$$
0<W_{q,k}-A_\ell<2^{1-k\ell}.
$$

The replay checks the boundary distance exactly. It then invokes the
existing one-return forest verifier with repeated base $q$, budget one,
and the interval
$(W_{q,k}-2^{-32},W_{q,k}+2^{-32})$. Consequently every successful
certificate excludes $k\ell\ge34$. This gives

$$
\ell\le31\quad(k=1),\qquad \ell\le13\quad(k=2).
$$

The verifier permits arbitrarily many terminals. Its primality filter
retains possible pseudoprimes, so exhaustion remains a rigorous
over-approximation.

## The growing Fermat branch

In the power-of-two branch, take $a$ beyond the fixed order of $q$,
so $q$ is not a direct seed factor. A unique simple seed root $p_3$
supplies the simple terminal 3. Remove that root and the isolated 3,
retaining all other child subtrees. The remaining forest omits 3 and
has at most one return at $q$.

If $T_q\le4/3$, this branch is impossible already: the simple factor
3 has abundance $4/3$, strictly greater than the abundance of the
whole binary forest. Otherwise the remaining abundance approaches

$$
W_q=\frac{3T_q}{4}>1.
$$

Here there is no mantissa wrap. Since a seed divisor has order $2a$,
quadratic reciprocity gives $p_3\ge4a+1$ for $a\ge4$. Before taking
the limit, the remaining abundance is

$$
\frac{W_q}{(1+2^{-a})(1+1/p_3)}.
$$

Its distance below $W_q$ is therefore less than

$$
\frac32\left(2^{-a}+\frac1{4a+1}\right).
$$

For $a\ge3\cdot2^{30}$, each displayed summand contributes less than
$2^{-33}$. The replay also verifies $W_q-1>2^{-32}$, so the removal
cannot cross the lower abundance boundary. A radius-$2^{-32}$ gap for
forests omitting 3 therefore proves

$$
a<3\cdot2^{30}.
$$

## Uniform bounds away from gap endpoints

There is a version that allows \(q\) to vary. Remove its
charged path in addition to the vertices removed above. The
additional deletion costs at most \(K=q/(q-1)\) by the
[charged-path estimate](erdos1052-prime-transfer-spectrum.md#removing-charged-paths).
For any pure no-3 gap \([L,U)\), put
\[
  W=3T_q/4,\qquad \eta=W/(KL)-1.
\]
If \(W\le U\) and \(\eta>0\), the Fermat branch is impossible
whenever
\[
  2^{1-a}+\frac1{4a+1}<\eta
\]
and there is no direct return in the seed. Indeed, the
remaining pure abundance is at least
\(W/\bigl(K(1+2^{-a})(1+1/p_3)\bigr)>L\) and is below \(U\).
A sufficient bound is
\(a>\max\{\log_2(4/\eta),(2/\eta-1)/4\}\).

For a prime-index layer with fixed dyadic normalization, use
\(W=W_{q,k}\) and the same \(\eta\). After removing the sole
charged path there is only the factor \(1+2^{-k\ell}\) in
the comparable bound. For a pure gap containing the reduced
layer, \(2^{-k\ell}\le\eta\) suffices for exclusion when
\(W\le U\). These bounds are uniform on closed mantissa
intervals with a positive lower bound on \(\eta\). The
margin cannot be bounded away from zero over all mantissas
by this argument. For example, an isolated pure terminal
7 contributes \(8/7\), exactly the limit \(W\) when the
prime mantissa tends to \(32/21\).

## Certified finite prime classes

The exact replay screens every odd prime $q<5000$. It certifies 485
primes in the $k=1$ layer, 501 in the $k=2$ layer, and every growing
Fermat branch except $q=3499$; 298 of those Fermat branches are
excluded immediately by $T_q\le4/3$. The intersection contains 365
primes. Removing $q=3$, which conflicts with the fixed simple initial
component, leaves **364 fixed prime transfers** for which
\(a<3\cdot2^{30}\), independently of the number of
binary terminals. For example, the primes through 61 in this class
are

$$
7,13,29,31,53,59,61.
$$

The full list is emitted by the certificate:

    python3 erdos1052-one-return-layer-gaps.py --list
