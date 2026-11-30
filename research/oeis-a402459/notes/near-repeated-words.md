# Ternary words with a few changes from a repeated word

At every total width \(N=p^a\) for an odd prime \(p\equiv3\pmod4\),
swapping one zero and one one in any shorter repeated word
produces a number that is not a square. The argument uses the
input square alone. We also obtain all-width restrictions on
primitive primes shared by both square roots when there are
at most three edited digits.

## A Jacobi test for exchanging two digits

Suppose \(N=pt\) is odd and \(p\) is an odd prime. Let
\(R_n=(3^n-1)/2\), \(S=3^t\), and \(G=R_N/R_t\). A word
formed by repeating a block \(W\) exactly \(p\) times is
\(WG\). After exchanging a zero and a one, its new value is
\[
 B^2=WG+\Delta,\qquad
 \Delta=\epsilon 3^a(3^b-1),\quad \epsilon\in\{-1,1\},\quad 0<b<N .
\]
Thus \(\Delta\) must be a square modulo \(G\). Any repeated
word whose repeat count is a multiple of \(p\) also has this
form after grouping the blocks.

Assume that \(d=\gcd(b,N)=\gcd(b,t)\). Using \(H=3^d\), set
\(Q=G_{b/d}(H)\), where \(G_j(H)=(H^j-1)/(H-1)\). Then
\[
 R_b=R_d Q,\qquad G=G_{N/d}(H)/G_{t/d}(H).
\]
For each odd denominator index here, the Jacobi symbol of
\(Q\) over the corresponding geometric sum is 1 by the
identity in the [repeated-word proof](periodic-words.md). If \(b/d\) is
even, add the respective odd denominator index to it before
applying that identity. This preserves both the residue and
coprimality. Consequently \((Q/G)=1\), and in particular
\(\gcd(Q,G)=1\).

Now \(G\equiv1\pmod4\), \(G\equiv1\pmod3\), and
\(G\equiv2p-1\pmod8\), the last fact following from
\(S\equiv3\pmod8\) in the geometric sum. Hence
\((-1/G)=(3/G)=1\) and \((2/G)=(-1/p)\). Also \(G\equiv p
\pmod{R_d}\), because \(d\mid t\). If \(p\nmid R_d\), then
\(\gcd(R_d,G)=1\), and the square criterion becomes
\[
 1=\left(\frac{\Delta}{G}\right)=
 (-1)^{(p-1)/2}\left(\frac{p}{R_d}\right).
\]
In particular, when \(b\) is coprime to \(N\), the right-hand
side is \(-1\) if \(p\equiv3\pmod4\).

When \(p\mid R_d\), the same method gives a different test.
By lifting the exponent \(v_p(G)=1\), so use \(\widetilde G=G/p\),
which is coprime to \(\Delta\). In the expansion of
\(G=\big((1+h)^p-1\big)/h\) with \(h=S-1\), each term
other than the leading constant \(p\) is divisible by
\(p h\). For the last term \(h^{p-1}\) this uses \(p\mid h\)
and \(p\ge3\). Thus \(\widetilde G\equiv1\pmod{R_d}\).
Since \(H\equiv1\pmod p\), \((Q/\widetilde G)=(b/d\,/\,p)\).
Also \((3/p)=1\), because the order of 3 modulo \(p\) divides
the odd number \(d\). Dividing the factors of the Jacobi
symbol for \(G\) by their contribution at \(p\) gives the
necessary condition
\[
 \left(\frac{-2\epsilon(b/d)}p\right)=1.
\]

For \(N=p^k\) and every \(0<b<N\), the hypotheses of the
first case are automatic: \(d=\gcd(b,p^{k-1})\), and
\(R_d\equiv1\pmod p\) by repeated Fermat congruences because
\(d\) is a power of \(p\). Since \(R_d\equiv1\pmod4\),
\((p/R_d)=(R_d/p)=1\). Therefore no exchange is square at
these widths when \(p\equiv3\pmod4\). Exhaustive direct
squaring checked 54 exchanges at width 9, 41,472 at width 27,
and 32,928 at width 49, including every choice of initial
block of width \(N/p\).

For \(p=3\) the same exclusion works at every odd total
width \(N=3t\), even if other primes divide \(t\). It suffices
that the separation \(b\) is not divisible by the full power
of 3 in \(N\). That is exactly the condition that the two
gcds agree, and \(R_d\equiv1\pmod3\) for every positive \(d\).

At these prime-power widths the same computation shows that
each difference \(3^i-3^j\), with \(i\not\equiv j\pmod N\),
has Jacobi symbol \(-1\) over \(G\). Indeed the absolute gap
can be reduced modulo \(N\) because \(3^N\equiv1\pmod G\),
and signs and powers of 3 contribute symbol 1. The product
of an odd number of such differences also has symbol \(-1\).
Any such product as an integer deviation from the reference
word is therefore excluded as well.

## One changed digit

