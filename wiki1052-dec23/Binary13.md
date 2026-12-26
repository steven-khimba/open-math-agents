# A second moment for split rows with arbitrary payments elsewhere

Let H_v=log₂ X_v for the full power X_v of an odd prime dividing a
unitary perfect number. Let S comprise all split odd targets, counting
2 as a supplier. Let E be the union of

* odd rows with two or more distinct odd targets,
* odd rows with t_v=ν₂(X_v+1)≥9,
* split targets other than those with exactly two equal payments.

Then, with the finite path inputs below and the classical Subspace Theorem,

    Σ_{v∈S} H_v² ≪ 1 + Σ_{v∈E} H_v².                              (1)

There is no gap, component, path or share hypothesis. An elementary
version adds the heights squared of only a bounded number of
exceptional split vertices specified below. Both versions rely on
the earlier finite word computations in [OneFive](OneFive.md) and
[EightSteps](EightSteps.md). The removal of exceptional arcs uses the Subspace Theorem,
without primitive-root density. The constants are absolute and large.

## Arcs

Start at each split outside E, with full power x². Its only odd
output exists since x²+1 is 2 modulo eight. Follow whole unary
vertices until reaching S, E, or a sink with no odd output.
Whole targets strictly decrease so this stops. Call the final
packet y. At a split outside E this is the square root of the
full power, while in all cases log y≤H_target. We have

    W_0=x²,      W_(i+1)=(W_i+1)/2^u_i,       W_l=y,     1≤u_i≤8,
    x²=2^h y−D,        h=Σ u_i,        1≤D<2^h.

Whole interiors are disjoint by unique supply. Call an arc clean
if every preterminal entry avoids all odd primes through 5000
and also 8191. Thus at most one arc per such prime is unclean.
We do not test the final packet.

## The two square residues

For a clean arc of sufficiently large h there is a run of 5000
ones before its last step. Indeed remove that step, and apply the
bounded nonunit count of [EightSteps](EightSteps.md#counting-nonunit-steps)
backwards on the remaining powers.  Call such arcs long,
meaning they contain a run of 5000 ones before the last step.
All other clean arcs are short, with h bounded absolutely.

Take a maximal run of length at least 5000 among the steps before
the last. All its entries are 1 modulo each of the 255 primes
p≤5000 for which 2 has order p−1, since otherwise iterating
W↦(W+1)/2 gives a zero within the run. Write M for their product,
which has bit length 2680.

Before the last step, excluding also the penultimate step if
necessary, all u_i are 1 or 5. Indeed each W_i with a further
preterminal successor is 1 modulo three and not 4 modulo five.
Thus u_i is odd if the next two entries are preterminal. Starting
at the square, residue 1 modulo five persists since 3 and 7 would
give 4 followed by a multiple of five. These facts cover all
steps preceding the long run. If that prefix is nonempty it
ends in 5. Read it backwards from the residue 1 modulo M, using
w↦2^u w−1. The only possible positive-length word giving a
nonzero square residue at every p|M, avoiding zero at every step,
is 5,5,1,1,1, giving 7921=89². Here is a standalone replay.

```python
from math import isqrt, prod
P = [p for p in range(3,5001,2)
     if all(p%d for d in range(2,isqrt(p)+1))
     and len({pow(2,j,p) for j in range(p-1)}) == p-1]
assert (len(P),prod(P).bit_length()) == (255,2680)
front = [31]
hits, sizes = [], []
while front:
    sizes.append(len(front))
    hits += [a for a in front if all(pow(a,(p-1)//2,p)==1 for p in P)]
    front = [b for a in front for b in (2*a-1,32*a-1)
             if all(b%p for p in P)]
assert sizes == [1,1,1,2,4,6,7,6,5,3,3,4,3,2,2,1,1,1,1,2,1,2,1]
assert hits == [7921]
```

The suffix after the run has total cost at most 8·143=1144.
Indeed before the last step it has length at most 142 by the
[finite descent](check_eight_prefix.py) from a run of sixty ones,
since the first step of a nonempty such suffix is nonunit and
all preterminal entries avoid the small bases. Include the last
step even if its endpoint is small.

Let A be 1 or 89 as determined by the prefix. Then x²≡A²
modulo M. If the run has length r and the prefix cost is b,
the reverse affine substitution gives 2^(r+b) dividing x²−A².
For large x write

    x = c 2^s + e A,     e=±1,     c odd positive,

using the larger valuation of x±A. Thus

    h ≤ s+1145,       log y ≥ log x−O(1).                         (2)

The second inequality also holds for short arcs by bounded h.

## At most one long arc at an equal split

On any long arc the terminal y is congruent modulo M to the
rational number obtained from 1 by the forward suffix maps.
It lies in (0,1] as a rational representative and has denominator
dividing 2^1144. Consequently two long arcs with the same packet
have identical rational representatives. If the representative
is one, both final steps have size one. Otherwise, erase leading
ones in the suffix. From its first nonunit step onwards the
representative is a reduced fraction with odd numerator and
denominator a positive power of two. It determines the final
step uniquely: reversing with too small an exponent gives a
nonpositive value and too large an exponent gives a value above
one, since the correct preceding value belongs to (0,1].
Thus the two last supplier powers agree. Whole interior vertices
have unique inputs, so the two arcs coincide. In particular at
a split outside E there is at most one long arc, and at most
two arcs altogether.

## Two successive clean arcs increase log height

For every fixed ρ<3/2 and sufficiently large H=log x, on two
successive clean arcs x→y→z with x≠y we have

    log z > ρ H.                                                   (3)

Suppose this fails along an unbounded sequence, taking 1<ρ<3/2.
Write H'=log y. By (2), H−O(1)≤H'≤ρ H+O(1). Both arcs are long
since their binary sums h,h' satisfy

    h ≥ 2H−H',       h' ≥ 2H'−ρ H.

Use primed symbols for the second arc. Then s≥h−1145 and
s'≥h'−1145. The leading terms c² 2^(2s) and c' 2^(h+s')
in the first arc equation differ by O(2^H) after expansion.
Both are divisible by 2 to at least (4−2ρ)H−O(1) places.
Since 4−2ρ>1 these terms agree. Hence

    c'=c²,       2s=h+s',       e c A 2^(s+1)+A²=e' A' 2^h−D.

