# The exceptional path and a large odd multiplicity

Use [SixFermat](SixFermat.md) and [FermatRelation](FermatRelation.md).
Write a=ν₂(n) and F=2^a+1=Z p^g with Z=z^v the top over the growing
head Y. Put C=(Y+1)/2=p^h D, e=g+h and Z=1+2^t(C−1). All logarithms
are binary. In an infinite six-path sequence the following hold
eventually, using the earlier computer-assisted reductions.

* Every base on the Y path tends to infinity. Every nonhead on
  it has exponent in {1,2,4,…,16384}. Also t≤11. If e=2 then
  t≤3, v is odd, and every nonhead on this path is prime.
* Either v is a power of two at most 16384, including one, or
  **v itself is a growing odd prime r of size comparable to a/log a**.
  The latter case requires t=1, the two-top branch of SixFermat and
  an unseeded ordinary top r^f, where f is a power of two between
  4 and 16384. With N the part of D on bounded tops,

      z = 2N r^(f−1) − 1,      r | 2^(a−1)+1,      r≡2 mod 3.

  In particular every fixed odd divisor of v greater than one is
  excluded. In this alternative only O(J/log J) indices log a≤J occur
  across all solutions through six paths.
* With the additional external rational abc input, v=1 in all
  cases. This last assertion is separate from the preceding ones.

As usual it suffices to extract subsequences fixing bounded data
and letting the other parameters grow. The two-top branch means
there are two growing tops outside the binary recipients.

## 1. Fixed primes disappear from the entire Y path

The vertices are T_j=1+(Z−1)/2^j for 0≤j<t≤12 with Y=T_(t−1).
All tend to 1 in the 2-adic sense by the Fermat divisor congruence.
At Y itself, a fixed base b with Y=b^s would force ν₂(s)→∞ by
lifting. But some fixed prime q|N divides C since N≡2 modulo 3.
Then the order of b modulo q has 2-part exactly 2^(1+ν₂(s)),
impossible.

