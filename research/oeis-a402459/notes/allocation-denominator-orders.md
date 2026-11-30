# Larger-prime denominators in the cyclotomic allocation argument

Use the notation of the [cyclotomic allocation argument](cyclotomic-allocations.md).
At total width \(N=Kg\), put \(S=3^g\) and \(H=2^{\omega(K)}\).
For an equal-degree orientation with \(S\ge8H\), the
normalised input square with digits zero and one is within
\(24H/3^g\) of \(\lambda^2\). If the first nonconstant
Euler index is \(m\), the error improves to \(24H/3^{mg}\).
The reduced denominator of \(\lambda^2\) is \(D=4V^2\)
or \(16V^2\), where \(V\mid R_N\) is the product of the
numerator and denominator of the reduced ratio of the
parts assigned across the two groups. The number
\(\lambda^2\) is a 3-adic unit square.

## An elementary bound for arbitrary denominators

Let \(0<x=a/D<1\) be reduced, with \(3\nmid D\), and
suppose its purely periodic expansion contains a two.
For any \(M\mid D\), define \(h=\operatorname{ord}_{M}(3)\),
with \(h=1\) at \(M=1\). Put
\[
 k=\max\{1,\lceil\log_3(D/M)\rceil\},\qquad L=2^k h+k .
\]
Then a two occurs among the first \(L\) ternary digits.

Indeed suppose those digits are all zero or one.
For each \(j=0,\ldots,2^k\), take the block of \(k\) digits
starting at position \(jh+1\). Each is the prefix of
\(\{3^{jh}a/D\}\), and their numerators modulo \(D\)
are all congruent to \(a\) modulo \(M\).
There are only \(2^k\) available blocks. Two prefixes match,
and the corresponding fractions differ by less than
\(3^{-k}\le M/D\), since they lie in the same half-open
ternary interval. Their numerators differ by a multiple of
\(M\), so they are equal. Therefore the period of \(a/D\)
divides the difference of the two exponents and is at most
\(2^k h\). The hypothesised prefix already contains at
least one full period, a contradiction.

For the allocation problem, if \(0<\lambda^2<1/2\)
there must be a two in its period. A rational 3-adic
unit square has residue one modulo three, whereas an
all-zero-or-one period \(W/(3^P-1)\) has residue zero or
two. The interior of the ternary interval for the first
two is disjoint from the digit set \(E\) of zero-or-one
fractions. The distance from \(a/D\) to either endpoint is
at least \(1/(D3^L)\), by rational separation and \(3\nmid D\).
If \(\lambda^2>1/2\), the direct lower bound \(1/(2D)\)
is at least as good; equality to \(1/2\) is impossible
for a 3-adic unit square. Consequently any such allocation
must satisfy
\[
 mg < L+\log_3(24HD)
\]
for every divisor \(M\) of \(D\). One may also replace \(L\)
by the actual period if shorter.

