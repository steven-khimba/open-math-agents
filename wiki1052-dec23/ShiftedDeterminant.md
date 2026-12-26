# Simultaneously counting shifted prime divisors with varying cofactors

Fix distinct primes r,s. All logs are binary. For an odd prime q
write q+1=m s^k with s∤m. Count primes with k≥1, m≤2^L and
q dividing r^d+1 for d=ord_q(r)/2 integral. In dyadic bands

    K≤k log s<2K,     Y≤d log r<2Y,

write D=ceil(100Y/K). For Y sufficiently large, K≥Y^(2/3)
and 0≤L≤K/(100D), the number of primes is

    ≪_{r,s} D⁴ (1+L) log(2Y).                                  (1)

The dependence on the cofactor cutoff is logarithmic in 2^L.
No primality of the index k or logarithmic forms estimate is needed.

## Proof

We may assume K≤3Y. Repeat the boxes in
[MersenneDeterminant](MersenneDeterminant.md) with k log s
in place of k, x=m s^k, y=r^(2d). The same row factor q=x−1
is prime to r and s. The same column factors hold with s in
place of 2. The extra cost in the upper determinant bound is
I L≤(D+1)K/100, leaving a positive margin. Thus in each of
O(D²) boxes we have F(x)+yG(x)=0 of degrees at most D.
Take integral coefficients by clearing denominators.

Each x determines q and d. Discard at most D common roots.
If either polynomial is zero this already suffices. If −F/G
is constant, a single d supplies at most O(Y/K)=O(D) primes
by their product. Suppose henceforth the ratio is nonconstant.

### First restrict k using the s-adic valuation

