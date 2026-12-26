# Many distinct composite payments to distinct large end primes

This strengthens [Dispersion34](Dispersion34.md). It retains its
conditional geometric, finite-cover, rational abc and Artin-density
inputs and uses the [unit-equation lemma](Shape35.md). The geometric
arguments have not been independently formalised.

Let n tend to infinity through unitary perfect numbers. Use the
[maximal odd chains](Gaps32.md). Write x for a chain head,
y=1+2^h(x−1)=p^e for its end and R=Σ_ends log₂ p. Say a head
is paid if (x+1)/2 is composite. Assume

    lim_{δ↓0} limsup  Σ_{log₂ p ≤ δR} (log₂ p)/R = 0.             (1)

**Claim.** For every fixed m there is an ε>0 such that eventually
there exist m distinct paid heads x_i and m distinct odd end primes
q_i with

    q_i | x_i+1,             log₂ q_i ≥ ε R.                     (2)

The constant can depend on the sequence and m. The two sets are
distinct within each side. In particular removing any fixed number
of paid heads and any fixed number of end primes still leaves a
payment of this kind, with a possibly smaller ε. This differs from
a lower bound on log rad(x+1) plus a chain-length term because
the prime itself must be large. There is no assumption on a or L/R.

## Reduction to one support lemma

Work along a countersequence and a nonprincipal ultrafilter with
scale R, taking the best minimum in (2) divided by R to tend to
zero. Call a prime visible if its limiting log divided by R is
positive. In the graph of paid heads and visible end primes there
is no matching of size m, since any fixed finite configuration
holds simultaneously along the ultrafilter. Each visible target
has finite degree: its exponent is fixed since log y=O(R) by
Dispersion34 and the product identity limits the payments to e.
Take a maximal matching. Its finitely many endpoints cover all
edges, so only finitely many paid suppliers can touch a visible
prime. Exempt those suppliers.

For the other paid heads, uniformly log rad(x+1)=o(R). Indeed for
fixed δ>0 no such head can pay a prime above the cutoff on an
ultrafilter-large set, or choosing a witness gives another edge.
Apply (1) to the remaining odd primes. As in Dispersion34 a head
of positive rate among these has a visible end base: otherwise
lifting gives h=o(R) and abc on y+(2^(h+1)−1)=2^h(x+1) forces
log y=o(R). Denote by k the field of rational sequences of height
o(R), by U the small-radical group in height O(R), by K=k(U),
and by ρ the limiting binary log absolute value divided by R.

The arguments of Dispersion34 now apply if the following holds:

* Each nonexempt paid head of positive rate ends at a simple prime
  in K. Any fixed nonzero f∈K has nonzero order at only finitely
  many of these primes.

