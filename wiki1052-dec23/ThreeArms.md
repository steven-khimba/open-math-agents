# Two paths outside fixed bases, and a sparse third path

A pure path consists of full odd prime powers of a unitary perfect
number n, with steps X ↦ 2^u X−1 for positive integral u. All bases
are distinct. Fix a finite set S of odd primes. Remove the full
powers whose bases are in S. Their exponents are unrestricted.

**Two paths.** Only finitely many n have the remaining rows covered
by at most two disjoint pure paths.

**Three paths.** For covers by three nonempty disjoint pure paths let
Y be the largest of the three starting values. The number of distinct
Y in [Q,2Q) for Q≥2 is

    O_S(Q^0.958380).

In particular the sum of reciprocals of the distinct possible Y
converges. This counts starting values, not the numbers n. Even a
fixed Y might still support infinitely many examples on three paths.

These results use the finite checks in [FixedPowerArms](FixedPowerArms.md)
and [ThinTargets](ThinTargets.md) respectively. No uniformity in S
is asserted.

## Bounding the exceptional powers for two paths

Assume an infinite sequence and pass to a subsequence with a=ν₂(n)
tending to infinity, as justified in FixedPowerArms. Each exceptional
power is absent, constant or tends to infinity on a further subsequence.
Remove the constant powers in [ChainSeparation](ChainSeparation.md).
The growing exceptional powers have total reciprocal mass tending to
zero. Thus two paths are necessary and both heads are bounded, since
a path starting at x has reciprocal sum at most 2/(x−1). Fix the heads.

Every prime dividing 2^a+1 belongs to S or is a top base, since
every nontop path row is already supplied in full by its successor.
Thus ω(2^a+1)≤|S|+2. For each fixed r in S, ν_r(a) is bounded.
Indeed write a=d r^t, r∤d. For j=1,…,t the factors

    (2^(d r^j)+1)/(2^(d r^(j−1))+1)

are greater than r (already (2^r+1)/3>r for r≥5, with equality
at r=3,j=d=1). Each has r-valuation at most one by reduction modulo
r and odd lifting. A prime other than r in a previous layer cannot
occur again, by evaluating the alternating quotient at −1. Hence
t≤|S|+3. This bounds ν_r(2^a+1) by lifting from the first exponent
giving −1 modulo r, when one exists.

Let T be the greatest exponent present on S, or 1 for the empty set.
For any distinct r,s in S, ν_r(s^e+1) is at most a fixed constant
plus log₂ T for e≤T, by the same lifting argument. The only other
possible inputs are the two fixed heads, since internal path outputs
go entirely to their predecessors apart from powers of two. Thus
T≤O_S(1+log T)+O_heads(1), so T is bounded. The exceptional powers
now lie in a fixed finite set. FixedPowerArms gives the contradiction.

## Three paths and the dependence on the binary exponent

Again the two smaller heads are uniformly bounded. Otherwise the same
subsequence argument leaves at most one path of nonvanishing mass.
Write their heads as p,q and their normalised endpoints as α,β.
Write z for the sum of negative-digit magnitudes on the third path,
so its normalised endpoint is Y−z, with 0≤z≤1. Telescoping gives

    αβ = C (Y+1)/(Y−z),
    C = (p+1)(q+1) (1+2^(−a)) ∏_{r in S present} (1+r^(−e_r)) / 2.

There are only polynomially many relevant choices of C in log Q
to precision O_S(Q^(−2)). Indeed discard every reciprocal below Q^(−2)
in its definition. The remaining exponents have O(log Q) choices
each. All resulting centres stay in a compact subinterval of (0,∞).

For clarity the digit-block count of ThinTargets still holds with a
polynomial loss for full powers. Each of the finitely many primes
tested by that certificate (including 3 and 5) can occur as the
base of a vertex at most once. Cut the word at these exceptional
vertices, separating the incoming and outgoing steps. Each such
step has at most N+1 possible restrictions to a block of N bits
(a string of zeros with at most one final mark). On intact runs the
modular arguments require only coprimality to the tested primes.
Allow the first transition to enter the stable mod 3 class, then
the bounded number of mod 5 transitions as in ThinTargets. Initial
and final partial steps also have O(N+1) possibilities. Summing
over the bounded number of cuts and their positions gives at most

    poly(N) λ^N,    λ=1.180661,

distinct N-bit blocks, uniformly in the starting point. Finite
endpoints are padded with zeros.

Take N=ceil(log₂ Q). For each rounded C the product αβ is within
O_S(1/Q) of C. At precision N the first path has at most
poly(N) λ^N prefixes. Given one, the second has O_S(1) prefixes
by the dyadic grid and α≥p−1. Extend both to 2N bits and take
just N bits of z. Altogether this costs at most poly_S(N) λ^(4N)
choices, including the centres. The error in z is at most 2^(−N),
which changes the product by O_S(Q^(−2)). For each choice with
truncated z₀ the consecutive values of C(Y+1)/(Y−z₀) differ by

    C(1+z₀)/((Y−z₀)(Y+1−z₀)) ≫_S Q^(−2).

Hence only O_S(1) integers Y fit each choice. Since
4 log₂ λ = 0.95837915… < 0.958380, the polynomial factor is
absorbed by the strict margin. This proves the claimed count.

[Exact controls](check_three_arms.py) bound the logarithm by rational
series, test the layer argument and check the spacing formula on finite
samples. [Output](three_arms.log).
