# Which factors can disappear between two binary subdivisions?

Use the polynomial representation of [Rotation9](Rotation9.md).
That step for tight radical limits is conditional on [Mixed9](Mixed9.md)
and the geometric inputs there. The additional algebra below only
requires a single polynomial divisibility and irreducibility.
For an edge u→v between visible odd descendants of 2 let

    r = N_u/gcd(N_u,N_v),      j = N_v/gcd(N_u,N_v),
    m = ord_v(u),              D = φ(m).

In particular r is the factor lost from the supplier's least
subdivision index when passing to its child. Put

    B = 2^[8|m] ∏_{p prime dividing m, p not dividing r} (p−1),
    g = gcd(r,m).

**Claim.** If the supplier degree d_u is strictly below D, then

    r divides 2B,          φ(lcm(m,r)) divides r d_v,                 (1)
    φ(rad r) divides d_v,     d_v ≥ D φ(r)/(r φ(g)).                 (2)

In fact r divides B unless 4 divides r. In that exceptional case
r/2 always divides B. Thus a lost odd prime must divide p−1
for some *other* prime p of m which is not itself lost.

For example with m a power of two one has r≤4 and D divides 2d_v.
With m twice an odd prime power one has g≤2 and
d_v ≥ D φ(r)/r. More generally

    d_v ≥ D φ(r)/(r gcd(m,4φ(rad m))),
    d_v ≥ D φ(r)/(r √(4D)).                                         (3)

For the second bound note that φ(g) ≤ r ≤ 2B. If 8 does
not divide m then φ(g) B ≤ D. When 8 divides m and r is even,
the same holds if g misses a power of two in m. In general
φ(g) B ≤ 2D, so we use the weaker uniform bound below.
Here r/φ(r) grows more slowly than every positive power of r
by its Euler product. The first estimate uses g | gcd(m,4φ(rad m)).
These conclusions supplement the product bound D ≤ 2d_u d_v,
especially for exponents with little overlap with shifted primes.

## A pure radical extension

In the common variable the divisibility is

    G(X^r) | Φ_m(F(X^j)),

where F,G over the small field k have degrees d_u,d_v and nonzero
constant terms, and G(X^r) is irreducible. As N_u is minimal,
for each prime l|r some nonzero coefficient of F has exponent
not divisible by l. Otherwise the old polynomial could be
expressed in the subdivision N_u/l by absorbing a bounded power
of two into its coefficients. Scaling the input by a nonzero
small scalar preserves the exponent support.

Let α be a root of G(X^r), E=k(α^r), z=α^j and ξ=F(z). Then

    [E:k]=d_v,    [E(z):E]=r,     ξ has order m,     [k(z):k]≥D.

Indeed gcd(j,r)=1 gives E(z)=E(α), and cyclotomic polynomials
over the rationals stay irreducible over k by specialisation of
any proposed factorisation to rational coefficients. In particular
z annihilates no nonzero polynomial over k of degree at most d_u.

In the splitting field of X^r−z^r over E choose a primitive r-th
root η. Each Galois element acts on the roots by an affine map

    η^i z ↦ η^(a i+b) z,        a a unit modulo r.

The group acts faithfully and transitively. Every commutator is
a translation since the multipliers commute. It fixes ξ by the
abelian cyclotomic action. If any nonidentity translation fixes
ξ, take a power of prime order l. Iterating and averaging its
action on F(z) would give

    Σ_{l not dividing i} F_i z^i = 0

with F_i the coefficient of degree i. This contradicts the support
and degree conditions. Consequently the group is abelian. A faithful
abelian transitive action is regular, so its order is r and the
splitting field is E(z) itself. This proves the second divisibility
in (1), since E(z) contains both μ_m and μ_r.

## The kernel and the trace

The case r=1 is immediate, so assume r>1. Index the group by
b modulo r. Commuting with the element of offset one shows that
the multiplier has the form a_b=1+c b. Each prime divisor of r
divides c, since otherwise some a_b would not be a unit. Thus
μ_{rad r} is fixed by the group, proving the first part of (2).
The second follows by expanding the totient in (1).

The kernel of the action on ξ has size at most two, and is trivial
unless 4|r. Here are details accounting for the possible dyadic
exception. If the kernel is nontrivial, take an element of prime
order l in it. Set A=1+cb as an integer. The l-th power has offset

    b (1+A+⋯+A^(l−1)) ≡ 0 mod r.

For each prime p|r other than l the sum is a unit at p. For
p=l it has valuation exactly one if l is odd, by expanding
A=1+l h modulo l² and summing. The same holds for l=2 if
4|cb, and divisibility by 2 is sufficient if 2 occurs in r
only once. Therefore except possibly when 4|r, l=2 and b odd,
the offset b is a multiple of r/l. This makes cb zero modulo r,
giving the forbidden translation. When 4|r, the elements of
even offset form an index-two subgroup since all multipliers
are odd. Its intersection with the kernel is trivial by the
same prime-order argument. This proves the kernel assertion.

