# The order usually belongs to the recipient field

Under [Tight11](Tight11.md) and its conditional geometric hypotheses,
almost surely all but o(L) of the first L odd transitions u→v on
the natural walk satisfy **both** of the following for fixed ε>0.

* The root field of the recipient polynomial contains the full
  group μ_m, where m is the order on the edge. In particular
  φ(m) divides d_v.
* Either N_u divides N_v or N_u has at least L^(1−ε) distinct
  prime factors. In the latter case N_u≥2^(L^(1−ε)).

Thus for indices of polynomial growth, almost every transition
is a divisibility step. This allows exceptional steps and long
stretches of constant index. It does not force finiteness.

## A uniform estimate for nontrivial actions

Use the notation of Tight11. In particular E=k(α^r) is a root
field of the scaled recipient polynomial, E(z)/E has degree r,
z^r belongs to E and F(z)=ξ is primitive of order m. For each
prime p|r choose a primitive p-th root η. As in (2) there,

    F(η^i z)=ξ^(a^i),        a^p=1 mod m.

Call the action nontrivial when a≠1 modulo m. Such a p divides
D=φ(m). We may discard edges with gcd(r,m)>1 by Tight11, so take
p coprime to m.

We bound the number of roots z with a nontrivial action, summed
over p|D, by o(dD), uniformly for the supplier F of degree d.
The count concerns the original supplier variable (rescale z
accordingly). It suffices to get a power saving for each p
and each choice of the active part A, defined to be the product
of the full prime powers q^b exactly dividing m on which a acts
nontrivially. There are at most τ(m) such choices and at most
log₂ m primes p. Write B=m/A. Every active q is 1 modulo p,
and a−1 is a unit modulo q by simple lifting.

For p=2 the number of possible a is at most 2^ω(m), where ω
counts distinct prime factors. Apply the two-variable relation
(3) of Tight11 to obtain O(d m^(1/2+o(1))) roots. Below suppose
p is odd.

**Norm.** Since 1+a+⋯+a^(p−1) vanishes modulo A, all the
roots for fixed p,A satisfy

    (∏_{i=0}^{p−1} F(η^i X))^B − 1 = 0.

This costs at most pdm/A roots. In particular if A has two or
more prime factors, then p≤√A. For A≥m^(1/4) the norm costs
at most d m^(7/8). For A<m^(1/4) there are at most A choices
of a by the Chinese remainder theorem, so the two-variable
relation costs at most 2d m^(3/4).

**Trace for a single active prime.** Suppose A=q^b. All
order-p actions now generate the same subgroup H of units
modulo m. Indeed the subgroup of order p modulo q is unique
and every p-th root of unity there lifts uniquely. The values

    (1/p) Σ_{i=0}^{p−1} F(η^i z) = (1/p) Σ_{h∈H} ξ^h

form a set of at most D/p possibilities, since the right side
is unchanged on the H-orbit of ξ. The polynomial on the left
has degree at most d. If it is constant, its value is F(0) in k,
whereas the right side is not in k. To see the latter, write ξ
as a product of primitive roots of orders A and B. The B-factor
is fixed. On the A-factor the sum is nonreal: the exponents H
and −H are disjoint modulo q, as p is odd, and each set has
distinct reductions modulo q. The difference of their sums
cannot vanish. Indeed for b=1 the difference polynomial has
degree below q, constant coefficient zero and is not a multiple
of Φ_q. For b>1 a multiple of Φ_{q^b} of degree below q^b has
equal coefficients on every residue class modulo q^(b−1).
The difference polynomial has at most one nonzero coefficient in
each such class. Cyclotomic irreducibility over k permits the
automorphism that inverts the A-factor and fixes the B-factor.
It changes the average, proving the assertion.

Hence the trace costs at most dD/p roots. For p≥m^(1/4)
this suffices. For smaller p there are at most p choices
of a, so the two-variable relation costs at most 2d m^(3/4).

Combining the cases gives at most d m^(7/8+o(1)) roots before
multiplicities, using τ(m)=m^o(1). The excess multiplicity is
at most d−1. Since D≥m/(1+log₂ m), the same common-refinement
and conditional-frequency argument as in Tight11 proves that
edges admitting any nontrivial action have frequency zero.

## Trivial rotations and the full field

For fixed p dividing N_u, trivial action at any edge with p|r
requires z to be a zero of F(ηX)−F(X). This is a nonzero
polynomial of degree at most d by minimality of N_u. It does
not depend on m. Counting excess multiplicity across F^e_u+1
adds at most d−1, so the total weight over all such edges
is at most 2b_u. In particular, within a single order m the
trivial rotations for p|D cost at most 2b_u log₂ m, negligible
relative to D b_u for m large. Again using the frequency
argument of Tight11, all but o(L) steps have gcd(r,D)=1.

Now [E(ξ):E] divides r and divides D by cyclotomic Galois
theory. Hence ξ belongs to E, proving the first assertion.
In particular for each v the least common multiple M of all
orders on incoming odd edges satisfying gcd(r,D)=1 obeys
φ(M)|d_v. There are finitely many such edges since their
target has fixed exponent. Scaling the recipient variable
by a scalar in k does not change the root field, and all its
conjugates contain the same roots of unity.

Finally, after discarding nontrivial actions, a loss r>1 at u
costs at most 2b_u ω(N_u) in total over all orders. At dyadic L
the expected number of these steps anywhere on the walk with
ω(N_u)<(2L)^(1−ε) is at most 2C(2L)^(1−ε) by the edge occupation
bound. Markov's inequality at L^(1−ε/2) and dyadic summation
prove the second assertion, including intermediate lengths.

## The degree cost of a loss

There is a second, simultaneous lower bound. On all but o(L)
steps with r>1,

    d_u ≥ L^(2−ε),       b_v ≤ b_u.

Indeed when gcd(r,D)=1 every conjugate of z over E gives the
same ξ. Averaging over the r rotations gives ξ in k(z^r).
Consequently [k(z):k]≥rD since [k(z):k(z^r)]=r by the degree
over E. Also α^j=z implies [k(z):k]≥r d_v/j. The nonzero
polynomial F(ηX)−F(X) for any prime p|r vanishes at z, with
η a primitive p-th root. To work over k use instead

    F(X) − Σ_{r|i} F_i X^i.

It is nonzero by minimality and vanishes at z by the average.
Thus d_u≥max(rD,r d_v/j), proving the rate comparison since
N_v/N_u=j/r.

By Tight11's order count, D≥L^(1−ε/2) outside o(L) steps.
And all but o(L) losses have r≥L^(1−ε/2), since smaller r
requires trivial rotation at a prime below that threshold
outside the exceptional set already discarded. Sum the
bound 2b_u per prime up to (2L)^(1−ε/2), and repeat the
dyadic occupation proof with ε/2. This gives the degree claim.

## Finite controls

For 3≤m≤300, direct enumeration gave 2,406 nonidentity units
a of odd prime order p coprime to m (counting all moduli).
In each case B=gcd(m,a−1) was coprime to A=m/B and the norm
exponent vanished modulo A. In the 2,378 single-active-prime
cases the generated subgroup was identical for fixed m,p,A
and the two opposite sets gave 2p distinct residues modulo q.
These check the elementary action tests only.
