# A simultaneous lower bound from the two signs

Write a=ν₂(n)=2m with m odd for a unitary perfect number n. Put
Y=2^a+1, s=ω(Y), R=n/8^a. A seed is a prime dividing Y. Write
X_p for the full power of p in n and h(X) for the odd part of X+1.
With binary logs, put

    V = ∏_{p seed} X_p / Y,       H = ∏_{p odd nonseed} h(X_p).

**Computer-assisted claim.** For all sufficiently large a of this form,

    VH ≥ 7·9^11/36,       s + log R ≥ log(7·9^11/36) > 32.506.      (1)

In particular **at least 33 distinct seeds** are needed if n≤8^a.
There is no bound assumed on s or R. We give a second bound below
of over 29 million bits for a different product of coefficients
when s and R are bounded.

Both numerical deductions use the published [GIMPS list of
Mersenne primes](https://www.mersenne.org/primes/), taking its
completeness through index 25,964,951 as an external finite input.
The range used ends at rank 42, well before the provisional rank
in that table. The calculation below verifies the deductions from
the table. It does not repeat the underlying primality searches.

The two signs come from the [factorisation](Signs47.md) used in
[Local51](Local51.md) and [AllLevels51](AllLevels51.md). We take a
real limit on each side and charge a fixed Mersenne prime to at most
one side. Crucially, a fixed seed's full size need not be charged to
the denominator bound in the proof of (1).

## The two groups

Every seed p is 1 modulo four by the order of two, so h(X_p)=(X_p+1)/2.
The [size identity](Active50.md#paying-for-the-nonseed-heads) gives
log(VH)≤s+log R. Indeed n/8^a equals

    (Y/2^a)^2 · 2^(−s) VH ∏_{p seed} (1+1/X_p).

For now consider any sequence with a tending to infinity and VH
bounded. The two positive coprime factors

    F_± = 2^m+1 ± 2^((m+1)/2) = 2^m f_±

multiply to Y. Work separately with each factor F, writing f=F/2^m.
Use as roots all X_p with p dividing F. As in Local51 attach to
each root every simple odd nonseed prime q dividing X_p+1. These
leaves have unique suppliers by unitary perfection, hence are
distinct even between signs. Write

    X_p+1 = 2u_p ∏_{attached q} q,       q+1 = D_q 2^j_q,
    J = ∏_{roots} X_p / F,       U = ∏_{roots} u_p ∏_{leaves} D_q,

where u_p and D_q are odd. The product A of the abundance ratios
1+1/X of these vertices satisfies

    A f = 2^t U/J,       t = #roots + Σ_{leaves} j_q − m.           (2)

The J on the two signs multiply to V, and

    U_+ U_− ≤ V H².                                                 (3)

Indeed the odd successor parts of the odd blocks multiply to
V times the product of the nonseed blocks. After removing the
leaves all remaining payments from the roots go into V or into
repeated nonseeds. Such a nonseed X=p^e satisfies X≤h(X)².
For even e use h(X)=(X+1)/2. For odd e≥3 use
h(X)≥(X+1)/(p+1)≥√X since p^(3/2)≥p+1 for p≥3.
The leaf factors D_q come from the simple nonseeds, disjoint
from the repeated ones. This proves (3).

## Both signs have infinitely many fixed ordinary leaves

A leaf is ordinary if D_q=1. It is then a Mersenne prime with
prime index j_q. There are boundedly many other leaves by (3),
and boundedly many roots with no leaves since u_p≥3 there.
By (2), 1≤A≤2 and f tending to one, we may pass to a subsequence
fixing U,J,t separately on both signs. Stabilise by diagonal
selection every fixed vertex's membership and role in each group.
At a fixed root the leaf list stabilises as it is a subset of
a fixed finite set. Every attached leaf is smaller than its root.

The abundance of the fixed vertices on either sign is exactly
2^t U/J. To justify the limit even with unbounded root count,
ordinary leaves have a uniform geometric reciprocal tail by
distinct indices. The other leaves and roots with no leaves
are bounded in number. For roots with leaves, those with some
leaf above a fixed cutoff can be charged to one such leaf each.
The number of other roots with leaves is bounded in terms of
the cutoff. These observations give a uniformly vanishing tail
as the vertex size grows.

Suppose that one sign has finitely many fixed ordinary leaves.
Then all its fixed vertices form a finite list, as each fixed
root with leaves requires a different fixed leaf. Remove this
list. The remaining abundance times f is exactly one, by (2)
and the fixed abundance just found. If anything was removed,
the updated odd coefficient U' in (2) is

    ∏_{kept roots} u_p · ∏_{kept leaves} D_q · ∏_{removed roots} X_p
        · ∏_{removed leaves of kept roots} q.

Indeed every leaf of a removed root is removed. Equality forces
U'=J by oddness. Any removed root's entire power in U' has
strictly more copies of its base than J does. With only leaves
removed their primes are absent from J. Both cases are impossible.

For clarity, we also give the initial equality exclusion of
[Local51](Local51.md#the-exact-crossing-cannot-occur) in this
setting. If nothing was removed and A f=1, then f<1. Set
g=(m−1)/2 and x=2^(−g). We have f=1−x+x²/2 and
A=1+x+x²/2+O(x³). Every vertex has log size at least g−O(1).
If J>1, a fixed prime dividing J is a seed with full block of
log size O(log a), since lifting the exponent bounds its valuation
in Y by a constant plus its valuation in a, and V is bounded.
This is impossible. Hence J=U=1. Every root has a leaf, all
leaves are ordinary, and their indices exceed g since a leaf
of index ≤g contributes at least x/(1−x) to A−1. Pair each
root with a different attached leaf q, so the root is at least
2q−1. The sum of 2^(−j) over eligible indices j>g is at most
(2/3−1/32)x. Indeed the odd indices give at most (2/3)x, and
when the first is g+1 at least one of g+1,g+3,g+5 is composite
by divisibility by three. Otherwise the odd indices give at most
x/3. Thus ln A ≤ (3/2+o(1))(2/3−1/32)x, contradicting ln A∼x.

Consequently each sign has infinitely many fixed ordinary leaves.

## A budget for the exceptional leaves

Call a fixed leaf exceptional if D_q>1, and let r count them
across both signs. We claim

    VH ≥ (7/36) 9^r.                                                (4)

Take any sufficiently late solution containing these leaves. Their
D_q all contribute to H. Each D_q≥9 already pays nine. If k
leaves have D_q=3, their payments give at least k copies of three
in n. Three is a nonseed and its block contributes at least
3^k/4 to H when k>0. This is separate from the leaf charges,
since a leaf is simple and already has its supplier. Thus these
leaves together pay at least 9^k/4 including their own D_q.
Those with D_q=5 pay at least 25 apiece including the extra
copies in V at the seed five. For l leaves with D_q=7, seven
is a nonseed by its odd order. At l=1 their charge seven suffices.
At l≥2 include the block of seven, which contributes at least
7^l/8 to H. Since 49^l/8≥9^l for l≥2 the loss here is at most
a factor 7/9. This proves (4).

## Prefix capacities for both signs

Assume towards contradiction VH<7·9^11/36 along the sequence,
so log(VH)<33 and r≤10. On one sign order the fixed leaves by
increasing z=log(q+1). At every finite prefix include also all
fixed roots whose leaves are all in the prefix, including roots
with no leaves. Write P for the product of X/(X+1) over this
finite selection. Put P_∞=J/(2^t U). With z the next leaf size,

    0 < P−P_∞ ≤ 24·2^(−z).

Indeed at least one leaf is omitted. The remaining ordinary
leaves have total loss at most 2·2^(−z) and the other leaves
at most 10·2^(−z). Every omitted fixed root has a different
omitted leaf with at least its loss.

Let l be the number of prefix leaves, c the number of included
roots. Cancelling leaf numerators at the included roots, the
denominator of P divides

    2^(c+Σ j_q) U,

where the sum is over prefix leaves. This divisibility holds
in every sufficiently late solution for the fixed prefix. The
denominator of P_∞ divides 2^max(0,t) U. Also
t≤1+log J by the limiting abundance bound. Hence integer spacing
and (3) give

    z ≤ Σ_{prefix} j_q + c + log U + 1 + log J + log 24.
    c ≤ l + log U / log 3,       log U + log J ≤ 2 log(VH) < 66.

In particular, at every step

    z+1 ≤ 128 + Σ_{prefix} (z_q+1).                                (5)

Start each sign with capacity 128. Processing an ordinary index
i requires capacity at least i, and adds i+1. Processing an
exceptional leaf can at most double the capacity, by (5).
Allow a full doubling without any other restriction. This only
enlarges the possibilities. Both signs eventually need capacity
at least 20,996,011, since each has infinitely many ordinary
indices.

Here is an exact finite check that ten doublings across both
signs cannot suffice. In increasing order, skip each candidate
ordinary index or assign it to either sign. Between selected
indices postpone each doubling until needed. Indeed doubling
after an addition gives at least the capacity of doubling before
it, so surplus doublings can always be deferred. For the same
doubling count, a sorted capacity pair dominated in both
coordinates by another is unnecessary since the signs have
identical rules. Final doublings reach the cutoff independently.

```python
indices = [2,3,5,7,13,17,19,31,61,89,107,127,521,607,1279,
           2203,2281,3217,4253,4423,9689,9941,11213,19937,
           21701,23209,44497,86243,110503,132049,216091,
           756839,859433,1257787,1398269,2976221,3021377,
           6972593,13466917,20996011,24036583,25964951]
cut = 20996011

def reach(c, target):
    h = 0
    while c < target:
        c *= 2
        h += 1
    return c, h

states = {0: [(128,128)]}
for i in indices:
    if i >= cut:
        break
    choices = {}
    for k, pairs in states.items():
        for x,y in pairs:
            choices.setdefault(k, []).append((x,y))
            for u,v in ((x,y),(y,x)):
                c,h = reach(u,i)
                if k+h <= 10:
                    choices.setdefault(k+h, []).append(tuple(sorted((c+i+1,v))))
    states = {}
    for k, pairs in choices.items():
        best = 0
        kept = []
        for x,y in sorted(pairs, reverse=True):
            if y > best:
                kept.append((x,y))
                best = y
        states[k] = kept

answer = min(k+reach(x,cut)[1]+reach(y,cut)[1]
             for k,pairs in states.items() for x,y in pairs)
assert answer == 11
assert sum(i for i in indices if i < 13466917) == 17946857
```

This contradicts r≤10 and proves (1). The computation gives a
necessary condition on the two limiting products. It does not
claim a feasible configuration at eleven doublings.

## A larger coefficient bound when the seed count is bounded

Suppose now that both s and R are bounded along a sequence
with a tending to infinity through twice-odd values. Then VH is
bounded and the two infinite fixed sets above exist after passing
to a subsequence. On each sign label the boundedly many roots
so each is fixed or tends to infinity. Write Y₀ for the product
of their Y-parts at the fixed roots, stabilised by a further
subsequence. A moving root has no extra copies beyond Y, since
its base tends to infinity by lifting and V is bounded.

Use only the leaves of the moving roots. Among the boundedly
many nonordinary leaves there, stabilise each as fixed or tending
to infinity, fixing D_q in the latter case. Define the odd integer

    G = Y₀ · ∏_{moving roots} u_p
           · ∏_{fixed nonordinary leaves there} q
           · ∏_{moving nonordinary leaves there} D_q.

All these data can be fixed along the subsequence. Let I be the
stabilised set of ordinary indices on the moving roots of this
sign. Only finitely many fixed leaves could have been on fixed
roots, so I is infinite. We have

    ∏_{i∈I} (1−2^(−i)) = 2^L/G,       L a nonnegative integer.      (6)

Indeed F is Y₀ times the product of the moving root powers.
Replace each moving root X by (X+1) X/(X+1), use its leaf
factorisation and extract powers of two from ordinary leaves
and moving nonordinary leaves. This gives

    2^m f = G 2^N ∏_{ordinary} (1−2^(−i))
                    ∏_{moving nonordinary} (1−1/(D_q 2^j_q))
                    ∏_{moving roots} X/(X+1),

where N counts one per moving root plus the indices of the
extracted leaves. The last two products tend to one. The first
has a uniform geometric tail and is at least 1−Σ_{i≥2}2^(−i)=1/2,
strictly greater in the limit since some indices are composite.
Thus 2^(m−N) tends to a positive finite limit and is eventually
constant. Its exponent L cannot be negative since G≥1 and the
limiting product exceeds 1/2. This proves (6).

On each sign let t,k be its first two indices in I at least
13,466,917. Let S be the sum of indices strictly before t and
Q the product of 2^i−1 for i≤t in I. The positive integer

    d = GQ − 2^(S+t+L)

is at most G·2^(S+t+1−k) by the tail in (6). But d+2^(S+t+L)
is divisible by 2^t−1. Reducing the exponent modulo t gives
d≥2^(t−1)−1, so log G≥k−S−3. The two second indices k are at
least 20,996,011 and 25,964,951 in increasing order since the
four selected primes are distinct. The combined S is at most
17,946,857 by the same table. Consequently

    log(G_+ G_−) ≥ 29,014,099.

These G include the fixed seed parts and entire fixed
nonordinary leaves, so this last bound does not transfer directly
to VH. Neither bound excludes all large solutions.
