# Large degrees on almost every visit

Under the conditional hypotheses of [Rotation9](Rotation9.md), for
every ε in (0,1), almost surely on the natural forward walk, all
but o(L) of the first L odd visits v satisfy

    d_v ≥ L^(1−ε),       N_v ≥ L^(7/3−ε).                            (1)

This improves the proportion one half in [Cyclotomic10](Cyclotomic10.md)
to one. The second assertion uses [Moment9](Moment9.md) as there.
The new point is a uniform bound on the fraction of roots in
a cyclotomic row that can lose a prime dividing the order, even
when the supplier degree is arbitrarily large.

## The exceptional rotations

Use the notation of Cyclotomic10. In a common variable the edge
gives G(X^r) dividing Φ_m(F(X^j)), with G(X^r) irreducible,
gcd(j,r)=1, and F of degree d=d_u with nonzero constant.
For a root α of G(X^r) put E=k(α^r), z=α^j and ξ=F(z).
Then [E:k]=d_v, [E(z):E]=r and ξ is primitive of order m.

First suppose a prime p divides both r and m. For any fixed
primitive p-th root η, there exists a unit a modulo m such that

    a^p = 1 mod m,       F(η^i z)=ξ^(a^i)   for every i.              (2)

Indeed over E'=E(z^p) the degree of z is p, by the tower law
and the two upper bounds p and r/p. If ξ belongs to E', all
p conjugates of z give ξ. Otherwise E'(ξ)=E'(z) is Galois of
degree p, since it is a cyclotomic extension. It contains η,
which already belongs to E' by the degree bound p−1 and the
tower law. An automorphism sending z to ηz therefore iterates
as claimed. This includes p=2.

For fixed p,a and any integer 2≤n≤p, a box of vectors with
coordinates from 0 to floor(m^(1/n)) has more than m members.
Taking differences gives a nonzero vector c with |c_i|≤m^(1/n)
and Σ_{0≤i<n} c_i a^i = 0 modulo m. Thus (2) forces z to be
a root of

    ∏ F(η^i X)^(max(c_i,0)) − ∏ F(η^i X)^(max(−c_i,0)).              (3)

This has degree at most nd m^(1/n) and is nonzero. Indeed any
multiplicative relation modulo constants between the p rotations
would have coefficient sum zero by degree. Its cyclic translates
would span the entire rational sum-zero space, since this space
is the simple module for the irreducible polynomial Φ_p under
cyclic shift (equivalently use ℚ[T]/(T^p−1)). Taking divisors
of the relation then forces all rotations to have the same
divisor. The nonzero constant term makes them identical, contrary
to minimality of N_u, since p divides N_u.

## Uniform counting

Let A_p(m) be the number of units a with a^p=1 modulo m. We show

    Σ_{p|m} A_p(m) min_{2≤n≤p} n m^(1/n) = o(φ(m)).                 (4)

Write h for the number of distinct primes q|m with q≡1 mod p.
By reduction on each prime power,

    A_p(m) ≤ 2 p^h p^[p²|m],       m ≥ p^(h+1+[p²|m]) h!.

Indeed for q≠p the simple roots lift uniquely. At p there are
at most p solutions for odd p by expanding a^p about 1 modulo
successive powers, and at most four for p=2 by factoring a²−1.
For the size bound the distinct positive multipliers in q=1+cp
have product at least h!. Put k=h+[p²|m], so
A_p(m) ≤ 2(m/h!)^(k/(k+1)).

Use x=log m and K=x^(1/3), with natural logs in this count.
For p≤K+2 take n=2. Uniformly h=O(x/log x) by the factorial
bound, so log A_p ≤ (1/3+o(1))x, using h log h−O(h)≤x.
For p>K+2 and k≤K take n=k+2. Dividing the summand by m
gives at most

    2(k+2) exp(−x/((k+1)(k+2))).

If p>K+2 and k>K with k+2≤p, the same bound gains the factor
(h!)^(−k/(k+1)), which dominates every fixed inverse power of x.
In the remaining case k+2>p and k>K we use n=p. Here
log A_p ≤ k log p + O(1) ≤ k log(k+1)+O(1). Since also
log A_p ≤ x−log(h!)+O(1), the smaller is ≤ x/2+O(k+log(k+1))
by averaging, which is x/2+o(x). This proves (4), since there
are O(x) primes dividing m and m/φ(m)=O(1+x) by replacing
the i-th distinct prime by i+1 in the Euler product.

