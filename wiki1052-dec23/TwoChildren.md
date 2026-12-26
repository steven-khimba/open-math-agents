# Two Mersenne children force a large order

Here is a partial result for the slow-growth branch of Erdős 1052. The argument uses integer relations and polynomial elimination. It does not depend on abc.

**Proposition.** Suppose s,t ≥ 2 are distinct integers and

    r = 2(2^s−1)(2^t−1)−1

is prime with r dividing 2^a+1, a ≥ 1. Then

    s+t < 77 a^(2/3).                                           (1)

The Mersenne factors need not be prime. Thus for an exact seed row r with these two children the larger index is O(a^(2/3)), even when the smaller is comparable. In particular any o(a^(1/3)) such rows can carry only o(a) bits in total. This gives a rate for a case of the [positive series argument](../erdos1052-research/research/erdos1052/erdos1052-h2-positive-series-2026-12-13.md). The bound does not handle arbitrary coefficients or an unbounded number of children per row.

## Two short relations

Let d be the order of 2 modulo r and M=s+t+1. Since 2^a is −1 modulo r, d is even, d divides 2a and 2^(d/2) is −1 modulo r. Already r>2^(M−1)+1 since s,t are distinct and ≥2. Thus d/2 ≥ M.

Consider the kernel of (h,i,j) ↦ h+si+tj modulo d on integer triples. Let u be a shortest nonzero kernel vector in sup norm, of length l. By pigeonhole on [0,floor(d^(1/3))]^3, l ≤ d^(1/3). Put b = ceil(2 sqrt(d/l)). There is a second kernel vector v independent of u with length ≤ b. Otherwise each residue among the points in [0,b]^3 occurs at most 1+b/l times, since its points lie on one line parallel to u and are separated by at least l in a maximal coordinate of u. But (b+1)^3 > d(1+b/l), since b ≥ l and b² ≥ 4d/l. Thus

    l b ≤ 3 d^(2/3).

If either vector has i=j=0, then d ≤ b and the desired bound follows immediately. For any remaining vector of length L, set

    y(X) = (2X−1)/(2X−2),
    P(X) = 2^(h+) X^(i+) (2X−1)^(j+) (2X−2)^(j−)
         − 2^(h−) X^(i−) (2X−1)^(j−) (2X−2)^(j+),

where plus and minus denote the positive and negative parts. The relation is 2^h X^i y(X)^j = 1 away from 0,1,1/2. This rational function is nonconstant by its orders at 0 and 1. The degree of P is ≤2L and its coefficient 1-norm is ≤2^(4L). Both polynomials vanish modulo r at x₀=2^s because y(x₀)=2^t there. None of the three exceptional points coincides with x₀ modulo r, by d ≥ 2M.

## Common complex roots

Suppose x is a common complex root away from 0,1,1/2, and y=y(x). If the two (i,j) projections are dependent, eliminating them gives 2^h'=1 with h' nonzero, impossible by independence. Otherwise the two relations imply x^D and y^D are integral powers of 2, possibly negative exponents, for some positive D. Also

    (x−1)(y−1)=1/2.                                             (2)

Thus x and y have constant absolute value across their conjugates. For |x|=R and Re x = z,

    |y|² = (4R²−4z+1)/(4R²−8z+4).

Except at R²=1/2 this fixes z, so x has at most two conjugates. We first exclude this nonexceptional case.

* For real x, its conjugates can only be x itself, so x and y are rational signed powers of 2. For x−1 to be a signed power of 2 one needs x in {2,1/2,−1}. The middle value is excluded and the others give y=3/2 or 3/4.
* For nonreal x put N=x times its conjugate and T equal to its trace. Then N and 1−T+N are positive integral powers of 2 allowing negative exponents. Indeed both x and y are units over the ring of integers with 2 inverted, and (2) makes x−1 a unit there too. Alternatively multiply each by a suitable power of 2 to make it an algebraic integer and use the norm product in (2). The number T²/N is rational and an algebraic integer since it is 2 plus a root of unity and its inverse. It lies in {0,1,2,3}, with 3 impossible since N is a power of 2 and T is rational.
* If T=0 then 1+N a power of 2 forces N=1. If T²=N, write N=2^(2j), T=±2^j. For j positive, 1−T+N is odd and greater than one. For j negative divide by N to get the same obstruction. Hence j=0 and T=1. If T²=2N write N=2^(2j−1), T=±2^j. For j≥1 the odd integer 1−T+N can only equal one, forcing j=1,T=2. For j≤0 divide by N, obtaining 1−(±2^(1−j))+2^(1−2j), an odd integer that can only be one for j=0,T=1, the exceptional radius. In the three nonexceptional cases (N,T)=(1,0),(1,1),(2,2), the norm of y is respectively 5/8, 3/4, 5/4. None is a power of 2.

At the exceptional radius both x and y have modulus 1/√2. Write x=ζ/√2 and y=ξ/√2 with roots of unity ζ, ξ. Equation (2) becomes

    ζξ+1 = √2(ζ+ξ).

All conjugates satisfy |ζ+ξ| ≤ √2. If ζ/ξ has order k, some conjugate sends it to exp(2πi/k). Thus 2|cos(π/k)| ≤ √2 and k is 2, 3 or 4. Squaring absolute values gives 2+2 Re(ζξ)=2(2+2 cos(2π/k)).

* k=2 gives y=−x and 2x²=1.
* k=3 gives (2xy)²=−1 and x³=y³.
* k=4 gives 2xy=1.

No such common root can survive at x₀ modulo r. In case k=2 the order d would divide 2s+1, impossible. In case k=3 we would have 2^(2M)=−1 modulo r and d dividing 3(s−t). Then d divides 4M but does not divide 2M. Since d≥2M this forces d=4M, exceeding 3|s−t|. Case k=4 requires d dividing M.

To make this reduction precise, take any primitive irreducible integer factor of the common polynomial gcd. For exceptional roots the relevant polynomial identities above, after clearing denominators, are divisible by the factor in ℤ[X] by Gauss's lemma. Hence a zero of that factor at x₀ would imply the same identities modulo r. The factors for 0,1,1/2 have already been excluded.

## Elimination with a nontrivial gcd

Call the polynomials P,Q and their degrees m,n. If either polynomial is a nonzero constant then r is bounded by its 1-norm, which suffices. Otherwise let G be their primitive polynomial gcd of degree g. Consider the integer coefficient matrix of (A,B) ↦ AP+BQ for deg A<n, deg B<m. Its rational rank is m+n−g by cancelling G and using coprimality. Modulo r its image is in the span of X^j G for 0≤j<m+n−g and every image polynomial vanishes at x₀. Since G(x₀) is nonzero modulo r, this forces a drop of rank even if the leading coefficient vanishes. Thus r divides every maximal nonzero rational minor. The determinant expansion via Hadamard gives

    log₂ r ≤ n·4l + m·4b ≤ 16 l b ≤ 48 d^(2/3).

As r > 2^(s+t) and d ≤ 2a, this proves (1).