Write H for the image acting on ξ. Its order is r or r/2.
The average of the H-conjugates of ξ is

    (1/r) Σ_{i mod r} F(η^i z) = Σ_{r|i} F_i z^i ≠ 0,

where the constant coefficient and degree condition give the
nonvanishing. The action of H on the roots of unity of order dividing
rad(m), augmented by μ₄ when 8|m, must be faithful.
Otherwise pick an element of prime order p in the kernel of that
action. On each prime-power part of m with prime different from p
it acts trivially, since the kernel of reduction modulo that prime
has prime-power order. On the p^s part it acts by multiplication
by 1+k p^(s−1) with p not dividing k when p is odd. This follows
by expanding the p-th power of a unit congruent to one modulo p.
For p=2 and s≥3 it acts trivially modulo four, so the same
conclusion follows from factoring A²−1 with A≡1 mod 4.
For s=2 the only nonidentity unit is already 1+2. In all
these cases the subgroup of order p sends ξ to its multiples
by the full group μ_p. Its average is zero, contradicting
the displayed nonzero average over H.

Since the primes dividing both m and r already give fixed
roots of unity of those prime orders, |H| divides B. This
proves (1). Also D divides |H| d_v because E(ξ) contains
k(ξ). This proves the claimed power-of-two example as well.
The extra 2 in B accounts for possible inversion on μ₄
when 8|m. Ignoring this action would not follow from the
trace test.

## Frequency consequence

Let A(e)=gcd(2e,4φ(rad(2e))). For every fixed ε>0, almost surely
on the natural walk of Rotation9, all but o(L) of the first L
odd transitions satisfy

    A(e_u) max(d_u,d_v) ≥ L^(1−ε).                                  (4)

Indeed the counting proof of the nearly linear bound there
directly gives D ≥ L^(1−ε/2) outside o(L) steps, using the
order threshold in place of twice the product threshold.
If d_u≥D there is nothing more to prove. Otherwise r≤2d_u
by Rotation9 and g divides A(e_u) because m divides 2e_u.
Apply (3) and r/φ(r)=O_δ(r^δ) for any δ>0, taking δ small
enough. The latter follows since p/(p−1)≤p^δ for large p.

For example, if A(e_u) remains bounded, degree at least
L^(1−ε) is required on at least (1/2−o(1))L visits (apply
(4) with half the error). This includes any mixture of powers
of two and odd prime powers. By [Moment9](Moment9.md) the
subdivision indices on that many visits are at least
L^(7/3−ε). The argument allows general exponents with many
relations of the form l | p−1 among their prime divisors.

## Removing the restriction on the exponents

**For unrestricted exponents**, on the natural walk and for every
fixed 0<ε<1, almost surely all but o(L) of the first L odd
transitions satisfy

    d_u ≥ L^(1−ε)     or     N_u | N_v and d_v ≥ L^(1−ε).            (5)

Hence on at least (1/2−o(1))L visits the degree is at least
L^(1−ε) and the subdivision index at least L^(7/3−ε), using
[Moment9](Moment9.md). This combines the Galois restriction
above with the independent [rotation count (8)](Mixed10.md).

Indeed consider loss edges r>1 where d_u<D. Every such edge
loses some prime in the **one list for u** of prime divisors
of 4φ(rad(2e_u)). That list has at most log₂(8e_u) members.
For each fixed lost prime, the total outgoing weight at u is
at most 3 d_u b_u by Mixed10 (8). Thus the combined weight of
these edges is at most

    3 d_u b_u log₂(8e_u).                                            (6)

In particular this improves the earlier summability with all
loss primes allowed to

    E Σ_{r>1, d_u<D} 1/(d_u log₂(8e_u)) ≤ 3C.

For the frequency assertion take dyadic L, M=(2L)^(1−ε).
The number of steps with D≤M is o(L) almost surely by the
order calculation in Rotation9. Discard these. Any remaining
failure at threshold M has d_u<M<D and r>1, since r=1
would force d_v≥D. For e_u≤L⁴, (6) and occupation bound the
expected number of such failures by O(C M log L). For e_u>L⁴
their conditional probability on any visit is at most
3M log₂(8e_u)/e_u = O(M log L/L⁴). Markov's inequality at
L^(1−ε/2) and dyadic summation conclude the proof, with the
factor two in M covering intermediate lengths.

This still allows persistent high degrees. The estimates use
tightness through the path representation and conservation.
They do not give an upper bound on the complexity of an
individual polynomial.

[Exact checks](check_cyclotomic10.py) and [output](cyclotomic10.log)
cover 462 admissible divisors, only two with actual loss, and
540 affine groups. They also check 302 odd refinements for
[Diffuse10](Diffuse10.md). No finite test verifies the limiting
or geometric hypotheses.
