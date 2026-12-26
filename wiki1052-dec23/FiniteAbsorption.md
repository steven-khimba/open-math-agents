# No finite set can absorb a large binary payment

**Conditional result for Erdős 1052.** Assume the rational-point
case of [OpenAI's truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L266).
The statement was checked against the TeX source. Its proof and the
geometric deductions used here have not been independently formalised
or verified. All logs are binary.

Let n be unitary perfect, a=ν₂(n) and X_p=p^ν_p(n). For any fixed
C,B,δ,τ>0, suppose a is sufficiently large. Choose at most B odd rows,
each with log X_p≤Ca, including some q with

    ν_q(2^a+1) log q ≥ δa.

Then there is a row in the set with ν₂(X_p+1)≤τa whose odd
output **outside the set** has log size ≥εa, for some ε>0
depending only on C,B,δ,τ. The number of rows elsewhere is arbitrary.

**Consequence.** For every fixed bound on the number of canonical
pure paths,

    log n / a → ∞    as n → ∞.

This removes the restrictions on both the number of escaping heads
and the fractions received at a top in [SixSize](SixSize.md) and
[PathMatrix](PathMatrix.md), at the price of the geometric input.
There is no bound on a.

## The finite-set assertion in limiting form

Consider any sequence with a→∞, log X_p≤Ca on selected rows and a selected set of at
most B odd rows containing q as above. Pass to subsequences so the
number of selected rows, all their log heights, binary costs,
incoming binary payments, mutual payments and total odd outputs
outside the set have limits after division by a (take logs of
powers and payments, and count binary costs in bits). We show:

*Some selected row has zero limiting binary cost and positive
limiting odd output outside the set.*

This implies the stated uniform result by taking ε down to zero
at fixed τ in any counterexamples. Suppose the limiting assertion
fails. Start at the binary payment to q. Retain q and
from any retained row of zero limiting binary cost follow all
positive limiting odd payments to selected rows. Stop at a positive
limiting binary cost. Keep only the reachable set. Every retained
row has log height ≫a. At a row where we do not stop, all odd
output except o(a) bits is accounted for by the retained arrows.
The directions here run from a supplier to its recipients.

All retained primes have log size ≫a. Indeed use
[SaturatedPaths, (2)](SaturatedPaths.md) along a shortest retained
path. If the first failure occurs at r, use the full powers before
r, starting from 2^a. Each successive power divides a bounded power
of the preceding successor since its base log is ≫a and its log
height is ≤Ca. The prime set {r} has log cost o(a) and avoids 2.
Thus only o(a) bits can be sent to r, impossible. This also covers
the first payment from 2. Extract fixed bounded exponents eᵢ for
the retained primes pᵢ and fixed multiplicities hᵢⱼ of the payments
between them.

## Every residue is algebraic

Use the field of rational sequences of height O(a) modulo a
nonprincipal ultrafilter, and its subfield k of height o(a) as in
[VojtaTwoSteps](VojtaTwoSteps.md). Write P=2^a and v=lim ν₂/a.
This is a valuation trivial on k. In its residue field, identify
k with its image and denote the residue of pᵢ by zᵢ. Then

    zᵢ^eᵢ = −1                              at a stopping row,
    zᵢ^eᵢ = bᵢ ∏ zⱼ^hᵢⱼ − 1                  otherwise,

where bᵢ∈k is the remaining part of Xᵢ+1, including its binary
factor. The first equation follows from v(Xᵢ+1)>0. In the
second equation the coefficient is small by construction.

As in [PathMatrix](PathMatrix.md), take weights log pᵢ from one
actual member after fixing the exponents and arrows. The right
monomial has strictly smaller weight, since

    ∏ pⱼ^hᵢⱼ ≤ (Xᵢ+1)/2 < Xᵢ.

All monomials therefore reduce to the span over k of those with
each exponent below eᵢ. The span is finite dimensional, so every
zᵢ is algebraic over k. This includes directed cycles.

## Lifting through the binary row

Along each retained path adjoin the pᵢ in order to k(P). Each is
a divisor of the preceding full power plus one. We claim every pᵢ
is algebraic over k(P). Otherwise take the first transcendental
step. Apply the [starting-prime argument](SaturatedPaths.md#the-starting-prime)
at 2. At a transcendental product step a unit has residue
transcendental over the old residue field. This contradicts the
preceding algebraicity.

For clarity about the small coefficients, one needs just the
finitely many coefficients witnessing residue algebraicity here
and field algebraicity at the previous steps. Adjoin them first
over the rationals. A smooth projective model of their field has
all fixed heights o(a), and the valuation is trivial there.
Its product with the P-line, boundary P=0,∞, is saturated since
both log canonical height and truncated count are o(a).
The centre is generic on P=0. Resolving shifts and adjoining
the preceding algebraic coordinates preserves saturation and
the codimension-one centre by SaturatedPaths. At the proposed
transcendental step take the product with the pᵢ-line, with
boundary 0,∞ there. Its new truncated count is negligible because
the prime is already covered by the preceding shift. The centre
lies only on the inherited component since v(pᵢ)=0. A polynomial
relation on its residue over the small parameters would put the
centre in a proper closed subset of that component. Blowing up
the centre gives positive normalised log discrepancy, forbidden
by saturation. This is the single-component argument of
SaturatedPaths and does not require uniformity in moving models.

Now no stopping row can be reached. Use the
[curve argument](VojtaChildren.md#a-curve-over-the-small-field)
on each path with its integer quotients. The part up through
polynomiality works for arbitrary a. Indeed the reduced divisor
above 0 and ∞ of P on the curve has log canonical degree at
most zero by Theorem A since P has small radical. Thus P=λu^N
in a rational parameter u over k, with λ,u positive after a sign
choice. Every integer coordinate is polynomial in u by the
denominator argument there. The parameter has v(u)=1/N and
positive real growth rate 1/N. All these polynomials have
positive leading coefficients. Over the real closure of the
ordered field k, P+1 is positive for u≥0. Factoring it into the
first prime and its quotient makes both positive there since
neither can vanish. Iterating this argument on the next shift
makes every reached prime polynomial positive at zero. Its
residue zᵢ is therefore positive and cannot satisfy zᵢ^eᵢ=−1.

Finally every retained row now distributes its entire limiting
height inside the set. Summing these heights counts all internal
payments, yet the same rows also receive at least δ from the
binary row. This violates the incoming valuation identity. The
limiting assertion follows.

## Applying the assertion to pure paths

Suppose log n≤Ca and at most h paths suffice, with C,h fixed.
Each binary prime is a path top, so some binary payment has at
least a/h bits. Extract fixed path count and limiting top log
heights divided by a. For each top with positive limit take its
reverse path through the first row with positive limiting binary
cost, inclusive, or through the head if reached earlier.

This selects only boundedly many rows. To see it rigorously, take
limits at each fixed reverse rank, padding missing ranks by zero
and stabilising presence at each rank. Until a positive limiting
cost is met, each next existing vertex has the same positive
limiting height as the top since a reverse step sends X to
(X+1)/2^u. More than C divided by that height in such rows
contradicts the size bound. Thus the stopping rule is finite.

Each selected row of zero limiting cost either pays its next
selected vertex in full or is a head. A head can pay only tops,
and the omitted tops altogether have log size o(a). This is
precisely the forbidden finite set. The contradiction proves
the bounded-path conclusion.


## A long chain of primes at comparable heights

There is a stronger consequence for a fixed path bound h. For any
sequence with a tending to infinity one can extract a subsequence
with arbitrarily many consecutive **prime** vertices of a single
path, all of log size (λ+o(1))a for one fixed λ>0. The number of
these vertices tends to infinity and their total intervening cost
is o(a). This uses the same conditional input.

First, the maximum log height is O_h(a) unconditionally. Order the
paths by increasing top height Hᵢ. For the union of paths i through
the end, all external input is bounded by

    I ≤ (2^a+1) ∏_{j<i} X_top,j

since only heads can supply odd inputs between paths. The ratio
of outgoing to incoming products across this cut is the abundance
of that union, strictly above one and below two. Its excess above
one is at least 1/I. On the other hand each row in the union has
log height at least Hᵢ−a−1 since all path costs sum to a+1.
The excess is at most twice the reciprocal sum by the reciprocal
product bound, and there are at most a+1 odd rows. Hence

    Hᵢ ≤ 2a+O(log(2a))+∑_{j<i} Hⱼ.

Iteration proves the asserted bound. This step only uses integral
payments and applies to full powers.

Take subsequences as before, including limits at all fixed reverse
ranks on every path. Start at a top receiving at least a/h bits from 2. At each reached row
with cost o(a) follow every positive-rate odd payment, stopping at
rows of positive limiting cost. This is finitely branching since
nonheads have one recipient and heads pay only tops. Fix arrows
and limits by diagonal extraction. If the reachable set were
finite, the finite-set assertion would be contradicted. Hence
there is an infinite simple path, by applying the infinite path
lemma to finite simple walks of unbounded length. It passes
through at most h heads. After the last such head, all steps are
pure reverse steps of cost o(a) at each fixed rank. Their log
heights have a common positive limiting rate λ.

Every fixed rank has bounded exponent by the same SaturatedPaths
argument along the finite initial walk. Thus no fixed rank on
this tail can have odd exponent greater than one infinitely often.
Indeed by [lifting](FixedPowerArms.md#2-small-bases-on-a-pure-path)
this would require p+1 a power of two, and the step cost log(p+1)
would then have positive limiting rate.

Take an increasing number of initial ranks of this tail slowly
enough that their total cost is o(a), all their log heights are
(λ+o(1))a uniformly, and every exponent is even or one. There
are at most two squares among them. Otherwise two squares would
be separated by an even cumulative cost 2t, giving

    x² = (2^t y)² − V,     0<V<2^(2t)=2^o(a).

The gap below (2^t y)² to the previous square is 2^(λa/2+o(a)),
impossible. Removing at most two squares leaves a contiguous
block of primes whose length tends to infinity. This conclusion
still allows the jumps between those primes to grow.