Taking \(M=1\) gives \(L\le 2D^\Delta+\lceil\log_3D\rceil\),
where \(\Delta=\log_3 2\). In particular for fixed \(K\)
and \(g\to\infty\), this excludes
\[
 V=o\bigl(g^{1/(2\Delta)}\bigr)
 =o\bigl(g^{(\log_2 3)/2}\bigr)
\]
with arbitrary prime factors. For \(M>1\), the
bound can be stronger when \(M\) has a short period
compared with \(M^\Delta\). The \(M=1\) bound also follows
from the extrinsic distance estimate for missing-digit
sets in Schleischitz's Theorem 3.4. The divisor version
above keeps track of the spacing between residues in
a chosen progression.
[Schleischitz, Theorem 3.4](https://arxiv.org/pdf/1812.10689)

## Polynomial denominators with large local orders

Suppose \(g\to\infty\) and the equal-degree allocation
has \(\log H=o(g)\). Factor \(D=D_0D_1\) with
\(\gcd(D_0,D_1)=1\) and \(D_1>1\).
Fix positive constants \(M,\xi,\eta\), and a positive
integer \(r\). The following conditions rule out the allocation:

- \(\log D=o(g)\) and \(D_1\le g^M\).
- A positive integer \(h\le g^{1-\xi}\) satisfies
  \(D_0\mid(3^h-1)^r\).
- Every prime \(p\mid D_1\) has
  \(\operatorname{ord}_p(3^h)\ge g^\eta\).

With \(\theta=3^h\), the Chinese remainder theorem gives
\[
 \{a\theta^j/D\}=\{P(j)+b\theta^j/D_1\}
\]
for a rational polynomial \(P\) of degree at most \(r-1\)
and an integer \(b\) coprime to \(D_1\). Indeed the
\(D_0\) component is a constant multiple of
\(\theta^j\bmod D_0\), which has the truncated binomial
form \(\sum_{i<r}\binom ji(\theta-1)^i\). The
\(D_1\) coefficient is \(aD_0^{-1}\) modulo \(D_1\).

Choose \(0<\beta<\min(\xi,\eta)\) and let
\(L=\lfloor g^\beta\rfloor\). Then \(hL=o(g)\), and
\(L<\operatorname{ord}_p(\theta)\) for all \(p\mid D_1\)
for large \(g\). Each such \(p\) exceeds \(g^\eta\),
so the number of prime factors of \(D_1\), even counted
with multiplicity, is bounded by \(M/\eta\). For
\(0<\delta<\min(\beta,\eta)/(2M)\), we have
\(L>D_1^\delta\) and
\(\operatorname{ord}_p(\theta)>D_1^\delta\).
For each fixed nonzero Fourier frequency \(\ell\),
\(\ell b\) is a unit modulo \(D_1\) for large \(g\).
To remove the polynomial twist \(e^{2\pi i\ell P(j)}\),
apply fixed-shift van der Corput differencing.
Each fixed positive shift \(s\) replaces the coefficient
of \(\theta^j\) by a multiple by \(\theta^s-1\), which
is a unit modulo \(D_1\) for large \(g\), since all local
orders exceed \(s\). After \(r-1\) differences the
polynomial phase is constant. Bourgain–Chang's
Corollary 4.5 gives a power saving over \(L\) for the
remaining exponential sum, uniformly in the unit
coefficient. Shifting the interval or shortening it
by a fixed amount preserves all of its hypotheses.
Inducting back by the van der Corput inequality
shows that the original normalised sums tend to zero.
[Bourgain and Chang, Corollary 4.5](https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf)

The Fourier criterion gives a rotation in \((2/3,1)\)
among these \(L\) samples. This can be seen by uniformly
approximating a nonnegative continuous test function
supported in \((2/3,1)\) and of positive integral by a
trigonometric polynomial; the average tends to the
positive integral. Thus a two occurs by position
\(h(L-1)+1=o(g)\). The distance \(1/(D\,3^{o(g)})\)
from the allowed digit set exceeds \(24H/3^g\), a contradiction.

## Application to a rough width multiplier

Suppose \(K\le g^{1-\xi}\) and the least prime factor of
\(g\) is at least \(g^\rho\), for fixed positive
\(\xi,\rho\). Fix \(A>0\) and consider \(V\le g^A\).
For sufficiently large \(g\), the allocation is excluded
if \(V\) contains any odd prime whose order of 3 does
not divide \(K\). When \(K=o(\log g)\), the remaining
case with no such prime is also excluded.

In unequal degrees the exponential lower bound on \(V\)
already contradicts \(V\le g^A\). For equal degrees
take \(D_0\) to contain the full powers in \(D\) of two
and of all odd primes \(p\) with
\(\operatorname{ord}_p(3)\mid K\).
Choose \(h=4K\) and take \(r\) to be an integer at least
\(2+2/\rho\). For an odd prime \(p\mid D_0\),
lifting the exponent gives
\[
 v_p(D)\le 2v_p(3^K-1)+2v_p(g)
 \le r\,v_p(3^{4K}-1),
\]
because \(v_p(g)\le1/\rho\) and \(v_p(3^K-1)\ge1\).
Also \(g\) is odd for large \(g\). Hence
\(v_2(D)\le4+2v_2(R_K)=2+2v_2(3^K-1)\),
whereas \(v_2(3^{4K}-1)\ge v_2(3^K-1)+2\).
It follows that \(D_0\mid(3^h-1)^r\).

For \(p\mid D_1\), the order of 3 divides \(Kg\)
and does not divide \(K\). Some prime factor of \(g\)
therefore occurs in this order to an exponent greater
than its exponent in \(K\). That prime is odd and its
excess survives after passing to the order of \(3^{4K}\).
Thus \(\operatorname{ord}_p(3^h)\ge g^\rho\).
Finally \(D_1\le D\le16g^{2A}\), \(\log H=o(g)\),
and \(h=4K\le g^{1-\xi/2}\) for large \(g\).
If \(D_1>1\), the large-local-order criterion applies.

If \(D_1=1\) and \(K=o(\log g)\), every odd prime of
\(D\) divides \(R_K\) and is smaller than the least prime
factor of \(g\). The valuations at these primes in
\(R_{Kg}\) equal those in \(R_K\), as does the valuation
at two. Now \(D\mid16R_K^2\), so
\(\operatorname{ord}_D(3)\le16R_K^2=g^{o(1)}\),
and the ordinary cylinder bound excludes this case.

In particular, for widths \(Kq\) with \(K\) fixed and \(q\)
a varying prime, any hypothetical counterexample would
need reduced splitting \(V\) larger than any fixed power
of \(q\) for all sufficiently large \(q\).
This applies even when each moving cyclotomic value is
composite and split between the two sides.
