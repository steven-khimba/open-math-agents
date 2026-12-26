# A bound on all closed splits from the branching rows alone

Use [Binary11](Binary11.md) with K=2. Let C be the closed low
vertices and let B consist of the vertices of C paying at least
two distinct odd targets. Write S for the split vertices of C,
counting all suppliers, and H_v=log₂ X_v. Let R consist of closed rows reachable from a split or a branching
row by an odd path of length zero or more in C. All logs below
are binary.

**Result.** With absolute constants and no component or path
assumptions,

    |S|       ≪ 1 + Σ_{v∈B} log(1+H_v),
    Σ_{v∈S} H_v + |R| ≪ 1 + Σ_{v∈B} H_v.                         (1)

These inequalities also hold on any forward-closed subset of
low rows. In particular a large closed component with little
branching requires a large branching power. With b≥1 branching
rows and k splits in such a subset,

    max_{v∈B} H_v ≥ 2^(c k/b) − 1

for an absolute c>0 when k is sufficiently large. The set R includes every nontrivial strongly connected component,
since a cycle cannot consist solely of whole targets.

## Which unary paths can merge

Start at a nonbranching split with full power x² and follow
its unique odd output through unsplit unary vertices up to the
next split, a branching vertex or a sink paying only to 2.
Stop on entering that vertex. There is an odd output at the
start since x²+1 is 2 modulo eight and exceeds two. A cycle
of unsplit rows is impossible by strict decrease. Write y for
the packet into the final target, either its full power or
its square root. Thus

    W_0=x²,    W_j+1=2^u_j W_(j+1),    W_l=y,    1≤u_j≤4,
    x²=2^h y−D,     h=Σ u_j,    1≤D<2^h.

The intermediate powers are all whole. Call such an arc clean
if every entry, including the packet, avoids the bases 3 and 5.
At most six arcs are not clean. Each base can be an endpoint
of at most two arcs and the start or interior of at most one,
since a whole intermediate vertex has unique supply.

On a clean arc W_0≡1 modulo five, since residue 4 would pay 5.
In fact all W_j before the endpoint are 1 modulo five and
all payments except possibly the last have u_j=1. To see this,
each W_j before the endpoint is 1 modulo three since it cannot
pay 3. Thus u_j is odd when j<l−1. Starting with residue 1
modulo five, u_j=3 would give residue 4 followed by a payment
to 5. This proves the assertion by induction. Consequently

    2^u_(l−1) y ≡ 2  (mod 5).

The packet y is the same at both suppliers of a split.
As 2 has order four modulo five, it determines the last u
uniquely and hence also the last supplier power. Following the
unique whole inputs backwards to the first split shows that
**at most one clean arc ends at each target**.

## Growth every two arcs

Let H=log x. Write x=c 2^s+e with e=±1, s≥2 and c odd.
The initial l−1 ones give 2^(l−1) dividing x²−1, with odd
successor W_(l−1). Thus l−1≤s and

    h≤s+4≤H+5,       log y≥H−5.                                    (2)

Consider two consecutive clean arcs x→y→z with distinct
starting bases. Here y² starts the second arc. We claim that
for H sufficiently large

    log z > 1.1 H.                                                  (3)

Otherwise put H'=log y, write y=c' 2^s'+e' in the same manner,
and denote the second binary sum by h'. By (2),

    H−5 ≤ H' ≤ 1.1 H+5,
    s ≥ h−4 ≥ 0.9 H−9,      s' ≥ h'−4 ≥ 0.9 H−14.

The leading terms c² 2^(2s) and c' 2^(h+s') in the first
arc equation differ by O(2^H) after expansion. Both are divisible
by 2 to at least 1.8 H−O(1) places. Hence

    c'=c²,      2s=h+s',      e c 2^(s+1)+1=e' 2^h−D.

The signs agree. Also 2^(s+1)−1<2^(h+1) gives h≥s. Put
δ=h−s, so 0≤δ≤4 and c≤16 by the last equality.

For every p in {3,5,11,13}, one has

    x² ≡ y² ≡ 1   (mod p).

Indeed the initial strings of ones have length tending to
infinity since h and h' do. On the first string the entries
are 1+(x²−1)/2^j. If x²−1 is nonzero modulo p, the powers of
2 modulo p exhaust its units, giving at least two entries
divisible by p before the endpoint, impossible on distinct
bases. The second string is identical in form.

For any of these p not dividing c we therefore have

    c 2^s ≡ −2e,      c² 2^(s−δ) ≡ −2e   (mod p).

