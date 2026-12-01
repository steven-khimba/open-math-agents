# One-return gaps in noninitial prime-index layers

Fix a prime binary transfer $q$. The unrestricted layer pairing
reduces every putative unbounded family to the exponent shapes

$$
a=2^s,\qquad a=\ell,\qquad a=2\ell,\qquad a=2\ell^2,
$$

where $\ell$ is an odd prime. In each of the last three shapes the
noninitial prime-index layer receives the single return at $q$. The
argument below bounds that layer without imposing a terminal cap.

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
component, leaves **364 fixed prime transfers** for which every
unbounded exponent shape is excluded, independently of the number of
binary terminals. For example, the primes through 61 in this class
are

$$
7,13,29,31,53,59,61.
$$

The full list is emitted by the certificate:

    python3 erdos1052-one-return-layer-gaps.py --list
