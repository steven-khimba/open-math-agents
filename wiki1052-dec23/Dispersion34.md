# A restriction on unbounded numbers of composite payments

This is a proposed conditional extension of [Spine33](Spine33.md).
It uses the same [geometric and finite-cover inputs](PrefixTorus.md),
[Artin density and rational abc](ArtinForest.md#inputs-and-provenance),
and their local applications. The arguments have not been formalised.
Use the [maximal odd chains](Gaps32.md) in a unitary perfect n.
Write x for a head, h for the number of steps to its end
y=p^e=1+2^h(x−1), a=ν₂(n) and Y=2^a+1. All logs are binary.

    R = Σ_ends log p,          L = Σ_paid log(x+1),
    J(x) = log rad(x+1) + min(h,ν₂(x+1)).

Paid means (x+1)/2 composite. Only primes of ends enter R, not
the primes strictly inside chains. Use J only on paid heads.

**Claim.** Along any sequence tending to infinity on which

    lim_{δ↓0} limsup  (1/R) Σ_{log p ≤ δR} log p = 0,              (1)

for every fixed m≥1 the mth largest J is ≫ R. The constant may
depend on the sequence and m. A missing entry counts as zero.
Condition (1) allows countably many positive limiting shares.
No upper bound on the number of paid heads is assumed.

**Consequence without (1), under the same inputs.** For every
fixed m, deleting any m paid heads leaves, for all large solutions,

    Σ_remaining paid log(x+1) ≫_m L.                              (2)

The fraction here need not be uniform in m. Neither claim bounds n.

## Scale and a cut

Every end prime occurs in the odd identity

    Y ∏_heads (x+1)_odd = ∏_ends p^e.                            (3)

Hence a=O(R) by abc on 2^a+1. Also log y=O(R) uniformly.
For a repeated end, lifting gives h≤log(p+1)+log e. Apply abc
to y+(2^(h+1)−1)=2^h(x+1), dividing out the gcd first. Multiplying
the gcd back costs at most 2^(h+1), the radical of the middle
summand costs at most as much, and the other radicals have log
O(R) by (3). Thus log y=O(R+log e), which absorbs log e. Simple ends
are immediate. In particular R tends to infinity if n does, since
bounded R bounds the number and size of the chains. Take a
nonprincipal ultrafilter on a countersequence with mth J=o(R).
Use rates (limits of logs divided by R) and fields as in Spine33,
with H there replaced by R. Call a base visible if it has positive
rate. A positive-rate head is equivalent to a positive-rate end
**power** by the length bound of [Defect30](Defect30.md).

Under (1) there must be infinitely many visible bases. Otherwise
their rates sum to one, and all other bases together cost o(R),
since for fixed δ the number above the cutoff is at most 1/δ.
There are then only finitely many positive-rate chains. Indeed
outside the visible bases a positive-rate end power has h=o(R)
by lifting. The same abc estimate forces log rad(x+1) ≫ R. Such
a head is either one of the m−1 exceptions or a free 2p−1 with
visible target p. Both lists are finite.

Take the product P of the ratios of the remaining small chains,
including the even singleton if a=o(R). Its complement is a
nonempty fixed finite list of factors 1+O(2^(−cR)), c>0. Hence
0<2−P≪2^(−cR), and P has rational height O(R) by the complement.
In lowest terms the odd primes of P all lie outside the visible
bases. No small head pays a visible prime, and no small end has
one as its base. The maximum remaining head has zero rate since
otherwise it would give another positive-rate chain. Thus P has
log radical o(R). This contradicts abc. Writing P=N/D gives
2D=N+(2D−N), with log(2D−N)≤log D−cR+O(1). Cancel a possible
factor two and take a sufficiently small fixed abc error.

## Positive-rate heads beyond the exceptions

Set aside the m−1 largest paid scores, breaking ties by head.
For every other paid head of positive rate, x+1 belongs to the
small-radical group U. The base p of y is visible by the lifting
and abc argument above. Write κ=lim h/R and τ=lim ν₂(x+1)/R.
At least one vanishes. We show y is a simple prime in K=k(U)
and that any fixed nonzero f∈K has nonzero order at only finitely
many such primes.

Use either of two additive weights on the multiplicative group U,

    w₁(b)=ρ(b),        w₂(b)=ρ(b)−lim ν₂(b)/R,

where ρ is the real rate, using absolute values. Both vanish on
k*. On any finite list of U elements scaling b to b T^w(b)
respects Laurent identities. Indeed by [PrefixTorus §3](PrefixTorus.md)
a multiplicative basis modulo k* is algebraically independent
over k. If κ=0 take w₁, otherwise τ=0 and take w₂. In either
case the scaled end is

    1−2^(h+1) + 2^h(x+1) T^ρ(x).

It has a simple positive real zero, using real specialisations
on an ultrafilter-large set for any fixed finite sublist.
As e is fixed at a visible base, p is algebraic over K, hence
a finite Laurent sum by PrefixTorus §2. A proper power cannot
have a simple positive zero. Thus e=1, and this chain is terminal.

For the support assertion apply the [Laurent factor argument of
SpineFields](SpineFields.md#finite-trees-and-the-support-of-a-fixed-rational-function)
separately for the two weights. In a common lattice for a finite
list, each prime has one distinct nonmonomial irreducible factor.
The valuation test on the torus forces that factor to divide the
fixed numerator or denominator of f if the prime occurs in f.
Nonunit factors have positive numerator radical by the Laurent
inverse criterion, and two coprime factors meeting at the visible
prime would cost a positive discrepancy on blowing up their
intersection. None of this depends on which weight is used.
Each prime factor contributes a positive zero, counted with
multiplicity, to one of the two scaled expressions for f's
numerator or denominator. The number of terms in each is fixed
and hence bounds the number of zeros by Rolle's theorem.

## The finite list of suppliers

A visible base receives at least one copy from Y or an exceptional
paid head. A free payment can only cover one copy at a repeated
end, and a nonexceptional paid head cannot supply any visible
base by the radical condition, even if the supplier varies.
Orient the paths as in Spine33, starting at paid heads or 3,
going from an end p^e to the chain headed by 2p−1 if present.
All paths outside the exceptions have no visible base, or consist
of just a single visible simple end as above. Indeed a sequence
of starting heads of zero rate has only zero-rate descendants,
uniformly even to varying depths by the two-step decrease in
Spine33. Small cycles are harmless.

Apply the infinite-path exclusion of Spine33 to just the exceptional
paths. Its hypotheses can be checked without the other paths:
all coordinates have height O(R), the path decrease is unchanged,
and every visible base still has a noncompanion supplier in the
finite list. In the exposure argument for a union of unexposed
finite paths of visible bases, any incoming payment from outside
must come from Y or another exceptional path, since companions are
internal. Such a payment exists by the same strict abundance argument.
Thus an infinite positive-rate path is impossible. Each exceptional
path has only finitely many visible bases. By the preceding section
there must now be infinitely many distinct visible simple ends y_i∈K
outside the exceptional paths.

## Extending the support test past newly exposed primes

Follow [Spine33's exposure order](Spine33.md#exposing-the-finitely-many-suppliers)
with no infinite top coordinates. Start with Y and the exceptional
successors already in K. The latter include the paths reaching
a zero-rate base, by working backwards from its end power in U.
Expose the other exceptional successors one at a time by adjoining
a prime z dividing an earlier successor, retaining it in Z only
when transcendental over the field already exposed. The other
adjunctions are algebraic. Each y_i divides a listed successor.
Pass to an infinite subset on which its first such successor f
is the same, and stop just before f. Then f is algebraic over K(Z).
The y_i are distinct from the adjoined end bases.

For ν=ord at any such y_i, all z∈Z are units. For any nonzero
polynomial A∈K[Z] with ν(A)>0 and any z∈Z we have

    ν(∂A/∂z) ≥ ν(A),                                              (4)

with order +∞ at zero. Indeed use the [large prime test](Spine33.md#a-large-prime-test-after-the-exposures)
with no independent top coordinates and thus zero initial cost.
Take the fixed finite coefficient list for the entire prefix and
A,y_i upfront, including witnesses for algebraic dependencies.
Resolve the functions as maps to projective lines on common good
models before adding their divisors. The moving prime avoids all
previous boundaries since the preceding successors are units there.
At the last enlargement add A and y_i. Both have positive order,
so they meet one common component simply in the sense of the
reduced boundary. Subtract the corresponding rational multiple
of dlog y_i from dlog A to obtain a regular form locally. The old
volume form is a unit. Replacing dlog z in it shows z(∂A/∂z)/A
is integral there because y_i∈K is fixed by the derivative.
This proves (4). The models can depend on i and A.

Choose a fixed polynomial relation for f over K(Z), clearing
denominators to give coefficients in K[Z] and nonzero constant
coefficient A₀. By the support assertion all its finitely many
nonzero scalar coefficients are units at all but finitely many
y_i. At every remaining i, ν(f)>0 implies ν(A₀)>0. Apply (4)
successively with the ordinary partial derivatives, stopping after
differentiating by the multi-index of a monomial of maximal total
degree of A₀. The result is a nonzero scalar coefficient times
a fixed factorial, a unit at y_i. This contradiction proves the
claim. It also covers empty Z without differentiation.

## Why the deletion estimate needs no tightness assumption

Suppose m fixed paid heads carry all but o(L) of L along a sequence
tending to infinity. By [Height33](Height33.md) with the density input, L tends to
infinity and R≪L. The largest paid head has log ≫ L, hence R≫L by the
individual end bound. On every path the sum of log ends is at
most a constant times 1+log of its starting head by Defect30 and
the two-step decrease of Spine33. All paths outside the m selected
ones therefore cost o(R) together, allowing also the bounded cycles
and 3. On the m paths, the same decrease makes the sum strictly
beyond depth d at most O_m((2/3)^(d/2) R + 1), uniformly. Indeed
apply the recurrence to nonterminal bases until a fixed cutoff,
then use the bounded tail, with each following end log bounded
by the preceding base log times a constant. The finitely many
earlier bases of log at most δR cost at most m(d+1)δR.
Taking d large and then δ small proves (1).

But every remaining J is o(R), since h≪log x. This contradicts
the claim with m+1, proving (2).


## Sharper form and verification scope

The second weight actually works whenever the odd part of x+1
has positive rate. Its scaled exponent is then ρ(x)−τ>0, which
still gives a simple positive zero. Thus in the ultrafilter
form of (1) there must be infinitely many distinct paid heads
with either positive normalised log radical of x+1, or positive
κ and zero rate for the odd part of x+1. Otherwise exempt that
finite list and repeat the proof. In particular every head paying
a visible prime is still exceptional.

The [arithmetic checks](dispersion34.py) cover all 138 nonempty
proper subsets of chains including the even singleton over the
five known examples. They test the exact ratio and divisibility
across a cut. [Output](dispersion34.log). They cannot test the
limiting or geometric arguments.