For an entire order m use F in the original supplier variable.
Changing to a common refinement only scales the argument in F
and then raises the variable to a power. Thus (3) bounds the
number of distinct exceptional roots in that original variable
by o(d φ(m)), uniformly in F. Excess multiplicity among roots
of Φ_m(F) is at most d−1 by differentiation. As in
[Mixed10](Mixed10.md#a-second-obstruction-from-the-supplier-alone),
in any common refinement every nonzero root has the same number
of lifts with unchanged multiplicity. Distinct targets give
coprime divisors. Applying this to any finite selection and then
taking the supremum shows that edges with gcd(r,m)>1 cost at most

    δ(m) φ(m) b_u,      δ(m) → 0,                                   (5)

with δ independent of the supplier and its degree.

## The remaining pure radical

Suppose now gcd(r,m)=1. In an algebraic closure set
K=E(μ_∞), adjoining all roots of unity. The Galois group of
K(z)/K acts by a subgroup of μ_r of order k₀ dividing r.
Hence z^k₀ belongs to K. The extension E(z^k₀)/E is abelian
Galois, being a finite subextension of K/E, and has degree
t=r/k₀ by the tower law. It contains ξ, since

    [E(z):E(z^k₀)] = k₀ = [K(z):K]

forces E(z) ∩ K = E(z^k₀) by comparing degrees over the
intersection. Moreover it contains μ_t since the minimal
polynomial of z^k₀ over E is X^t−z^r and splits there.
Consequently

    φ(m) φ(t) | t d_v.

Here cyclotomic irreducibility over the small field follows
by rational specialisation as in Cyclotomic10. In addition
μ_{rad t} lies in E. For t>1 the abelian Galois
group is transitive on the t roots, which it permutes by affine
maps i ↦ ai+b modulo t. Commuting with a map of offset one and
multiplier 1+c gives a=1+cb. Every offset occurs and every
multiplier is a unit, so every prime dividing t divides c.
Thus all these prime-order roots of unity are fixed. In particular
φ(rad t) divides d_v, whence the number of distinct primes of t
is at most 1+log₂ d_v. Using the same elementary Euler product
bound as before gives

    φ(m) ≤ d_v t/φ(t) ≤ d_v (2+log₂ d_v).                            (6)

## Frequency

For any fixed cutoff M, the conditional probability of an
exceptional edge (5) at u is at most

    (Σ_{m≤M} φ(m))/e_u + sup_{m>M} δ(m),

since order m costs at most φ(m)b_u and the admissible totients
sum to e_u. Almost surely Σ_visits 1/e_u is finite by occupation
and Σ b_u ≤ C. Thus the conditional probabilities tend to zero.
The centred indicators have averages tending to zero almost
surely, for example by square summability of their martingale
differences divided by the step index and Kronecker’s lemma.
Only o(L) steps are exceptional. Thus gcd(r,m)=1 on all but
o(L) steps. In fact for each fixed prime p, loss of p also
has zero frequency even without p dividing m. Indeed (2) and
(3) still hold, and for fixed p one has A_p(m) ≤ 2p^(h+1)
= m^o(1) from h! ≤ m. Take n=2 and repeat (5) and this
frequency argument for that prime.

On all but o(L) steps φ(m) exceeds L^(1−ε/2) by the order
count in [Rotation9](Rotation9.md). Equation (6) gives the first
bound of (1) at the recipient. Shifting visit indices by one
costs at most two endpoints. Finally [Moment9](Moment9.md) gives
b_v ≤ L^(−4/3) except on o(L) visits, proving (1).

This is conditional on the earlier geometric and limiting
arguments. It still permits unbounded degrees and subdivisions
and does not establish finiteness.


## Finite arithmetic controls

Direct enumeration of the units a with a^p=1 modulo m for the
3,280 pairs 2≤m≤1500 and p prime dividing m verified both
A_p(m)≤2p^k and m≥p^(k+1)h!. For 2≤t≤200, all 749 choices
of 0≤c<t with gcd(1+cb,t)=1 for each b modulo t satisfied
rad(t)|c. These check arithmetic steps only.