The signs agree and δ=h−s≤1145. Also δ≥−7, since the left
side has magnitude at least 2^(s+1)−89² and the right at most
90·2^h. In particular c≤91·2^1145 for large H.

For p|M not dividing c, the congruences x²≡A² and y²≡A'²
give c 2^s≡−2eA and c² 2^(s−δ)≡−2eA' modulo p.
Thus M divides

    c (2^7 c A − 2^(δ+7) A').

Its absolute value is less than 2^2400 by the preceding bounds.
Hence c A = 2^δ A', so oddness forces δ=0. Substitution gives
D=−e A' 2^h−A². Since 1≤D<2^h and h tends to infinity,
we need e=−1 and A'=1, forcing c=A=1. Now x=y, a contradiction.

## Summation with mergers

Assign weight (log x)² to each nonexceptional equal split,
meaning each vertex of S outside E. Remove arcs returning to
their own start. Their starts have bounded height for clean
arcs: in the long case apply the proof of (3) twice around the
same arc without imposing x≠y. It gives x=2^s−1, a prime,
and then the [quadratic return classification](LowPowerReturns.md)
bounds x. In the short case the equation x²<2^h x suffices.
Unclean self-returns will be handled separately below.

For the elementary bound cut the unclean arcs and charge the
weights of their starts separately. Trace the remaining arcs
backwards at an equal split outside E. For each short incoming
arc take its start. For a long incoming arc instead take every
start one arc farther back, thus grouping two arcs. Charge the
intervening long start separately only when accounting for
single-arc distances to a terminal as explained below.
By (2), (3) with ρ=1.49 and the bounded h on short arcs,
the backwards ratios of log height are at most 0.51 for a
short arc, 0.51 for a long arc preceded in forward order by
a short arc, and 1/1.49 for two long arcs, above a fixed
height threshold. These estimates apply for large endpoint
height since y≤x² on each arc. At most one incoming arc
is long. Thus the grouped weights sum to at most

    max(2·0.51², 2·0.51²+1/1.49²) < 0.98

times the endpoint weight. This also covers two short arcs
above a long one since 2·0.51²<0.51²+1/1.49².

For precision, cut outgoing arcs also at every vertex of
bounded height below a sufficiently large fixed threshold.
Their total weight is bounded. No directed cycle survives,
since (3) would give strict growth every two steps around it.
The reverse trees have roots at cut starts or at arcs ending
in E or at sinks. At an equal-split root or any later grouped
node the intervening long start has weight at most twice that
node's weight by (2), or bounded height already accounted for.
Thus summing the geometric series of grouped generations costs
at most a constant times the root weight, including all skipped
vertices. For an endpoint in E or a sink, start a separate
tree at each immediate predecessor. Its weight is O((log y)²)
by (2), and the sum of these packet log squares is at most the
endpoint's squared log height. Sinks outside E have bounded
height. This proves (1) with the extra unclean starts charged.

## Removing the bounded number of unclean starts

Here we use the elementary part of the
[EightSteps height argument](EightSteps.md#a-uniform-height-estimate-on-each-path),
up to but excluding its primitive-root density estimate. On an
arbitrary arc with h unbounded, all but O(1) of its binary cost
lies in a single run of ones. Indeed discard the last forward
step, which may have a partial packet. The cited proof gives
a run of ones whose preceding reverse cost is bounded because
its input z satisfies log z≤log W_(l−1)+2^65, and throughout
the reversed path w−1 grows by at least the factor 2^u per
step. Its remaining reverse cost is bounded by the nonunit
count there. The small-base exclusions are part of that earlier
finite argument, so this statement allows all bases.

Write H=log x. Suppose along a sequence H tends to infinity
and h≥η H for fixed η>0. The bounded prefix before the long
run and its first 5000 entries must eventually avoid all the
small bases in the clean test. Otherwise one such entry is p^m
for a fixed odd p with m=O(H). Passing to a subsequence and
reversing a fixed prefix from the run gives

    p^m ≡ a  (mod 2^(h−O(1)))

for a fixed positive integer a, since the run consists of ones
and begins with a value congruent to 1 to its length in binary
places. Here m tends to infinity by the bounded initial cost.
This contradicts ν₂(p^m−a)=o(m), by the Subspace Theorem as
in [SplitRadical](SplitRadical.md#proof). Use the coordinates
(p^m,1), coordinate forms at infinity and p, and X−aY,Y at
2. The product at infinity and p cancels, and no fixed line
contains infinitely many distinct such points.

Consequently the square prefix calculation still applies, using
the bounded prefix and 5000 initial ones, with the run extended
maximally towards the start. In particular x is congruent to
±1 or ±89 modulo 2^(h−O(1)). The implied constant may now
be much larger than 1145. This proves log y≥H−O(1) on every
arc, since h<H already suffices and unbounded losses would
give a sequence with h≥H.

We claim that an unclean arc followed by any arc satisfies
log z>1.49 H for large H, even for a self-return. Otherwise
both binary sums are ≥0.51 H−O(1) as before. Hence

    y ≡ b  (mod 2^(0.51 H−O(1)))     with b∈{1,−1,89,−89}.

Choose a preterminal small-base entry p^m on the first arc.
It must occur within o(H) binary cost of the endpoint. Indeed
any positive fraction left in the run after it contradicts
ν₂(p^m−1)=o(m), and the rest of the suffix costs O(1).
The bounded suffix and the intervening ones give

    p^m = 2^k (d y−f) + 1

for k=o(H) and bounded integers d>0,f, by reversing the
suffix, then k ones. If the entry is in the suffix itself
take k=0 and include the extra one in f. Thus m is comparable
to H since log y≥H−O(1), and along a subsequence

    p^m − g 2^k − 1 ≡ 0  (mod 2^(0.51 H−O(1)))

with g fixed. For bounded k this contradicts the preceding
two-coordinate estimate (a zero constant is impossible too).
Otherwise take k tending to infinity. Apply the same Subspace
Theorem to (p^m,2^k,1) with coordinate forms at infinity and
p, and X−gY−Z,Y,Z at 2. The product is exponentially small
in H and the height is at most exponential in H. A fixed
nontrivial linear relation on a subsequence is impossible
since p^m dominates 2^k and 2^k tends to infinity. This
proves the claim.

Finally follow any unclean start forward. Until a terminal
in E or at a sink, each step loses at most O(1) in log packet
height. For large starting height, two steps give a factor
at least 1.49 if the first arc is unclean or both are clean.
If the first is clean and the second unclean, take three
steps instead, giving a factor at least 1.4 for sufficiently
large starting height. Clean self-returns have bounded height
as already shown. Thus a large unclean start must reach a
terminal, since the graph is finite and the grouped heights
increase strictly. Its weight is O(1+H_target²) there. There
are only boundedly many such starts, proving (1).

The argument leaves unrestricted branching, unequal splits
and large binary payments open. The reverse enumeration above
was run directly. The larger earlier finite word computations
are inherited inputs and were not repeated here.
