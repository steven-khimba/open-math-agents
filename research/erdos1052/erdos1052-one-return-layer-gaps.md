# One-return gaps in noninitial prime-index layers

## Exponent shapes for all prime transfers

Write \(a=km\) with \(m\) odd. If the binary transfer is an odd
prime \(q\notin\{3,5\}\), then every solution has one of the
following exponent shapes:
\[
 a=2^s,\qquad a=\ell,\qquad a=2\ell,\qquad a=2\ell^2 ,
\]
where \(\ell\) is an odd prime. The last case has a pure top
layer and requires \(\ell>10^6\). The restrictions hold
pointwise even when \(q\) varies.

- At \(k=1\), \(v_3(D)\le1\), so every negative layer
  [spends transfer](erdos1052-pure-prime-square.md#pure-negative-layers-at-k1).
  In particular every prime-power index spends one unit.
  There is only one unit, so \(m=1\) or an odd prime.
- At \(k\ge4\), the [initial layer spends transfer](erdos1052-fork-and-layer-bounds.md#pure-binary-layers-without-a-terminal-cap),
  and so does every prime-power index by the
  [negative-layer certificate](erdos1052-pure-prime-square.md).
  Thus \(m=1\).
- At \(k=2\) and \(q\notin\{3,5\}\), the initial chain
  \(5\to3\) is simple and contributes \(8/5\). Every
  prime-index layer except possibly index 3 spends a
  unit. Hence \(m\) has at most one distinct prime factor
  other than 3. If 3 and \(\ell\ne3\) both divide \(m\),
  the positive layer at index \(3\ell\) must also spend
  a unit. With zero transfer it would have abundance at
  least \(8/5\), since \(g_{3\ell}>0\) and
  \(\exp(g_{3\ell})\le5/4\). Combined with the initial chain
  that exceeds 2. Thus \(m\) is a power of one prime.
  If that prime is \(\ell\ne3\), the layers at \(\ell\)
  and \(\ell^3\) would both charge, since the latter's
  reduced index \(\ell^2\) is 1 modulo 4. Thus the power
  is at most two. If the prime is 3, every index \(3^j\)
  with \(j\ge2\) charges, so only \(m=3\) or \(9\) remains.
  The case \(m=3\) is already a prime index. At \(m=9\), the
  top seed is \(4033=37\cdot109\).
  The prime 109 would supply 5 if simple, so it must be
  the repeated \(q\). But the other seed prime 37 must
  then be simple, and \(37\to19\) also supplies 5 through
  \(19+1=20\). Either supply conflicts with the initial
  chain.
- At \(k=2\) and \(q=3\) or 5 the initial layer already
  spends the unit. Every prime-power layer must then be
  pure. Only \(m=1\) and \(m=3\) are possible, since the
  only pure prime-index layer is 3 and index 9 is charged.

In the surviving prime and prime-square shapes with \(k=1,2\)
and \(q\notin\{3,5\}\), the noninitial prime-index layer
receives the sole return. The following bound needs no
terminal cap.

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
