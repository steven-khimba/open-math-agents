# Perfect powers in ternary repunit factors

Write \(R_N=(3^N-1)/2\). If \(q\) is an odd prime and \(a\ge2\),
the primitive part of \(R_{q^a}\) is never a proper perfect power.
Consequently A402459 has no counterexample at such a total width
when that primitive part has just one distinct prime divisor.
The same power exclusion holds for the primitive part of
\(R_{2^s q}\) for every \(s\ge1\) and every odd prime \(q\le31\).
This latter exclusion rules out repeated powers of a single
primitive prime. The prime case at even widths requires its own
factor-allocation argument.

## The factors from \(3^m+1\)

For every odd \(m=2h+1\ge3\), \((3^m+1)/4\) is not a
proper power. A square would give
\((2z-1)(2z+1)=3^m\), an impossibility since the two factors
are coprime and both exceed 1. A cube is impossible modulo 9.
Suppose the value is an \(\ell\)-th power for a prime
\(\ell\ge5\). In the Eisenstein integers, put
\(\gamma=(1+3^h\sqrt{-3})/2\). Its conjugate is coprime to it
because they sum to 1. Unique factorisation, coprimality, and
the six units then give \(\gamma=\alpha^\ell\). The trace of
\(\alpha\) divides \(\alpha^\ell+\bar\alpha^\ell=1\) since
\(\ell\) is odd, so it is \(\pm1\). The integer
\(v=(\alpha-\bar\alpha)/\sqrt{-3}\) divides \(3^h\), since
the difference-of-powers quotient is symmetric in the two
conjugates and integral. Modulo the ramified prime above 3,
that quotient reduces to
\(\ell((\alpha+\bar\alpha)/2)^{\ell-1}\ne0\).
Therefore \(|v|=3^h\). The trace and \(v\) give
\(N(\alpha)=N(\gamma)>1\), contradicting the power identity.

For every even \(m=2h\ge2\), \((3^m+1)/2\) is also not a
proper power. Squares and cubes fail modulo 3 and 9,
respectively. For prime \(\ell\ge5\), put \(X=3^h\) and
\(\gamma=(1+iX)/(1+i)\) in the Gaussian integers. The real
and imaginary coordinates of \(\gamma\) differ by 1. A common
prime factor of \(\gamma,\bar\gamma\) must divide 2, and the
norm is odd. As before, \(\gamma=\alpha^\ell\) by unique
factorisation and the unit group of order four. Choose
\(c\in\{i,-i\}\) with \(c^\ell=i\), and write \(\alpha=u+iv\).
The two quantities \(\alpha\pm c\bar\alpha\) are associates
of \((u+v)(1+i)\) and \((u-v)(1-i)\). The minus form divides
\(1-i\), and the plus form divides \(X(1+i)\). Thus one of
\(u\pm v\) has magnitude 1 and the other divides \(X\).
Modulo 3 in \(\mathbb F_9\), odd \(\ell\)-th powers are
injective, so the plus form vanishes. Its power quotient
reduces to \(\ell\alpha^{\ell-1}\ne0\), since the norm is a
unit at 3. The second linear form has magnitude \(X\), giving
\(N(\alpha)=(1+X^2)/2=N(\gamma)\), another contradiction.

For an odd prime \(q\), the first result applies directly to
the primitive part \(P_{2q}=(3^q+1)/4\). Combined with the
prime factor-allocation exclusion, it rules out all
single-prime primitive parts at total lengths \(2q\).

## An effective polynomial lemma

Suppose \(F\in\mathbb Z[X]\) has constant term 1, degree
\(d>0\), positive leading coefficient, and is no proper
power in \(\mathbb Q[X]\). Then effectively only finitely many
\(F(3^g)\) are proper powers of integers greater than 1.

It suffices to consider prime exponents \(\ell\). Put \(S=3^g\).
For \(\ell>\max(d,3)\), a root \(y>1\) satisfies
\(y\equiv1\pmod S\), since raising to the \(\ell\)-th power
is injective in the unit group modulo \(S\). A coefficient
bound on \(F\) gives \(y<S\) for all sufficiently large \(S\),
uniformly in \(\ell\). For each remaining \(\ell\), choose
the signed root \(z\equiv1\pmod3\), with a possible sign
change only for \(\ell=2\). Let \(Q\) be the truncation of
\(F(X)^{1/\ell}\) at 0 through degree \(j=\lfloor d/\ell\rfloor\),
and let \(D\) clear its denominators. The polynomial
\(D^\ell(Q^\ell-F)\) is integral and divisible by \(X^{j+1}\).
For \(g>v_3(D)\), \(Q(S)\equiv1\pmod3\). Lifting the
exponent gives an integer \(D(z-Q(S))\) of 3-adic valuation
at least
\[
 (j+1)g-(\ell-1)v_3(D)-v_3(\ell).
\]
Its absolute value is \(O(3^{gd/\ell})\). The lower bound
for a nonzero integer of that valuation eventually exceeds
the real upper bound. Thus \(z=Q(S)\), leaving only the
computably bounded roots of the nonzero polynomial \(F-Q^\ell\).