At an even total width \(N=pt\) with \(t\) even and
\(p\equiv3\pmod4\), the geometric multiplier satisfies
\(G\equiv3\pmod4\) and \(G\equiv1\pmod3\). A single-digit
edit \(\Delta=\epsilon3^a\) can give a square modulo \(G\)
only if \(a\) is even for \(\epsilon=1\), or odd for
\(\epsilon=-1\). In fact both \((-1/G)\) and \((3/G)\) are
\(-1\). If instead \(4\mid G\), the same parity condition
follows directly because the input square is odd and hence
\(\Delta\equiv1\pmod4\).

Lean verifies the swap obstruction for the first Jacobi case
and its prime-power-width corollary. An independent PARI
calculation checks both Jacobi formulas on 20,964 inputs,
including 340 where the repetition prime is removed from the
modulus.

## The part of the common root factor supported at primitive primes

Let the reference word be repeated any number of times, and
suppose that the actual word retains total width \(N\). Put
\(E(X)=\sum_j \epsilon_j X^{e_j}\), with distinct edited
positions \(0\le e_j<N\), so that \(\Delta=E(3)\). Any
primitive prime of \(R_N\) has order \(N\) modulo that prime
and occurs in the geometric multiplier with its full valuation.
Let \(g\) be the part of \(\gcd(B,Y)\) supported at the
primitive primes. Then
\[
 g^2\mid\gcd(E(3),P_N)\mid
 \operatorname{Res}(\Phi_N,E),
\]
where \(P_N\) is the primitive part of \(R_N\). The first
divisibility uses \(g^2\mid B^2\) and \(g^2\mid Y^2-B^2\),
and the second follows from the integral resultant identity
and \(P_N\mid\Phi_N(3)\). For one edit no primitive prime
can divide \(g\). For two edits, the same is true except
when the signs agree and the edited positions differ by
\(N/2\), since a primitive prime can only make opposing
monomials equal at a multiple of \(N\), or equal-signed
monomials cancel at the halfway point.

There is also a bound for any number of edits whose positions
lie in a block of length \(h\). Remove the common power of 3
from \(E(3)\); its remaining absolute value is at most
\((3^h-1)/2\). If this value is less than the square of the
least possible primitive prime, no primitive prime can divide
both roots. In particular \((3^h-1)/2<(N+1)^2\) suffices.
The argument uses divisibility of the deviation by the square
of a common prime, so it allows a block of edits at any digit
position. In this regime any full primitive prime power above
\(\sqrt{6R_N}\) rules out the word, because the power must be
assigned to a single factor and neither factor reaches it.

For three edits the resultant vanishes precisely when the
three signed phases at a primitive complex root form an
equilateral triangle. At odd \(N\) this requires equal signs
and three cyclic positions at distance \(N/3\). At even
\(N\), incorporate a negative sign by adding \(N/2\) to
its position first, then apply the same spacing criterion.
If it vanishes, \(P_N\mid\Delta\), so every primitive
valuation of \(R_N\) must be even: an odd valuation would
force both squares to be divisible by a strictly higher
power of the prime. Thus this edit pattern is impossible
whenever \(P_N\) fails to be an integer square.

If the resultant is nonzero, let \(M\) be the mean of
\(|E(\zeta)|^2\) over the primitive \(N\)-th roots. Arithmetic–
geometric mean yields \(|\operatorname{Res}(\Phi_N,E)|\le
M^{\varphi(N)/2}\). A pair of positions with difference
\(u\ne0\pmod N\) has normalized correlation
\(\mu(m)/\varphi(m)\), where \(m=N/\gcd(u,N)\) is the order
of \(\zeta^u\). The magnitude is at most \(1/2\) except for
an antipodal pair, so \(M\le7\) for three edits. For an
antipodal pair with equal signs only a single term remains;
with opposite signs its absolute coefficient becomes 2 and
its correlation with the third term is at most \(1/2\).

With no antipodal pair the sharper bound is \(M\le19/4\).
If two gaps have order 3 or 6, the signed phases, after
removing a common factor, are distinct modulo sign in
\(\mu_6\), and their sum has modulus at most 2. If exactly
one has order 3 or 6 and another has order 5 or 10, the
third gap has order 15 or 30. The magnitudes of the three
correlations then sum to at most \(1/2+1/4+1/8\).
Without a gap of order 5 or 10 in that case, the remaining
two correlations each have magnitude at most \(1/6\).
If no gap has order 3 or 6, they are each at most \(1/4\).
The bound \(19/4\) is attained by
\(E(X)=1-X^{N/3}-X^{N/5}\) when \(15\mid N\).

As a result, if a full primitive prime power \(L\) exceeds
\(\sqrt{6R_N}\), it must split between the two factors of
the repunit. The part on either side is then at least
\(L/\sqrt{6R_N}\) because neither factor reaches
\(\sqrt{6R_N}\). A word with nonzero resultant is excluded
if \(L>\sqrt{6R_N}\,M^{\varphi(N)/4}\), since this would
force the common-root square to exceed the resultant bound.
The primitive factor left after cancelling the
common-root square is at least
\((3/\sqrt M)^{\varphi(N)}/(2q)\), where \(q\) is the
largest prime divisor of \(N\), by the elementary cyclotomic
size estimate. The resultant divisibility, bounds, and
vanishing patterns were checked in 696 exact PARI cases.