For clarity, the cut in Dispersion34 then forces infinitely many
visible bases. A zero-rate path start has only zero-rate descendants,
and a nonexempt positive-rate start is terminal by the first part
of the lemma. The exceptional paths and the even singleton suffice
to supply every visible prime beyond its possible single companion
copy. Thus the finite exposure and infinite path exclusion of
[Spine33](Spine33.md) still apply. The remaining infinitely many
simple primes contradict the second part of the lemma via the
[ordinary partial derivative argument](Dispersion34.md#extending-the-support-test-past-newly-exposed-primes).
These steps use only the two assertions of the lemma, the radical
bound and the finite supplier list.

## The missing case of the support lemma

[Dispersion34](Dispersion34.md#sharper-form-and-verification-scope)
already treats h=o(R) or positive rate for the odd part of x+1.
In the remaining case let x+1=2^t m with m odd, log m=o(R),
ρ(2^h)>0 and ρ(2^t)>0. Then

    y=1−2^(h+1)+m 2^(h+t).                                       (3)

Here m>1 along the ultrafilter. Otherwise x−1=2(2^(t−1)−1).
For every odd prime ℓ≤h/2 with 2 primitive modulo ℓ we must have
ℓ | x−1: otherwise two of the h+1 terms have the same prime base.
Thus ℓ−1 divides t−1. There are O(√t) divisors, contradicting
the [density input](ArtinForest.md#inputs-and-provenance) since
t=O(h) and h tends to infinity.

As y∈K and e is fixed, [PrefixTorus](PrefixTorus.md) makes p a
finite Laurent sum of members of U. In the rational vector space
of monomial classes modulo k*, let A and B be the classes of 2^h
and 2^(h+t). They have strictly increasing positive real rates.
Every finite set of identities can be read in a common lattice
by multiplicative independence implying algebraic independence
over k. The group U/k* is uniquely divisible: dividing the prime
valuations by a fixed integer d and rounding down leaves a residual
of height at most d log rad(b)=o(R), and h(b^d)=d h(b) gives
torsion-freeness (here h denotes rational height). Thus the finite
rational subdivisions below are available. Equalities in this lattice specialise simultaneously on an
ultrafilter-large set, with rational coefficients.

If A,B are independent, scale the monomials by a linear functional
zero on A and positive on B. As in Dispersion34 the scaled y has
a simple positive zero, so e=1. If B is proportional to A, choose
a lattice coordinate Z on their line represented by a pure power
of two. For instance take 2^floor(h/D) with D clearing the
denominators of the line coordinates relative to A, extending
to a rational basis and clearing the other denominators as needed.
Coefficients from rewriting the powers of two are powers of two
of sublinear log height. We get

    1−2^b Z^u + m 2^c Z^v,       0<u<v.                            (4)

The identity with a proper power in the Laurent ring would force
every nonzero root to be multiple, after specialising the other
coordinates to 1. But every multiple root has multiplicity two
and both its uth and vth powers are fixed by the equation and its
Euler derivative. Thus v≤2 gcd(u,v), so v=2u. Vanishing of the
quadratic discriminant gives 2^(2b)=4m2^c, impossible for odd m>1.
This proves simplicity.

## Uniformity over a finite list

Fix f∈K* and write it once as a ratio of Laurent sums. Let F be
the product of those two sums. If a prime (3) detects f, its Laurent
polynomial divides F in any common lattice containing the data.
Indeed by [SpineFields](SpineFields.md#finite-trees-and-the-support-of-a-fixed-rational-function)
every nonmonomial irreducible factor has positive numerator radical.
That argument uses only the prime-power value for this step.
Away from the negligible support of coefficients and units every
such factor must contribute at p. Since y=p there is exactly one
factor with multiplicity one, and the coprime-factor blowup test
forces it to divide F. Distinct p give distinct factors, so the
whole product of any finite list divides F in the common lattice.

The directions of A belong to the finite set of edge directions of
the Newton polytope of F. Indeed the polytope of a product is the
Minkowski sum of those of the factors. Each edge direction persists:
choose a supporting functional exposing the edge, generic in its
orthogonal hyperplane, so the other face is a point or parallel
segment. This also covers a segment summand. In (3) the segment
from zero to A is an edge in the independent case, and the direction
of the entire segment otherwise.

For each fixed direction the independent cases can be treated
with finitely many linear functionals. Use both signs of a basis
of the annihilator of that direction on the span of F's exponent
differences (which contains A,B by the Minkowski sum). At least
one functional is positive on B. Extend to the ambient space.
Each prime assigned this functional gives a positive zero in the
scaled F. Since the product divides F, multiplicities add. The
fixed term count bounds the total by Rolle's theorem as before.

For a fixed direction with proportional A,B, choose one reference
class A₀=[2^h₀] from it. Group F by cosets of this rational line
and take one nonzero slice, cancelling a monomial so that its
exponents lie on the line. All line factors divide this slice
simultaneously, since multiplying by a line polynomial preserves
each coset. Fix a subdivision A₀/d containing the exponents of the
slice, which is now a fixed nonzero Laurent polynomial G in this
coordinate with coefficients in k. For any finite list use a common
further subdivision A₀/(dD), with coordinate Z represented by a
pure power of two as above. The original slice coordinate is a
scalar times Z^D. Consequently after simultaneous rational
specialisation all polynomials (4) divide one polynomial in Z^D
of bounded degree in that argument, after clearing monomial units.
The scalar may vary, which does not affect the degree.

By [Shape35](Shape35.md), using [Evertse, Schlickewei and Schmidt,
Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2), the number
of different u/D is uniformly bounded. These ratios are precisely
the coordinates of the classes A relative to A₀/d. Each fixed
positive coordinate therefore gives a fixed positive rate for h
in the sense lim h/R>0. Since log p≥h and Σ log p=R, only
finitely many distinct such primes can have any one of these rates.
This proves the support lemma and hence (2).

[Finite controls](check35.py) include 2,250 exact polynomial gcd
checks of the repeated-root criterion, including the m=1 square
exceptions. These do not verify the geometry or the asymptotic
conclusions. [Output](check35.log).
