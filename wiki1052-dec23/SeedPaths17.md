# A full gcd exclusion at every fixed depth for odd binary exponents

Assume the conditional inputs of [Sources17](Sources17.md) and
[Mixed9](Mixed9.md). Fix C and L. Take a odd tending to infinity
and any finite chain of odd primes

    p₁ | 2^a+1,    p_{i+1} | p_i^e_i + 1,    1 ≤ i < l ≤ L,

with positive integer exponents and e_i log₂ p_i ≤ Ca for all i.
The exponents can vary. There is no unitary perfection assumption.
Put Y=2^a+1, p=p_l, e=e_l, d=gcd(a,e). Then uniformly

    log₂ gcd(Y,p^e+1) = o(a)                               if e even,
    log₂ gcd(Y,p^e+1) = log₂ gcd(Y,p^d+1) + o(a)           if e odd.

For l=1 only the first divisibility and the size bound are required.
For example if the least prime divisor of a tends to infinity,
only p+1 can contribute at positive rate. The odd exception matters:
as observed in [SeedOverlap](SeedOverlap.md), Φ₆ divides Φ₁₀³+1.

For **unitary perfect n with log n=O(a)** the same statement holds
for every odd prime power exactly dividing n, with **no depth
restriction at all**, including primes with no specified path.
It controls the entire gcd, including arbitrarily many small primes.
It does not sum the errors over a growing list of suppliers.

## Fixed depth

Take a violating ultrafilter. One may use the finite list of
distinct visible primes in the chain for Mixed9, assigning an
arbitrary one of their fixed exponents at repeats. The classification
(3) and old-support exclusion there apply to arbitrary polynomials
over k, so a change of exponent at a repeated base causes no issue.
Both internal and external radical rates are finite by the fixed
length and height bounds.

By the marked binary line Y has log repetition o(a). Thus it
suffices to count distinct common primes. If the last power
has vanishing height rate there is nothing to prove. Otherwise
restart after the last prime of zero base rate if present. Its
full power has positive rate, either by the next visible child
or by the preceding observation if it is itself last. It is
independent of 2^a over k by the torus input. With no restart,
use 2^a as source.

If the final prime lies outside K it belongs to a fresh family
A_Z by the no-return argument of Sources17, and every reduced
factor of its shift has negligible overlap with Y by Mixed9.
Here it suffices to use the family construction with all the
finitely many requested exponents, since (3) propagates along
each individual edge. If the path ends on the restarted source
itself or stays in K after restarting, the shift is a polynomial
on a subdivision of that odd source line. Mark its reduced
roots together with the binary shift on the independent line.
The axes cost o(a), so again the overlap is negligible.

The only remaining possibility is a path entirely on the binary
line with the final prime visible. Now e is fixed. Write p=F(T)
on the subdivision T=2^floor(a/N) and r=a mod N. In the
factorisation of F(T)^e+1 keep a cyclotomic factor Φ_m(F(T))
only if it shares a root β with 2^r T^N+1. All other resultants
are nonzero and small. By the last section of Sources17,
m divides 2 gcd(N,r), hence 2a. Together with m|2e and m∤e
this forces e odd and m|2d, m∤d. Thus all retained factors
divide F(T)^d+1. For odd e the latter divides F(T)^e+1,
proving equality up to negligible log error.

## Removing the depth condition

Suppose now that n is unitary perfect with log₂ n≤Ca. Pass to
a violating ultrafilter choosing one odd p at each index. A
zero-rate base is dealt with by the independent source argument
or the trivial height estimate. If the visible p is reached,
use the same proof starting at its source. For an odd source
this does not require the source to have any path from two.

Let A be the entire set of unreached visible vertices. Every
input at v in A comes from A, as in Sources17. Thus

    Σ_{u∈A} m_uv b_v = H_v,     Σ_{v∈A} m_uv b_v ≤ H_u.

Since Σ_A H_v ≤ C, summing gives equality in every row.
In particular if p belongs to A, a finite list of targets in
A consumes all but an arbitrarily small rate of p^e+1,
including multiplicities. None of those targets divides Y,
or it would be reached in one step. The entire gcd therefore
has rate zero. This also covers potential isolated components,
without claiming that every visible prime is reached.

The [field checks](check_sources17.gp) use reciprocal roots,
so they factor X^N+2^r. [Output](sources17.log) tests the
root-of-unity restriction for 155 pairs and shows why the
same field test does not work for general even a. These checks
do not establish the external geometric inputs.

## If only the radical is bounded

The same result holds under log₂ rad(n)≤Ca if the unreached
vertices alone have summable full rates, or have bounded incoming
degree. Indeed in a violating limit p must be visible and
unreached. Its shift then loses positive rate ε to Y, since
even for odd e a violation requires a positive full gcd rate.
No unreached vertex divides Y. On the ancestry of p, the
inequalities of Sources17 therefore hold with leak ε at p,
even if the common factors are all diffuse. The same summation
and Backwards5 argument give both infinite full height and
superfactorial backward branching. This proves both variants.

In fact b_p≥ε. If p is transcendental over k(2^a), mark the two
shifts on independent axes as in Supplier14. The p-axis costs
b_p and overlap loses at least ε (the repetition of Y is
negligible). If algebraic, p belongs to K but need not have
been reached. In this case the Laurent description over U
puts p in a single subdivision of 2^a: include 2^a as a
lattice direction; any Laurent polynomial genuinely depending
on other independent coordinates is transcendental over k(2^a).
Its negative powers are excluded by termwise integrality, and
its constant coefficient is nonzero by oddness of p. The same
root-of-unity test precludes a violation. Thus every violation
also requires an unreached prime of at least the lost base rate.
