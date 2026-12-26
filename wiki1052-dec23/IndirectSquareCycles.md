# A power saving for reciprocal squares connected by arbitrary whole paths

Let n be unitary perfect. Write d(r) for the number of distinct rows
supplying the odd prime r, including the binary row if applicable.
Join two **split** odd squares p² and q² when each sends a copy to
the other's base, possibly through any number of odd whole powers.
A whole power is supplied in full by the preceding row. These paths
therefore stay inside the source's tree up to the final payment.
The final payment has valuation one because the target is split
and has exponent two. Count each unordered pair just once.

For X large consider X≤p<2X, with q>p unrestricted above. Except for at most

    O(X^0.999) + 2 Σ_{r ≤ X^0.999, r odd prime} d(r)                 (1)

pairs, **all** the following hold.

* q>X^1.99. The forward path has only powers of two as multipliers,
  so Cq=p²+A with C a power of two, 1≤A<C and C≤8X^0.01.
* On the reverse path **two or three distinct transitions** have
  odd factors in their multipliers. Each such factor exceeds X^0.999
  and there are at most three odd prime factors with multiplicity.

In particular when supplier counts are bounded the smaller bases
of the excluded pairs have reciprocal sum O(T^(−0.001)) above T
by dyadic summation. The larger bases in the remaining pairs have
reciprocal sum O(T^(−0.99)) for p≥T since p has at most two partners.
The [square sieve](SquareCycleTail.md) bounds the smaller bases
of the latter pairs in reciprocal weight without any supplier cap.
The estimate is unconditional and allows arbitrarily long paths.

## Removing small side factors

A path from p² to q is a list of equations

    x_i+1 = m_i x_(i+1),   x_0=p²,   x_l=q,

where m_i are even, and intermediate x_i are odd full powers.
In particular x_i≥2x_(i+1)−1 and

    (p²−1)/(q−1) ≥ ∏m_i ≥ p²/q.

Fix one path each way for each pair. A row is on outgoing paths
from at most one split root, by following whole parents backwards.
A root has at most two reciprocal partners, since its two incoming
copies have unique source trees. So pairs with any odd prime
r≤X^0.999 in any m_i cost at most the sum in (1), including its
factor two. This counts distinct paying rows even for high valuations.

## Counting binary strings on the paths

On any stretch with m_i=2^t_i only, the number of possible strings
of total exponent at most d is O(1.39^d). Here and below a string
can be empty. At most two vertices are powers of 3 or 5 because
the bases on a path are distinct. Separate off transitions touching
them. On each remaining stretch, all t_i except possibly the last
are odd. Indeed x_i and x_(i+1) must both equal 1 modulo 3 since
each has a successor prime to 3. Thus 2^t_i≡2 modulo 3.

Discard the final two transitions of a stretch if present. At the
other transitions both residues modulo 5 belong to {1,2,3}, since
each vertex and its successor are prime to 5. The possible transitions
are exactly

    t≡1 mod 4       1→1, 3→2
    t≡3 mod 4       2→1, 3→3.

Thus there are only boundedly many blocks of parts congruent to
1 or 3 modulo four, with a bounded number of unrestricted parts.
For ρ=1/1.39 the sum of ρ^t over t≡1 modulo four is
ρ/(1−ρ⁴)<1 and the sum for t≡3 is smaller. Hence the sum of ρ^length
over all strings, with length denoting the total exponent, is finite
by geometric summation over each block. This proves the bound.

Stop a binary path from z² when the cumulative exponent first
reaches or exceeds d. For the preceding partial sums
0=s_0<s_1<…<s_j<d, substitution yields

    z² ≡ −Σ_{i=0}^j 2^s_i  (mod 2^d).

The right side is odd and has at most four square roots modulo 2^d,
since for two odd roots one of their sum and difference has valuation
exactly one and the other is divisible by 2^(d−1). Thus for z≤Y
there are O(1.39^d (Y/2^d+1)) possible origins.

## Comparable bases

