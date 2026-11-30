# End gaps in ternary inputs with a bounded number of runs of ones

Let \(X\) be a positive integer having only 0 and 1 as ternary digits,
with digit length \(N\), and suppose increasing every digit by one
gives \(Y^2\). Write the maximal runs of ones, counted from the least
significant digit, as the half-open intervals
\[
 [u_1,v_1),\ldots,[u_s,v_s),\qquad
 0\le u_1<v_1<\cdots<u_s<v_s=N .
\]
In particular \(u_1\) is the trailing-zero count. If the number of runs
is bounded along a sequence with \(N\to\infty\), then \(u_1=o(N)\).
For A402459, where \(X=3^{2a}b^2\) and \(3\nmid b\), this gives
\(a=o(L)\) for the normalised width \(L=N-2a\) at either parity
and with arbitrary coefficient factorisation.

The stronger conclusion below concerns the first unbounded run
endpoint counted from either end. On any subsequence where each
endpoint from the low end is either fixed or tends to infinity,
the first endpoint tending to infinity must be \(o(N)\). If \(X\)
itself is a square, the same holds for distances of endpoints from
the high end. These assertions apply to any fixed bound on the
number of runs and are ineffective.

## A consequence of the dominant-term theorem

Fix \(s\), nonzero rational coefficients \(c_i\), and a sequence
of integer exponent tuples \(n_1,\ldots,n_s\) for which
\(\sum_i c_i3^{n_i}\) is a nonzero rational square. Set
\(x_i=c_i3^{n_i}\). These coordinates are \(S\)-units for one finite
set of places of \(\mathbb Q\), including 3 and the archimedean
place. Suppose a fixed coordinate \(j\) dominates at one place
by the factor \(H(x_1:\cdots:x_s)^\delta\) for some \(\delta>0\),
in the sense of Zannier's Theorem F. The theorem gives finitely
many translated algebraic subgroups on each of which
\[
 \sum_i X_i=c X_j P(X)^2
\]
for a rational constant \(c\) and a rational Laurent polynomial
\(P\) depending on the translate.
[Zannier, Theorem F, p. 432](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.499.pdf)

Take two exponent tuples in one such translate and denote the
first point by \(p\). Let \(d_i\) be the exponent of the second
point minus that of the first in coordinate \(i\). Their
coordinatewise quotient \((3^{d_i})_i\) lies in the subgroup,
so \(X_i=p_iT^{2d_i}\) lies in the translate for all nonzero \(T\).
Indeed this line is in the translate at every \(T=3^m\), and
any Laurent polynomial defining the translate vanishes identically
on the line. The equation at \(T=1\) shows \(c p_j\) is a nonzero
rational square, because the left side is a nonzero rational
square. Therefore
\[
 \sum_i p_i T^{2d_i}
\]
is the square of a rational Laurent polynomial, after absorbing
\(c p_j\) and the monomial \(T^{2d_j}\). Its first and last nonzero
coefficients must both be rational squares.

## The low end

The digit shift gives
\[
 (2Y)^2=2\cdot3^N-2+2\sum_i(3^{v_i}-3^{u_i}).
\]
Suppose infinitely many tuples with fixed \(s\) and \(N\to\infty\)
have a fixed initial list of endpoints, and all other endpoints
at least \(\varepsilon N\) for some \(\varepsilon>0\). The fixed
list may be empty. Merge the fixed endpoint terms and \(-2\)
into a coefficient \(A\). All complete runs in this initial
segment contribute multiples of four to \(A\). If there is
no run crossing the cut between fixed and growing endpoints,
\(A\equiv 2\pmod4\) and is nonzero and nonsquare. Otherwise the
only crossing run starts at a fixed endpoint \(u\), and the
complete lower runs contribute at most \(4(3^u-1)/2\) to \(A\),
from the geometric sum of all digits below position \(u\).
The crossing run contributes \(-2\cdot3^u\), so \(A\le-4\)
and is again a nonzero nonsquare.