Write c_i(y)=a_i+b_i y for the coefficient of x^i, ignoring
identically zero coefficients. Put w_i=min(v_s(a_i),v_s(b_i)),
with infinity allowed for a zero entry. For distinct d,d' in
the band,

    v_s(r^(2d)−r^(2d')) ≤ H = O_{r,s}(log(2Y)),

by lifting the exponent after extracting the fixed order modulo
odd s, or using r²≡1 mod 8 for s=2. Take H integral. For each i
at most one d has v_s(c_i(y))>w_i+H. Indeed after dividing by
s^w_i either the linear coefficient is a unit or the constant
term is a unit and the linear coefficient is a nonunit.
If both are units, two exceptional d would by subtraction give
v_s(y−y′)>H, impossible. With just one unit no cancellation occurs.
Remove these O(D) exceptional d, costing O(D²) points by the
product bound.

For remaining points the minimum of v_s(c_i(y))+ik must be
attained twice. Hence k is within H+1 of a breakpoint of the
lower envelope of w_i+ik. Otherwise the winning line beats
every other by more than H, by the distinct integral slopes.
There are at most D breakpoints, so O_{r,s}(D log(2Y))
possible k per box.

### Then count all m at each k by real variation

At fixed k, R(t)=−F(s^k t)/G(s^k t) takes the values r^(2d)
at the selected integers 1≤t≤2^L. Split the real interval at
zeros, poles and critical points, O(D) in total. Discard points
at the cuts, and also the nearest integer to the real part of
each root (real or complex) of numerator or denominator (both in a tie).
This costs O(D) points. On each interval the selected values
are strictly monotone, so their number is at most one plus
the variation of log |R| on the selected sequence divided by
2 log r.

Sum these variations over all intervals. By factorisation and
the triangle inequality each root z contributes at most the
total variation of log |t−z| on the entire remaining ordered
sequence. The distances decrease and then increase, are at
least 1/2, and their range has length at most 2^L. Thus each
root costs at most 2 log(1+2^(L+1)). This gives O(D(1+L))
points per k, proving (1).

## An exceptional set for large individual transfers

For fixed 0≤β<1 and (3+β)/4<α<1, the number of e≤X
for which some odd prime q dividing r^e+1 has

    k log s ≥ e^α,       log m ≤ e^β

is O_{r,s,α,β}(X^(4+β−4α) log(2X)).
In particular this set has finite reciprocal sum.

Indeed on Z≤e<2Z, take L=(2Z)^β. We have Y≪_r Z,
K≥Z^α/2, and K≤3Y. Thus K²/Y≫Z^(2α−1) dominates L,
and (1) applies for large Z. Each prime contributes at most
O_r(Z/Y) multiples of its half-order. Summing the resulting

    O_{r,s}(Z^(1+β) Y³ K^(−4) log(2Z))

geometrically in K and Y and then in Z proves the claim.
For r=s odd, the rectangle in [ReturnCopies](ReturnCopies.md)
already rules out these transfers eventually since 2α>1+β.
For r=s=2 we have k≤2 since 2 has odd order modulo primes
congruent to 7 modulo 8.

This result does not exclude many smaller transfers at one
exponent, or larger cofactors. Nor does a summable exceptional
set preclude an infinite sequence of unitary perfect numbers.

## Aggregate transfers, including many small primes

For any fixed C>0 and 1≤M≤X^C, write

    U(e,M) = Σ k log s

over distinct odd primes q|r^e+1 with q+1=m s^k, s∤m, m≤M.
Then

    Σ_{e≤X} U(e,M)/e ≪_{r,s,C} M √(X log(2X))       for r≠s,
                     ≪_{r,C} M log³(2X)              for r=s odd.

In particular, except on a set of exponents with finite reciprocal
sum, U(e,e^(1/2−ε))=o(e) for distinct bases and
U(e,e^(1−ε))=o(e) for equal odd bases, for every fixed
0<ε<1/2. Indeed on a dyadic interval ending at X the number
with U≥e^(1−ε/2) is O(X^(1−ε/2) log³(2X)), which suffices.

To prove this fix m. For distinct bases and Y≥log⁶(2X)
the determinant step works for K≥Y^(2/3) once X is large
in terms of C, since K/(100D)≫Y^(1/3). In each box apply
the elementary proof in [MersenneDeterminant](MersenneDeterminant.md)
to F(m t), G(m t) at t=s^k. Replace the valuation at 2 by
that at s and use the lifting bound above. Now each k
determines q, so this gives O_{r,s}(D log(2Y)) points per box.
The two bounds for Σ (k log s)/d at fixed K,Y are therefore

    O_{r,s}(K²/Y),   O_{r,s}(Y² log(2Y)/K²),

the first valid unconditionally by counting k. Split at
Y^(3/4) log(2Y)^(1/4) for a total O_{r,s}(√(Y log(2Y))).
The smaller Y bands cost O_{r,s}(Y) each by the first bound.
Sum with the harmonic weight for multiples of d as in the
Mersenne proof. The small bands cost O_{r,s}(log⁷(2X)),
absorbed in the asserted bound.

For equal odd bases m≥2. The rectangle bound gives
k≪_r √(Y log m), so counting k directly bounds the same
sum per Y band by O_r(log m). There are O_r(log(2X))
bands and the harmonic weight is O(log(2X)). Summing over
m finishes both estimates.

## Application to the even branch of the two-prime cut

Let a=v₂(n), b=v₃(n)>0 even, E=a log 2+b log 3→∞ and
log n=2E+o(E) along unitary perfect numbers. Fix 0<ε<1.
Outside a set of b with finite reciprocal sum, simple primes
q dividing 3^b+1 with

    q+1=m 3^k,     3∤m,     m>b^(1−ε)

must together supply b−o(b) copies of 3, despite having
Σ log m=o(b). In particular their count is o(b/log b).

Indeed [TwoStepCut](TwoStepCut.md) gives a=o(E). The outside
rows q>3 have height b log 3+o(b) and must pay b−o(b)
copies to 3, as the binary row has height o(b). The sum of
their output logs exceeds their height by at most log 2.
Consequently the total log of their parts coprime to 3 is o(b).

Repeated rows have o(b) height. To see this, for exponent f≥2
the payment to 3 in bits is at most log(q+1)+log f by lifting
(and is zero for even f). This is at most (f log q)/2 plus
O(1+log f). The errors sum to o(b) by concavity, since
Σ f=O(b) and the number of distinct outside primes is o(b)
by the factorial bound. Thus any substantial repeated height
would contradict the preceding output budget. Simple primes
outside the divisors of 3^b+1 have total height o(b) since
they must be supplied by rows other than 3, whose combined
output log is b log 3+o(b), of which b log 3 bits go to 3.
Apply the equal-base aggregate estimate to the remaining
simple primes. The count follows by dividing the cofactor
budget by (1−ε) log b.
