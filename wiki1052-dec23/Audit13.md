# A fourth-order extension and shorter compulsory paths

I checked [Packet12](Packet12.md), [Tower12](Tower12.md) and
[Fork12](Fork12.md) as conditional arguments. I found no fatal
problem under the stated height and field assumptions. I have not
verified the external geometric proofs. Here are two improvements.

## The exact missing pure order four at the starting line

For positive odd D, N≥1 and b≥0,

    (2^b X^N+1)² + D²

is irreducible over ℚ **if and only if** D>1 or gcd(N,2b−1)=1.
For the necessity and sufficiency, any root recovers i up to sign.
Over ℚ(i) test the binomial with right side β=(Di−1)/2^b.
The valuation at 1−i is 1−2b, so neither a square nor −4 times
a fourth power is possible. If β is a p-th power for odd prime p,
taking norms shows that every odd prime in D²+1 occurs to a
multiple of p. As the 2-adic order is one, D²+1=2Z^p. The
[Størmer–Cohn result quoted by Yamada, Lemma 2.4](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)
excludes D>1 for odd p. Only the odd-exponent case of that
external theorem is needed. When D=1 the element β is a unit
times (1−i)^(1−2b) in the Gaussian field, and every Gaussian
unit is a p-th power. The binomial criterion gives the assertion.

Thus Packet12 also covers m=4 when h=2 and D>1 eventually, or
when the least odd prime divisor of 2a−1 tends to infinity.
Indeed for b=a mod N the gcd test stabilises favourably for
each fixed N in the latter case. The excluded example N=3,b=2,D=1
is genuine. A direct SymPy test over 1≤N≤18, 0≤b<N and
D in {1,3,5,7,9,13,17,239} agreed in all 1,368 cases, including
32 reducible cases, using Poly((2**b*x**N+1)**2+D**2,x,domain=QQ).

**Extension on a tower.** Permit a step with h_i=2 if A_i=1<B_i.
All earlier continuing h_j need only be at least two. The inverse
valuation update of Tower12 is valid also at h_j=2, since
(1+t)/2<1 and the linear term in (1+u)²−1 has higher valuation
than the quadratic term for 0<ν₂(u)<1. The first t can be 1/2.
Thus the degree and nonsquare assertions persist. The norm to
ℚ(i) is a rational multiple of 1−B_i i. At each odd prime
dividing 1+B_i² only one of the conjugate Gaussian primes divides
1−B_i i. Taking the quotient by its conjugate cancels the
rational multiple and shows that a putative odd p-th power forces
1+B_i²=2Z^p as before. This applies to either starting polynomial.

If A_i=B_i=1, put d=deg F_i, λ=ν₂(1/lc(F_i)), with lc the leading
coefficient, and let 2^w be the original variable. The norm of
α/2^b to ℚ(i) has order 1+2λ−2bd at 1−i. Thus another sufficient
condition for a continuing step with h_i=2 is that the least odd
prime divisor of |2dw−2λ−1| tends to infinity, by b=w mod N.
Here all previous denominators D_j are one, since c_j≤1 and
equality at the next stage requires c_j=D_(j+1)=1. Consequently
λ is fixed. I do not infer irreducibility for general 1<A_i<B_i
at h_i=2. The higher-order abc estimate does not give a positive
exponent gap at h=2. Any use of a step with h_i=2 must count its
growth factor as two and adjust a depth estimate accordingly.

## A sharper deletion count in Fork12

Keep the original stopping tests for now. Assume a subsequence
violates the tail alternative with fixed ε>0. As in Fork12 use
an ultrafilter and bounded radical rate. Let t be two if ν₂(a)=1
and one otherwise, and write

    w=1/(Mt),     g=t(τ(M)−1),     K'=k−g.

Here τ counts positive divisors. Then K'≥1. There is a path to
the asserted small-2-part prime of length **at most K'**. If r
of the t starting factors are realised by primes of the initial
field, one may replace K' by ceil(K'/r). Therefore k≤g forces
the tail alternative alone. For K'=1 the exponent bound H may
be taken as two, since the finite exceptional test is impossible
at the initial prime. By the preceding extension it may be taken
as one for K'=1 if all realised starting cofactors are >1
eventually, using Størmer–Cohn. The same applies if the displayed
roughness test covers every starting cofactor equal to one.

To prove this, use the actual-removal version of the slot list of
[Diffuse10](Diffuse10.md#the-exact-list-of-possible-concentrated-contributions).
The fixed odd divisors of a are precisely the divisors of M.
The list therefore consists of t slots of weight φ(j)/(Mt) for
each j dividing M, since φ(rad j)/rad j = φ(j)/j. Their sum
is one. Each of the g slots for j>1 has weight at least 2w≥1/M.
Each must be realised and deleted. Otherwise the tail has at least
that slot's weight, including any diffuse replacement. At least
one starting slot must also be realised and deleted. The diffuse
rate is at least (t−r)w, and at most K' deletions remain available.

Continue all r realised chains. If the test fails at a given
prime, its next shift has radical rate at least 4w>1/M. It must
have an initial-field prime divisor by the simultaneous charge,
so the whole next rate is realised. No continuing child coincides
with a binary slot. Indeed in the linear variable every root of
the new polynomial has 2-order strictly positive by the inverse
calculation, whereas the roots of X^M+1 have order zero. In
the split variable the new order is (t₀−1)/2>−1/2 for some
0<t₀<1, whereas every root of (4X⁴)^M+1 has order −1/2.
In each case a nonzero small resultant excludes a common prime
of positive rate. The starting primes are also distinct from
the other slots by the original binary factorisation.

In the split case the two chains remain disjoint. Their polynomials
in X have positive leading coefficients and opposite signs of
the next-to-leading coefficient, inherited from 2X²±2X+1 by
taking powers, adding a constant and dividing by positive scalars.
Each numerator polynomial is irreducible by Tower12 at N=1,b=0
or by the initial quadratic discriminant. Thus two equal-degree
polynomials on opposite chains cannot share a factor, and different
degrees are automatically disjoint. Again their nonzero resultants
are small. Within a chain the rates strictly increase.

Put d=ceil(K'/r). Failure of the test at every vertex of depth
one through d produces r(d+1) distinct primes at depths through
d+1. At least r remain after the K' available deletions, of
combined rate at least rw. Adding (t−r)w diffuse rate contradicts
the assumed tail. This proof works also if one permits precisely
the extra h_i=2 steps justified above, since then the new radical
rate is still at least 2w≥1/M, strictly above the assumed tail.
The original absolute H remains valid as a relaxed conclusion.

## Checks and boundaries

The pure-order width calculation in Packet12 for p≥5 gives at
most (16/5)2^(−3/5)<√8. In the mixed case h=2 and odd b,
the replacement by Dξ+η uses 2=η(1−η)², so does not assume a
square root of 2 in that field. In Tower12 the denominator
divisibility follows from coprimality with (A_i^h+B_i^h)/2.
The abc gap is 0.65h−2.1≥h/8 precisely for the stated range
h≥4. The resulting finite exceptional list is not enumerated.
At a variable stopping test one takes the ultrafilter on the
pointwise condition, and a finite-list case fixes the triple.
Statements along a failing subsequence suffice by contradiction.

I reran both original scripts and reproduced 288 pure and 548 mixed
specialisations, the exceptional degree split, 44 tower valuation
tests and 156 irreducible substitutions. The checks do not prove
the external inequalities or exclude the large-tail alternative.