First take q≤Y=X^1.002. Each multiplier product is at most 2X^1.004,
so among all multipliers on each path there is at most one odd prime
factor with multiplicity after the small factors have been charged.
A purely binary path from z² has total exponent at least
d=floor(0.009 log₂ X) since z²/Y≥X^0.998. The preceding estimate
costs O(X^0.999) origins. Each accounts for at most two pairs.

## The remaining paths give shifted divisibilities

Write L=X^0.015. Each path now has one large odd multiplier factor
r>X^0.999. The product of its binary factors is at most
2X^0.005. Substitution up to and including the transition carrying
r gives p²+A equal to a multiple of the following vertex. Here A
is the sum of the preceding multiplier products including 1, hence
at most twice the binary product. The following vertex equals Cq−B
by expanding the remaining transitions backwards, with 0≤B<C and
C their product. Empty suffixes give C=1, B=0. Apply this both ways.

    v=Cq−B divides p²+A,      u=Fp−E divides q²+D,

where 1≤A,C,D,F≤L and 0≤B<C, 0≤E<F. Define

    M=E²+F²A,       N=B²+C²D.

Then v divides u²+2Eu+M and u divides v²+2Bv+N. Consequently

    N u² + M v² + 2NEu + 2MBv + MN = K uv.                       (2)

The numerator defining K is divisible by both u and v. Its reduced
denominator therefore divides gcd(u,v), which divides both M and N.
Since M,N≤2L³ and X/2≤u,v≤LY, we get

    2√(MN) < K ≪ L^5,      den(K)≤2L³.

The strict inequality follows from the positive constant term.
There are O(L^11) possible K by summing over denominators. The
six integer parameters give O(L^6) further choices.

## A uniform elementary count on each conic

Set Δ=K²−4MN. It is at least 1/(4L^6) by clearing denominators.
The centre (u₀,v₀) of (2) satisfies

    2Nu₀−Kv₀=−2NE,       2Mv₀−Ku₀=−2MB.

Both coordinates are nonnegative and O(L^15) by inversion.
Writing U=u−u₀ and V=v−v₀ gives

    (2NU−KV)² − Δ V² = −4N (MN+NEu₀+MBv₀).

The bracket is positive and O(L^19). As V≥X/3 for large X,
at least one of the two linear factors on the left has absolute
value at least √Δ V. Cancelling 2N when converting the other
factor to vertical distance gives at most twice the bracket divided
by √Δ V, hence O(L^19 L³/X). Every point lies in one
of the strips

    |U−((K±√Δ)/(2N))V| ≪ L^22 / X.

For each strip divide the v-range into intervals of length
cX/L^22 for a sufficiently small absolute c. Any triangle in
one such box has area below 1/2 by shearing off the slope.
Three lattice points there must therefore be collinear. No line
lies on the conic since its two translated linear factors have
nonzero constant product and are independent. There are at most
two points per box. The total per conic is O(L^24), since
v≤LY≤L²X. For fixed parameters u,v determine p,q uniquely.

Altogether this case costs O(L^41)=O(X^0.615).

## Unbalanced pairs

For q>X^1.002 the forward product is ≤8X^0.998. Thus after the
small factors are charged the path is purely binary. For q≤X^1.99
its total exponent is at least 0.01 log₂ X, so the binary string
bound with Y=2X and d=floor(0.009 log₂ X) again suffices.

Otherwise Cq=p²+A as stated, by expanding the forward path. In
particular q≤4X². The reverse product is O(X³), so at most three
odd prime factors occur with multiplicity. Suppose first it is
purely binary. Take d=floor(0.25 log₂ X), which the reverse
exponent exceeds. The binary string argument gives O(1.39^d)
possible residues for q modulo 2^d. For each of O(X^0.01) choices
of C,A (sum C over powers of two), p²≡Cq−A modulo 2^d then gives
at most four residues for p. Each gives O(X/2^d+1) integers,
so the total costs O(X^0.01 · 1.39^d (X/2^d+1)) = O(X^0.88)
pairs since each p has at most two partners.