Thus 3·5·11·13 divides c(c−2^δ), whose absolute value is at
most 256. Hence c=2^δ and oddness gives c=1 and δ=0.
It follows that y=x, excluded by the distinct starting bases.
This proves (3). The use of a fixed list of primitive-root
primes here needs no density conjecture.

## Summation through arbitrary components

Remove arcs on unary cycles first. All vertices on such cycles
together have bounded powers and bounded count by Binary11.
Treat them as additional endpoints. The remaining arcs have
no directed cycles. Delete the at most six unclean arcs.
The nonbranching split vertices off the cycles are now arranged
in disjoint chains since clean indegrees and outdegrees are
at most one. Endpoints are branching vertices, sinks, removed
cycle vertices, or the starts of unclean arcs. There are at most
two sinks, since 2^u−1 for u≤4 gives only 3 and 7 as odd
prime powers.

On a clean chain ending in a packet of log height P, the sum
of log heights of its starting square roots is O(1+P) and
their count is O(1+log(1+P)). Indeed up to the absolute
threshold in (3) there are only boundedly many distinct roots.
Once a root exceeds this threshold by more than five, the next
one exceeds the threshold as well by (2), and then alternate
entries grow geometrically by (3). The last two are bounded
in height by P+10. For a chain ending at the start of an
unclean arc use the log height of that starting root for P.

Across each unclean arc the input root has log height
O(1+log y) by [Binary11 (2)](Binary11.md#a-bounded-endpoint-bounds-all-preceding-unary-splits).
There are at most six such arcs in total. Following their
downstream chains to a final endpoint therefore bounds each
of their starting log heights by O(1+max_{v∈B} H_v), taking
the empty maximum as zero. Each ordinary endpoint has at most
one incoming clean chain. Summing the chain estimates and adding
branching splits directly proves both estimates concerning S.

Finally R is forward closed and all of its external inputs
enter S or B, since a whole vertex reached by a positive-length
path from these sets has its sole supplier in R. If I is the
product of external inputs then

    2^(Σ_{v∈R} t_v) / I = ∏_{v∈R}(1+1/X_v) ≤ 2.

Thus |R|≤1+log I≤1+Σ_{v∈S∪B} H_v, proving (1).

## Conditional extension to the entire closed set

Under the primitive-root prime density input of [ArtinForest](ArtinForest.md#inputs-and-provenance),
|R| in (1) can be replaced by |C|. The rows outside R form
whole unary strings ending at packets on B or S or at sinks.
Indeed each has at most one supplier and at most one target,
with no cycles. The end packets on B and S have total log
height bounded by Σ_{v∈B∪S} H_v, counting both suppliers.

Starting backwards from an odd end packet y≥3, such a string
is formed by steps w↦2^u w−1, 1≤u≤4. Cut at the at most
three bases 3, 5, 7. On each remaining string after the first
step the entries are 1 modulo three and all subsequent u are
odd. The [modulo five table](Binary10.md#long-whole-chains-from-fixed-bottoms)
shows all but a bounded number of steps form a single run
of ones. Indeed state 4 cannot recur, state 2 forces state 3
if continued, and from 3 the only permitted step is u=3,
subtracting one modulo seven and hence lasting at most six
steps. A run of length L from w produces 1+2^j(w−1) for
1≤j≤L. Every odd prime p≤L/2 with 2 primitive modulo p
must divide w−1, or there are two hits on the same base.
By the stated density input their product has log ≫ L
for large L. Thus L=O(1+log w). Each step increases the log
height by at most four, so through the bounded number of
pieces the total length is O(1+log y). For strings ending
at a sink use its full power 3 or 7 as y and count that sink
separately. Summing proves the conditional extension.

In particular under that input, if all simple paths to a first
high row from low vertices have at most (1−ε)log T increases
of full power, then Σ_{v∈B} H_v ≫_ε log log T for large T.
Indeed each increase at most doubles the log height, so every
nonclosed low power has log height ≫ T^ε. The uniform tail
and integer deficit argument of [Binary10](Binary10.md#the-vertices-needed-for-abundance)
gives |C| ≫_ε log log T.

The bounds allow a few very large branching rows, and they
leave long increasing paths to high rows open.

## Finite controls

For odd x between 7 and 300000 coprime to 15, iterating the
odd part of w+1 from w=x² up to the first payment above four,
a multiple of 3 or 5 or the value one gave 154,980 retained
steps. Each satisfied 2^u y≡2 modulo five. An integer replay
also verified the four orders of 2 and that only (c,δ)=(1,0)
survives the divisibility by 2145 for odd 1≤c≤16 and 0≤δ≤4.
These are controls on the local arithmetic only.