## A uniform bound for both signs of the geometric quotient

Let \(r\ge3\) be odd, \(\sigma=\pm1\), \(d=r-1\), and
\(F(X)=(X^r+\sigma)/(X+\sigma)\). For \(g\ge r\),
\(F(S)\) is not a proper power. The large exponent case
does not need a cutoff here, since \(1<F(S)<S^{d+1}\).
For the remaining exponents, take the truncation \(Q\) through
\(j=\lceil d/\ell\rceil\) instead. Its coefficients through
that degree have absolute values
\(b_t=|\binom{-1/\ell}{t}|\), as the numerator contributes
only from degree \(r\). They satisfy \(1/(\ell t)\le b_t\le1/2\)
for \(t\ge1\), and their reduced denominators are exactly
\(\ell^{t+v_\ell(t!)}\). For every other prime the binomial
coefficient is integral locally. This follows by comparing the
multiples of each prime power in the product of the \(t\)
terms \(1+\ell i\), \(0\le i<t\), with its factorial.
These denominators are nested, so
\(D=\ell^{j+v_\ell(j!)}\).

If \(\ell\ne3\), then \(S^{j+1}\) divides the integer
\(D(z-Q(S))\), by the same lifting argument. Its real
size is at most \(3DS^j\): the root has magnitude below
\(2S^{d/\ell}\), and \(|Q(S)|\le(1/2+1/(S-1))S^j\le S^j\).
In fact \(D\le2^d\). For \(\ell=2\) use \(j=d/2\). For
\(\ell=5\) use \(5^{5/4}<8\) and \(3j\le d\) for even
\(d\ge6\). For \(\ell\ge7\) use
\(\ell^{\ell/(\ell-1)}\le(3/2)\ell\le2^{\ell/2}\) and
\(j\ell\le2d\). The size bound is therefore strictly smaller
than \(S^{j+1}\) for \(g\ge d+1\). But \(Q(S)\) is not an
integer, since its term at degree \(j\) has the unique least
\(\ell\)-adic valuation, and that valuation is negative.

If \(\ell=3\), use the convergent 3-adic binomial series for
\((1+\sigma S)^{-1/3}\). Each term at degree \(t\ge j+1\)
has valuation \(t(g-1)-v_3(t!)\), bounded below by
\((j+1)g-(j+1)-\lfloor j/2\rfloor\). The additional factor
\((1+\sigma S^r)^{1/3}\) equals 1 modulo \(3^{rg-1}\), so
it preserves that tail bound. Therefore the integer
\(D(z-Q(S))\) has valuation at least
\[
 (j+1)g-1-\lfloor j/2\rfloor+v_3(j!) .
\]
This makes it zero if \(g>2+j+\lfloor j/2\rfloor\), by the
same bound \(3D S^j\). That inequality holds for even
\(d\ge6\) and \(g\ge d+1\). If \(d=3j\), the bound on
\(Q(S)\) above makes its absolute value smaller than the root,
whose absolute value is at least \((1-1/S)S^j\). If
\(d<3j\), then \(d\ge8\), and
\[
 |Q(S)|/S^j\ge1/(3j)-1/(S-1)\ge1/(4j),
 \qquad |z|/S^j<2/S^{1/3}<1/(4j).
\]
Here \(S-1\ge12j\) and \(S^{1/3}>8j\) follow from
\(g\ge d+1\) and \(j\le(d+2)/3\) for \(d\ge8\).
In both cases \(z=Q(S)\) is impossible. For \(r=3,5\) the
finite checks in the next section prove the same claim.

## Finite verification and application

The [plus-quotient audit](../audit/oeis402459-plus-quotient-powers.py) computes cutoffs from the
polynomial lemma for each small exponent. It uses the real
comparison for \(j=\lfloor d/\ell\rfloor\) directly when
\(S\ge9\), since the root has magnitude at least
\((1-1/S)S^{d/\ell}\) and \(|Q(S)|\le(1/2+1/(S-1))S^j\)
for \(j\ge1\). For \(j=0\), \(Q=1\) is already too small.
The output records no perfect power for the plus sign for
any odd multiplier from 3 through 31 and any \(g\ge1\).
For the minus sign the sole power in the same ranges is
\(r=5,g=1\), giving 121. The two exceptional corrected plus
quotients for prime multipliers in this range, \((q,s)=(5,2)\)
and \((17,4)\), are not powers either. PARI's independent
`ispower` reproduced every finite result.

At length \(N=q^a\) for an odd prime \(q\) and \(a\ge2\),
put \(g=q^{a-1}\). The primitive part is
\(P_N=(3^{gq}-1)/(3^g-1)\), with no prime correction.
Since \(g\ge q\), the uniform bound excludes every proper
power. If \(P_N\) is prime, it cannot divide either factor of
a candidate close pair: \(P_N>3^{g(q-1)}\) and
\(P_N^2>3\cdot3^{gq}>6R_N\). For a putative counterexample
the primitive part must therefore have at least two distinct
prime divisors.
