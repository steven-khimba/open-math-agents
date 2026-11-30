# Prime orders that must occur in a counterexample

For any positive integer \(X\) whose canonical ternary word
has width \(N\) and only digits 0 and 1, reduce the fraction
\[
 \theta=\frac{X}{3^N-1}=\frac{u}{D},\qquad \gcd(u,D)=1.
\]
The order of 3 modulo \(D\) equals the order modulo its radical,
except for the alternating words \((10)^k\), where \(D=8\)
and the respective orders are 2 and 1. In particular, for a
hypothetical A402459 counterexample,
\[
 \operatorname{ord}_{\operatorname{rad}(D)}(3)=N.
\]
Thus for the factorisation \((Y-B)(Y+B)=R_N\), where \(Y\) is
the shifted square root and \(R_N=(3^N-1)/2\), the least
common multiple of the orders of 3 modulo the odd primes
assigned with different exponents to the two factors must
be exactly \(N\). This is a condition on arbitrary digit
words and arbitrary prime factorisations.

## Rotation in the ternary digit set

The base-three expansion of \(\theta\) is its \(N\)-digit
input word repeated indefinitely. For each positive divisor
\(t\mid N\), write \(S=3^t\) and \(r=N/t\). In base \(S\),
the expansion uses only block values from \(0\) through
\((S-1)/2\). Every fractional part \(\{S^j\theta\}\) has
the same property, by rotating the blocks, and lies in
\((0,1/2]\). None of these rotations is zero because their
common denominator \(D\) is coprime to \(S\) and exceeds one.

## Cancelling a lift in an order

Suppose every prime of \(D\) divides \(S-1\). Put
\(L=\operatorname{ord}_D(S)\). If \(D\nmid S-1\), choose
a prime \(q\) with \(e=v_q(D)>v_q(S-1)\). For odd primes,
the order of \(S\) modulo \(q^e\) is
\(q^{e-v_q(S-1)}\) by lifting the exponent. The same holds
at 2 if \(S\equiv1\pmod4\). In particular each of the local
orders of \(S\) is a power of its own prime.

Let \(j=L/q\). Modulo every other prime power in \(D\),
\(S^j\) is 1. At \(q\), its difference from 1 has valuation
\(e-1\). Thus
\[
 S^j\equiv 1+wD/q\pmod D,\qquad q\nmid w .
\]
Since \(e\ge2\), \((D/q)^2\) is divisible by \(D\). Iterating
the congruence shows that the \(q\) rotations
\(\{S^{ij}\theta\}\), \(0\le i<q\), are exactly the equally
spaced translates of \(\theta\) by multiples of \(1/q\)
modulo 1. Their largest value exceeds \(1/2\), since none
is zero. This contradicts the digit bound.

The only local exception is \(q=2\), \(S\equiv3\pmod8\),
and \(e=3\). Indeed \(S=3^t\) with odd \(t\) has
\(v_2(S-1)=1\) and \(v_2(S+1)=2\). At \(e=2\) its order
is two and the step \(j\) is odd, with valuation one as
required. At \(e\ge4\) its order is \(2^{e-2}\) and \(j\)
is even, so lifting the exponent again gives valuation
\(e-1\). At \(e=3\) the order is two, but the valuation of
\(S^j-1\) is one, so the equally spaced argument does not
apply. For a word without the square constraints, this
exception can give an extra factor of two in the period.

## Classifying the exception

If the exceptional case occurs and another prime has an
excess exponent in \(D\), the argument at that odd prime
still applies because the local order at 2 is a power of 2.
Thus we are left with \(D=8A\), where \(A\) is odd and divides
\(S-1\). The base-\(S\) expansion has period exactly two.
Write its two block values as \(U,V\); they have ordinary
ternary digits 0 and 1. The two fractional parts in the orbit
of \(\theta\) differ by \(1/4\) in absolute value, since
\(v_2(S-1)=1\) and the numerator of \(\theta\) is coprime to
\(D\). On the other hand, their difference is \((U-V)/(S+1)\).
It follows that
\[
 U-V=\pm(S+1)/4=\pm\sum_{i=0}^{t-1}(-1)^i3^i,
\]
since \(t\) is odd. Uniqueness of the representation with
signed ternary digits in \(\{-1,0,1\}\) now forces complementary
alternating blocks. Canonical width fixes the initial digit
to 1. The entire word is \((10)^{N/2}\), with \(\theta=3/8\).
Taking \(t=\operatorname{ord}_{\operatorname{rad}(D)}(3)\)
gives the classification above. Direct calculation verifies
it for every one of the 65,535 canonical words through width
16, with the eight alternating exceptions.

## Application to the square pair

The alternating exception has \(X=3(3^N-1)/8\) and
\(v_3(X)=1\), so the input is already nonsquare. The two-square
condition gives another independent obstruction to the same
exception.

If \(e=v_2(D)\ge2\), then
\(v_2(R_N)-v_2(X)=e-1>0\). Write \(v_2(X)=2k\).
After dividing \(X\) and \(Y^2=X+R_N\) by \(2^{2k}\),
both are odd squares. Their difference must be divisible
by 8, so \(e-1\ge3\). In particular \(e=3\) is impossible.
It follows that for a pair of squares, if every prime of
\(D\) divides \(S-1\), then \(D\mid S-1\). This is equivalent
to \(R_N/R_t\mid X\). In that event \(X=W R_N/R_t\) with
\(0<W\le R_t<S\), so its base-\(S\) digits are all \(W\),
and the entire ternary word repeats. The full repeated-word
exclusion rules this out for every proper \(t\mid N\).

To prove the asserted order condition, take
\(t=\operatorname{ord}_{\operatorname{rad}(D)}(3)\).
Then \(t\mid N\) because \(\operatorname{rad}(D)\mid3^N-1\),
and every prime in \(D\) divides \(S-1\). Thus \(t\) cannot
be a proper divisor of \(N\). The order of 3 modulo 2 is
one, so the 2-part may be omitted from this least common
multiple.

For odd \(q\), let \(i=v_q(Y-B)\) and \(j=v_q(Y+B)\).
If \(i=j\), then \(v_q(B)\ge i\), so \(q\nmid D\). If
\(i\ne j\), then \(v_q(B)=\min(i,j)\) and
\(v_q(3^N-1)=i+j\), so \(v_q(D)=|i-j|\). This proves the
formulation in terms of the two factors. In particular, for
each prime \(p\mid N\) some such odd \(q\) must have
\(v_p(\operatorname{ord}_q(3))=v_p(N)\).

An equivalent useful divisibility consequence is the
following. For any proper divisor \(t\mid N\), let \(G=R_N/R_t\)
and let \(c\) retain the full powers in \(G\) of all primes
that divide \(3^t-1\). Then \(G/c\) cannot divide \(B^2\).
Otherwise the reduced denominator \(D\) would divide
\(c(3^t-1)\), so the entire word would repeat. This gives a
separate constraint for every choice of \(t\).

Direct factor-pair enumeration confirmed the 2-adic condition
on 11,193 difference-of-squares pairs at widths 3 through 60.
The order criterion alone still permits close pairs. For
example at \(N=16\), \((Y-B,Y+B)=(1930,11152)\) has order
16 from the distinct primes in the denominator, but the
original square has a forbidden ternary digit.

Related general bounds on the order modulo a denominator and
its radical use Korobov's digit counts or fixed-prime valuation
bounds. Here the half-interval containing the shifted fractions
allows an exact ternary classification. [Shparlinski, §2–3](https://doi.org/10.1017/S0004972720000386) and [Kominers, Proposition 3.3](https://arxiv.org/html/2604.11282v1)