Finally suppose only one reverse transition carries odd factors.
The binary stretches before and after that transition have total
exponent at most 2.001 log₂ X+O(1) because the odd part exceeds
X^0.999. As above, their two strings determine

    Fp−E | q²+D,        0≤E<F,   D≥1.

Here D is the sum of prefix products up to but excluding the
multiplier at that transition. The two strings have together
O(1.39^(2.001 log₂ X)) possibilities by multiplying their finite
weighted sums. For each and each forward C,A,

    Fp−E | (E²+AF²)² + D C² F⁴.

This follows by multiplying q²+D by C²F⁴ and substituting.
The right side is a positive integer of polynomial size in X.
Use the elementary divisor bound X^o(1). Indeed for every fixed ε>0,
ν+1≤r^(εν) for sufficiently large primes r and all ν≥1, with only
a constant loss per remaining prime. Each divisor determines p
and then q. The total is at most

    X^(0.01 + 2.001 log₂(1.39) + o(1)) = O(X^0.97).

This proves (1).

The [checks](check_indirect_cycles.py) exercise the arithmetic and
exhibit [indirect cycles](indirect_cycles.log), including one where
both paths have intermediate powers. The examples satisfy the path
equations only. No existence of a unitary perfect number with those
rows is claimed. The asymptotic proof is written, with no numerical
cutoff claimed for its implicit constants.

## Additional exact restrictions

For a single pair with l and m transitions respectively, write
Aq=p²+C, Bp=q²+E by backwards substitution. Here A,B are the
multiplier products and C,E are sums of the proper prefix products,
including 1. Thus C≥2^l−1 and E≥2^m−1. The odd integer D=AB−pq
satisfies

    Dpq=E p²+C q²+CE,       D>2√((2^l−1)(2^m−1)).

For direct pairs D=3 by [Fibonacci descent](FibonacciCycles.md).
This lower bound on the integer difference grows exponentially
in the total path length.

For any directed cycle of k≥2 distinct square rows with **direct**
payments, let I,O be the products of incoming and outgoing odd
payments across its boundary. Every base in the cycle and every
odd output prime is 1 modulo 4 by the order of a square root of
−1. Thus I and O are both 1 modulo 4. With b the smallest base,

    2^k O / I = ∏ (1+p^(−2)),       2^k O − I ≥ 3,
    O > 3 / (2^k ((1+b^(−2))^k−1)).

The first line follows by cancellation and the positive difference
being 3 modulo 4. For fixed k the required product outside the
cycle is at least a constant times b².

Finally, if a single tree rooted at p² supplies **both** copies of
a split q², the two distinct paying sites have a last common
ancestor x, possibly one of those sites. If x itself pays, then
x+1≥2q(2q−1) since the child leading to the second site is at least
2q−1. Otherwise two children each have size at least 2q−1, giving
x+1≥2(2q−1)². Hence p²≥x>(2q−1)² and p≥2q+1. Such complete
transfers cannot form cycles on their own.

## Arbitrary exponents on a longer cycle

Let distinct split roots p_i with full exponents e_i≥2 form a
directed cycle of length k≥2 through whole powers. Follow one
copy of the next base at the final transition of each path,
including any other copies in the multiplier. If l_i counts
transitions, substitution gives

    A_i p_(i+1) = p_i^e_i + C_i,       C_i ≥ 2^l_i−1,

where A_i is the product of path multipliers. With
W=∏ p_i^(e_i−1) and D=∏ A_i−W, multiplication and cancellation give

    D = W (∏ (1+C_i/p_i^e_i) − 1)
      > k (∏ C_i)^(1/k) ∏ p_i^(e_i−1−e_i/k)
      ≥ k 2^((Σ l_i)/k−1) (∏ p_i)^(1−2/k).

Use the first-order terms and AM–GM. Moreover 0<D<W since the
paths use disjoint rows before the next split root and their
joint abundance omits the binary row. Thus ∑ l_i < 1+log₂ W
and 2^(Σ l_i) divides W+D. These apply to all mixed exponents,
though they do not bound W independently of the roots.
