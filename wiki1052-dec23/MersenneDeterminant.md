# A square-root bound for exponents with substantial Mersenne output

Fix an odd prime r. Write M_k=2^k−1 and use binary logarithms. Put

    B_r(e) = Σ_{M_k prime, M_k | r^e+1} log M_k,

counting distinct primes only. Then

    Σ_{1≤e≤X} B_r(e)/e ≪_r √X.                          (1)

Consequently at most O_r(δ⁻¹√X) positive exponents e≤X
have B_r(e)≥δ e log r. Their reciprocal sum over e≥T is
O_r(δ⁻¹/√T) by dyadic summation. No distributional
assumption on Mersenne primes is used. The local proof uses only elementary
divisibility, polynomial calculus and the Chebyshev prime bound.
It does not need abc, logarithmic forms or a Subspace Theorem.

This improves the [fixed-set exponent count](FixedSetOrders.md)
from density zero with a logarithmic saving to a power saving.
It also covers r≡3 mod 4.

## Reduce to first orders

Assign each eligible M_k its unique d=ord_{M_k}(r)/2, so e/d is
odd and M_k divides r^d+1. Ignore primes with odd order, and
M_k=r. Put Y≤d log r<2Y and K≤k<2K in dyadic bands. Let P(K,Y)
count the resulting pairs (k,d). We have K≤3Y for Y large,
and P(K,Y)≪K/log(2K) since k is prime and determines d.
We prove the complementary bound for K≥Y^(2/3),

    P(K,Y) ≪_r (Y/K)³ log(2Y).                                    (2)

## A determinant with two fixed primes and a varying divisor

Let x=2^k, y=r^(2d). Both are 1 modulo M_k. Set D=ceil(100Y/K)
and N=2D+1. Split the ranges of k and log y into boxes of widths
K/(100D) and K/100 respectively, requiring O(D²) boxes.
We show that within any box there is a nonzero polynomial

    F(x)+yG(x)=0,              deg F,deg G ≤ D                     (3)

valid at every selected point, with rational coefficients.

Take any N points. Use their rows of N integers

    x^i y^j − 1,           0≤i≤D, 0≤j≤1, (i,j)≠(0,0).

Let k₀,l₀ be the minimum k,log y among these rows, and put
I=Σ i=D(D+1), J=Σ j=D+1 over columns. The absolute determinant
is at most

    N! 2^[ I(k₀+K/(100D)) + J(l₀+K/100) ].

Each row has factor M_k. Subtract the column (D,1) from all
other columns. Each modified column is divisible by
2^(i k₀) r^(2j min d). These fixed prime factors are coprime
to every M_k. Hence if nonzero the determinant has binary log
at least

    N(k₀−1)+(I−D)k₀+(J−1)l₀.

Indeed the row factors divide the determinant as a product,
and so do the column factors. The lower bound exceeds the upper
one for all sufficiently large Y: the difference is at least

    (D+1)K−4Y−N−2(D+1)K/100−log(N!) > 0,

since DK≥100Y and log(N!)=O(D log D)=o(DK). Thus every maximal minor vanishes.
If there are fewer than N points dependence is automatic.
The columns represent independent formal polynomials because
each has its own nonconstant monomial. This proves (3).

## Counting points on the curve, uniformly in its coefficients

A nonzero F or G has at most D roots. Points with a vanishing
polynomial value can be removed at cost O(D) since k determines d.
If either polynomial is identically zero this finishes the box.
If −F/G is constant, all remaining points have the same d.
The distinct M_k divide r^d+1, so at most O(Y/K)=O(D) occur.

Otherwise take the lower envelopes of lines

    v₂(a_i) + i k

over nonzero coefficients of F and of G separately. Each has
at most D breakpoints since its slopes decrease. By elementary
lifting, for distinct d,d' in the band,

    v₂(r^(2d)−r^(2d')) = v₂(r²−1)+v₂(d−d') < T

for some integer T=O_r(log(2Y)). Discard k within T of any
breakpoint at cost O_r(D log(2Y)) points. Elsewhere the
winning line beats all others by at least T, since slopes
are distinct integers and the line stays minimal for distance
T in either direction.

On each of O(D) remaining intervals let a_i and b_j be the
winning coefficients for F and G. At every selected point,

    0 = v₂(y) = v₂(a_i)−v₂(b_j)+(i−j)k.

If i≠j this allows only one k. If i=j, the valuations of the
coefficients coincide and y≡−a_i/b_j modulo 2^T, interpreting
the quotient after cancelling the common power of two. This
follows by dividing each polynomial by its winning term, giving
1 modulo 2^T. Hence d is constant throughout the selected
points of this interval by the lifting bound.

Finally subdivide the intervals at poles and zeros of the
derivative of −F/G as a function of the positive real x, also
removing denominator zeros. The quotient rule gives O(D) cuts
in total since the ratio is nonconstant. Discard points on the
cuts. Strict monotonicity on each piece permits only one x
for a fixed d. This proves O_r(D log(2Y)) points per box
and establishes (2).

## Summing the boxes

For fixed Y bound Σ k/d in that band. Each K contributes at most

    O_r(K²/(Y log(2K)))

by the prime count, and also O_r(Y² log(2Y)/K²) when (2)
applies. Split at K₀=Y^(3/4) √log(2Y). Both bounds sum
geometrically to O_r(√Y) at this split.
Finally each pair (k,d) contributes to the left side of (1)
at most

    (k/d) Σ_{j≤X/d} 1/j ≤ (k/d)(1+log(X/d)).

Sum over Y through X log r. The dyadic bounds form a convergent
geometric series with a linear weight in the distance from the
top band, giving O_r(√X). Bounded initial bands cost O_r(log X).
This proves (1).

## Consequence for unitary perfect numbers

In the notation of [FixedSetOrders](FixedSetOrders.md), fix S and
δ>0. If E→∞, W=o(E) and log n≤(3−δ)E, its proof gives
M₊≥δE−o(E). Hence some r∈S₊ supplies simple Mersenne primes of
combined log weight at least δE/(2|S₊|), for all large E.
The case S₊ empty is impossible. Switching logarithm bases in
both heights has no effect on ratios. Since H_r≤E, this forces

    B_r(e_r) ≥ δ e_r log r/(2|S₊|).

For each fixed S and δ the union of possible such exponents
through X has cardinality O_{S,δ}(√X) and finite reciprocal sum.
This is a count of the possible exponent values of at least one
large contributing prime, not a count of unitary perfect numbers.
A single exceptional exponent can occur in many hypothetical
configurations. Nor does the proof bound the number of exponents
for which a fixed fraction is possible by an absolute constant.