The merged constant \(A\) dominates at the 3-adic place by
\(3^{\varepsilon N-O(1)}\). Here and below, a tuple of finitely
many terms with fixed rational coefficients and exponents between
0 and \(N\) has \(H\le C3^N\), by clearing fixed denominators and
bounding the largest integer coordinate. Thus the hypothesis of
Theorem F holds for sufficiently large \(N\) with e.g.
\(0<\delta<\varepsilon\). Choose an infinite subsequence in one
translate, a base point on it, and then another point for which
all growing exponents are strictly larger. The Laurent square
from the theorem has constant term \(A\) and strictly positive
exponents on every other term. This is impossible.

If the trailing-zero position \(u_1\) were at least
\(\varepsilon N\) along an infinite subsequence, the initial list
would be empty. Consequently \(u_1/N\to0\), and
\(a/L=(u_1/N)/(2(1-u_1/N))\to0\) in A402459.

## The high end

Now also suppose \(X=B^2\). Assume there is an infinite sequence
with fixed distances \(N-u_i\) or \(N-v_i\) for a final list of
endpoints and all the other endpoints at distance at least
\(\varepsilon N\) from \(N\). The endpoint \(N\) itself always
belongs to the fixed-distance list. If no run crosses the cut,
use the equation for \((2Y)^2\). Its fixed-distance terms combine
with \(2\cdot3^N\) as \(A\,3^N\), where
\[
 A=2+2\sum_{\text{upper runs}}
       \bigl(3^{-(N-v_i)}-3^{-(N-u_i)}\bigr).
\]
Each summand in the sum has even numerator and odd denominator,
so \(A\) has 2-adic valuation one. If a run crosses the cut,
use instead \((2B)^2=2\sum_i(3^{v_i}-3^{u_i})\). The analogous
\(A\) consists of those complete upper-run terms and one extra
\(2\cdot3^{-(N-v_i)}\) from the right endpoint of the crossing
run. Its 2-adic valuation is likewise one. Both equations
therefore have a nonzero nonsquare dominant coefficient
\(A\,3^N\).

This coordinate dominates in the archimedean absolute value
by \(3^{\varepsilon N-O(1)}\), including over the constant
\(-2\) when present. In a single infinite translate choose
a base point and a later point with \(N\) strictly larger and
every growing distance from \(N\) strictly larger than at the
base point. Thus the change in exponent for the dominant term
is strictly greater than the corresponding change for every
other term. The Laurent square from the theorem has leading
coefficient \(A\,3^{N_{\mathrm{base}}}\), whose 2-adic valuation
is one. Again this is impossible.

These endpoint assertions leave open sequences where the first
growing endpoint from either end has a sublinear distance
from that end, as well as sequences with an unbounded number
of runs.

## Complete exclusion for a single run

A normalised square with one run of ones is \((3^L-1)/2\).
Ljunggren's square case of the Nagell–Ljunggren equation gives
\(L=5\) as the only possibility with \(L>2\). Including \(L=1,2\)
gives the normalised square roots \(1,2,11\).
[Bugeaud and Mihăilescu, introduction, square case](https://irma.math.unistra.fr/~bugeaud/travaux/PredaYann1.pdf)

For these roots the shift coefficients \(2b^2+3^L\) are
\(5,17,485\), respectively. A factor 5 excludes the first and
third for every suffix, since \(2Y^2+1\) cannot be divisible by
5. The primitive norm-17 pairs in \(u^2+2v^2\) are precisely
\((\pm3,\pm2)\) with independent signs, by checking
\(0\le |v|\le2\). Multiplication by \(-1+2\sqrt{-2}\)
preserves even \(v\) and alternates \(u\) and \(-u\) modulo 8.
The real coordinate therefore avoids 1 for every exponent.
This rules out the middle case by the norm-orbit equivalence
and completes the one-run case.
