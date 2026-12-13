# Odd prime valuations in sums and differences of powers

## Transfer from the Erdős wiki

The [Problem 364 entry](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0364) points to [Tsz Ho Chan, A note on three consecutive powerful numbers, Integers 25 (2025), A7](https://math.colgate.edu/~integers/z7/z7.pdf). Chan factors the two neighbours of a cube, handles the shared prime 3, and uses the small number of odd valuations to force squares. His Theorem 1 concerns consecutive integers. Here we retain the factor separation and replace the consecutive-square estimates by four elliptic curves. This is a separate argument for two variables. No priority claim is intended.

The [wiki's #939 connections note, Theorem 3 and Corollary 3.1](https://erdosproblems.ai/wiki/research/erdos_939/connections) also explains how the #940 polynomial-factor test combines with Mason–Stothers. In particular a nonconstant polynomial identity evaluated on all sufficiently large inputs of a progression cannot give such a coprime family. That test does not rule out an individual integer solution. The [#938 Pell discussion](https://erdosproblems.ai/wiki/research/powerful_numbers_and_products) concerns powers of exponent at least two and does not guarantee exponent four.

## Statement

Let x>y≥1 be coprime. Write N=2^a 3^b with a≥2 and b≥0. Let ωₒ(z) count distinct primes **p > 3** having odd valuation in z. Then

    ωₒ(xᴺ−yᴺ) ≥ ab + a − 2 + δ,
    ωₒ(xᴺ+yᴺ) ≥ b + 1,

where δ=1 for opposite parity and 0 otherwise. One can absorb any additional factor of the exponent into both bases. For #939 each prime counted in a 4-full term must occur to exponent at least five.

For instance if two of the three terms are twelfth powers of opposite parity, their difference, when it is the third term, requires at least three such primes. Their sum requires at least two. The difference bound for two odd twelfth powers is two. The numerical counts for opposite parity are attained without 4-fullness by 2¹²−1=3²·5·7·13 and 2¹²+1=17·241.

## A replacement for the one-variable square test

For coprime distinct positive U,V write

    Qₛ(U,V) = U⁴ + s U²V² + V⁴,    s = ±1.

Neither Qₛ is a square or three times a square. Indeed Qₛ=d z², d in {1,3}, gives the point

    X=d(U/V)²,    Y=d²Uz/V³,    Y²=X³+sd X²+d²X.

Here is a short rank and torsion check. For Y²=X³+AX²+BX use the classical 2-isogeny descent of [Silverman and Tate](https://link.springer.com/book/10.1007/978-3-319-18588-0). The two square-class image sizes multiply to 2^(rank+2), with dual coefficients −2A and A²−4B. The first image has only positive classes dividing d², the dual only signed classes dividing −3d². At d=1 this bounds the product by 1·4.

At d=3 and s=−1 the first image cannot contain 3. Such a point requires 3z²=u⁴−u²v²+v⁴ for coprime integers u,v, impossible modulo 3. At d=3 and s=1 the dual image contains −3 from the point (0,0), but cannot contain −1. The latter would require

    w²=−u⁴−6u²v²+27v⁴

for coprime u,v. Modulo 3 forces u=3t. The right side becomes 27(v⁴−2t²v²−3t⁴), of valuation exactly three, impossible. Thus in either case the product is at most four, proving rank zero.

At 5 and 7 the two good reduction orders are 8 and 8 for d=1, and 4 and 8 for d=3, by direct counting. Hence the torsion order divides 8 or 4 respectively by prime-to-characteristic injection. There is only one nonidentity point of order two. A point doubling to it must have X²=d² by duplication and thus X=d. For d=1 a point of order eight would therefore double to abscissa 1. Its abscissa would solve

    X⁴−4X³−(2+4s)X²−4X+1=0.

Neither possible rational root ±1 works. Thus all nonzero finite abscissae are d, forcing U=V. The four checks can also be replayed with gp -fq chan.gp.

We also use that U⁴+V⁴ is neither a square nor twice a square for unequal positive U,V. The square case is Fermat's theorem. For twice a square use the same map with s=0,d=2. The curve Y²=X³+4X has rank zero by [the same descent](square-index.md), and exactly four rational points by injection at 3 and 7 and the order-four point (2,4). The only nonzero finite abscissa is 2.

## Assigning distinct primes

Every Qₛ above is odd and has a prime p > 3 of odd valuation by the square test. At any such prime p the ratio U/V has order 3 or 6 for Q₊, and exactly 12 for Q₋. Indeed (U²−V²)Q₊=U⁶−V⁶ and (U²+V²)Q₋=U⁶+V⁶. A common prime of either pair of factors could only be 3. The bases are units at p.

For each j from 1 through b, take the following a factors of the difference.

* Q₊ with U=x^(3^(j−1)), V=y^(3^(j−1)). The order of x/y at its chosen prime is 3ʲ or 2·3ʲ.
* For every i from 2 through a take Q₋ with U=x^(2^(i−2)3^(j−1)), V=y^(2^(i−2)3^(j−1)). The order of x/y is 2ⁱ3ʲ.

These orders follow from ord(t^m)=ord(t)/gcd(ord(t),m). They are disjoint between entries. Each chosen valuation is unchanged in the full difference. Indeed each factor first contributes its full valuation in U⁶∓V⁶, and the remaining powering uses only 2 and 3. The quotient in the difference of powers is then a unit at p. This gives ab distinct primes.

For i from 3 to a the factors x^(2^(i−1))+y^(2^(i−1)) are sums of fourth powers. They have valuation at 2 at most one, are prime to 3, and are neither squares nor twice squares. Each supplies a further prime of odd valuation of order 2ⁱ, by the same powering argument.

For opposite parity, x⁴−y⁴ is odd. If 3 divides xy then it is prime to 3 and is not square by Fermat's right triangle theorem. Otherwise x²+y² is 2 modulo 3 and hence nonsquare. It is odd and coprime to x²−y². Either way a prime p > 3 of odd valuation occurs with order dividing four. Its valuation is unchanged after powering. This supplies δ.

For the sum take just the last row i=a+1, namely the sum of fourth powers x^(2^a)+y^(2^a), followed by the Q₋ factors for j=1 through b with i=a+1. The successive factorizations of a sum of cubes supply these factors with disjoint prime orders 2^(a+1)3ʲ for 0≤j≤b, giving b+1 primes.

The argument covers arbitrary heights but requires two terms to be perfect powers with a shared exponent divisible by four. A general 4-full number need not be a fourth power.

## Finite checks

Run gp -s 64000000 -fq chan_check.gp to compare the bounds with direct factorisation on 807 choices of (a,b,x,y), checking both signs. The seven output rows in chan_check.log show minimum observed excess over the claimed lower bound. None is negative. This is a check of the formulas, not the proof.