At a nonhead T_j=b^s, the base cannot be Mersenne for large a
unless s is even, since T_j≡1 modulo 4. In all cases s is a
power of two by [lifting](FixedPowerArms.md#2-small-bases-on-a-pure-path).
If b is fixed, s→∞. Thus T_j≡1 modulo 2^32−1 eventually unless
b is one of 3,5,17,257,65537. This is excluded by FermatRelation.
The prime 3 is simple, and at j=0 the base z already grows.

For the other four possible fixed bases use the primes
l=5,11,13,19,37,29. For each of these 2 is primitive and
p^e≡1 modulo l. Indeed the compulsory initial unit steps from
p^e on its ordinary path cover a whole period, as in
[MovingIndex](MovingIndex.md#when-b-tends-to-infinity). No such
large nonhead can be a power of the fixed non-Mersenne l.
Consequently p is in the subgroup of order d, the 2-part of l−1.
Hence at every l,

    (1+2^j (b^s−1))^d ≡ (1+2^a)^d mod l.

[The small replay](check_two_prime_gap.py) enumerates 1≤j≤10
and the joint residues of a,s modulo 1260, the lcm of the l−1.
Both exponents are large powers of two. All 5,760 cases fail
[these tests](two_prime_gap.log).

Thus every path base grows. If t=12 all twelve residues modulo 13
are nonzero, forcing Z≡1 by the same primitive-root argument. This
contradicts Z^4≡F^4 modulo 13 since F has order six there.
At any nonhead an exponent divisible by 32768 would give the
vertex 1 modulo 3,5,17,257 and ±1 modulo 65537. The negative
sign would make its predecessor divisible by 65537, impossible.
The positive sign is excluded by FermatRelation.

If e=2, p≡±1 modulo 5 and F≡2, so Z≡±2. Thus v is odd.
For Z≡2 the vertex at j=2 would vanish modulo 5. For Z≡−2
the vertex at j=3 would vanish, and the vertex at j=1 is
2 modulo 5, a nonsquare. This proves the e=2 assertions.

## 2. Splitting an odd divisor of v

Suppose an odd prime r divides v. By §1 we must have t=1, so Y=Z.
Write

    w=z^(v/r),      B=(w+1)/2,      G=(w^r+1)/(w+1),
    C=B G,          F=w^r p^g.

Both factors grow and both tend 2-adically to one since w≡1 mod 4a.
Their gcd divides r, and if r divides B it occurs once in G
by lifting. We have r≤v≤(a+1)/log(4a), so r<p and the p-part
p^h of C lies in a single factor.

Neither factor can equal p^h. Indeed if B=p^h, then
ν₂(B−1)=ν₂(w−1)−1. Since g,h,r are odd,

    a = ν₂(F^h−1) = ν₂(w^(rh) B^g−1) = ν₂(w−1)−1,

impossible since w^3≤F. If G=p^h, the integer polynomial
P(x)=x^(rh)((x^r+1)/(x+1))^g satisfies P(1)=1 and

    P'(1)=rh+g(r−1)/2.

This positive integer is O(r)=o(a) by the bound on e. Thus
ν₂(P'(1))<ν₂(w−1), and Taylor expansion with integer coefficients
gives

    a = ν₂(P(w)−1) = ν₂(w−1)+ν₂(P'(1)) ≤ log w + O(log a),

again impossible. More generally neither factor can consist solely
of a bounded part and an optional p^h. The bounded part would be 1
by taking the 2-adic limit, and both factors grow.

Let X_i be the one or two growing tops without binary payment and
A_i the fixed part of X_i supplied by the five small heads. Then

    C = N p^h ∏ (X_i/A_i).

Every prime of A_i is below 2^52. If there are two X_i the same
holds for N. If each X_i/A_i were allocated intact to B or G,
each factor would require one of them by the preceding paragraph.
Thus there would be two, one in each factor. Passing to 2-adic
limits would give each X_i a rational limit with only primes below
2^52 in numerator and denominator, contrary to [TwoLimits](TwoLimits.md).

Thus r divides B and one X_i=r^f is split. The single copy of r in
G cannot be the whole growing contribution there outside p^h if r
is fixed. In this fixed-r case the other X must occur wholly in G.
Then X has limit A_X/(r N_G) where N_G is the part of N in G.
If r≤6.7·10^15 this contradicts TwoLimits. Otherwise r is the
largest denominator prime, and would have to be Wieferich.
But a growing ordinary power of a fixed base requires a Mersenne
prime by [FixedPowerArms](FixedPowerArms.md#2-small-bases-on-a-pure-path).
For r=2^m−1 prime the order is m and ν_r(2^m−1)=1. Thus r grows.

## 3. The only possible split

Every prime l other than r in G has ord_l(w)=2r, so all primes
of G grow. Thus N lies entirely in B. If G were r times at most
p^h, then r would tend to 1 in the 2-adic sense. Hence r^f would
too. This contradicts TwoLimits if there are two unseeded growing
tops, and the limit A/N≠1 in [SixPeriodic](SixPeriodic.md) if
there is one. Therefore there are two such tops and the second,
say X, lies wholly in G, with no small-head contribution.

The ordinary top r^f has f≥2. Lifting gives a power of two unless
f is odd and r Mersenne. In that case r^f tends 2-adically to −1,
again impossible by TwoLimits. Thus f≤16384 by FermatRelation.
Fix f and N on a subsequence. We have

    B=N r^(f−1) times either 1 or p^h,     N r^(f−1) ≡ 1 mod 2a.

In particular f≠2 by the bound on r. The odd index f−1 gives a
unique 2-adic unit α with N α^(f−1)=1, by Hensel lifting. The
congruence implies |r−α|₂≤1/(2a).

For every ε>0 we must have r>a^(1−ε) eventually. Indeed apply
[Schlickewei's p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1)
to the integer vectors (r,1) with forms x,y at infinity and
x−αy,y at 2. Their product in absolute values is at most r/(2a),
which for r≤a^(1−ε), 0<ε<1, is at most r^(−ε). Each of the finitely
many exceptional lines contains at most one such vector.

It follows that log w≤(a+1)/r=a^o(1). If p divides B then
log p≤log w. Apply [Matveev's estimate in Bugeaud, Theorem 2.2](https://ocu-omu.repo.nii.ac.jp/record/2010686/files/00306126-55-2-315.pdf#page=6)
to the rational inputs w,p,2 and exponents r,g,−a. Their product
minus one is 2^(−a), so

    a ≪ (log w)(log p) log(2a) = a^o(1),

impossible. Thus p divides G and

    w=2N r^(f−1)−1,      G=r p^h X.

Since z≥4a, the exponent v/r in w=z^(v/r) is bounded. It has no
odd prime divisor eventually by §2, which excluded every fixed
odd prime divisor of v. If it is even then w is a square, excluded
by [Siegel's theorem on hyperelliptic equations](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=298)
since 2N x^(f−1)−1 has distinct roots and degree at least three.
Therefore v=r and z=w.

As p divides G it is 1 modulo r. Since z≡−1 modulo r, reduction
of F gives 2^(a−1)≡−1 modulo r. Also z≡1 modulo 3 since z^r
is 1 modulo 3. Thus G≡1 modulo 3, while p^h≡2 and X≡1, giving
r≡2 modulo 3.

Finally log Z≥a/e−O(1) by [SixFermat](SixFermat.md), since
p^e≤2^a eventually and g≤e−1. As log z=O(log a), r is comparable
to a/log a. For fixed N,f and growing indices j=log a, the
congruence for r fixes its residue modulo 2^(j+1). For j'>j
with j'−j<½ log j, the corresponding r' is also below 2^j,
so r'=r. This is impossible because the same z would divide
two distinct Fermat numbers. Thus only O(J/log J) indices j≤J
occur for each such pair N,f, by summing the spacing bound dyadically.

This estimate is uniform over the original solutions. Indeed the
second smallest top is bounded by an absolute constant, or else a
sequence with that top tending to infinity would contradict the
two bounded tops in [MovingIndex](MovingIndex.md). In the exceptional
case N divides the product of those two smallest tops, so N,f range
over a fixed finite set. Every infinite set of exceptions to this
description admits the same extraction proving it, hence there are
at most finitely many exceptions. Summing the count over that finite
set of parameters gives the assertion.

## 4. Separate implication of rational abc

Assume the fixed-loss [rational abc input](Height.md) used elsewhere
in these notes. Then log rad(F) ≥ a−o(a) by applying it to 2^a+1.
But for v≥2 the loss from z alone is

    log F − log rad(F) ≥ (1−1/v) log Z ≥ a/32768−O(1),

a contradiction. Hence v=1. If g>1 the same argument gives
log p=o(a). This last section uses the external statement without
rebuilding its proof. The previous deductions use no abc hypothesis.
None settles the case v=g=1.
