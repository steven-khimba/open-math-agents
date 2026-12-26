# Many private Mersenne indices at a blocked prime

Use [Escape14](Escape14.md), retaining the same dense progression
and the same negligible exceptions. Call q blocked if every odd r
dividing q^k+1 pays only simple Mersenne primes and possibly q,
where j=ν₂(e_q) and k=2^j. Use binary logs in this note.

For a blocked q let s count the distinct Mersenne indices among
the odd factors of all the r+1. They are private to q by Escape14.
Then

    s ≥ (1−o(1)) max(log q, (2/3) log j).                          (1)

If all multiplicities b_r=ν_r(q^k+1) are at most B, one also has

    s ≫ j / log(2jB).                                             (2)

In particular either s≥√j or some r receives at least 2^(c√j)
copies from q, with c>0 absolute. This uses a real logarithmic
forms estimate. It is independent of the overall size of n and
allows arbitrary odd parts of the exponents e_q.

## Prefix products from above

Write E=k log q. By Escape14 we have j≥q^(1−o(1))/3 and

    r+1=2q^{a_r} ∏_(i in I_r) (2^i−1),

where all I_r are nonempty and disjoint. Thus the product
(1+q^(−k)) has an exact representation

    2^U q^(−V) ∏_r [ (1−1/(r+1)) ∏_(i in I_r)(1−2^(−i)) ]^b_r,

with U=1+Σ b_r(1+Σ_(i in I_r) i), V=k−Σ b_r a_r. In particular
0<V≤k by r≥q^{a_r}. Also U≪E, since i≤2 log(2^i−1)
and Σ b_r log r<E.

Make a list of the s index events with sizes i, together with
one final event per r of size log(r+1), sorted by size. At a tie
process the index first. There are L≤2s events. Start with
2^U q^(−V), multiplying in each correction factor with its full
exponent as its event is processed. Every prefix is at least
1+q^(−k), so nonvanishing needs no exceptional case. For the
next event size z (use E when finished), the prefix Y satisfies

    0 < log Y ≪ E 2^(−z).

Indeed each omitted log costs O(b_r 2^(−z)), and
Σ b_r(1+|I_r|)≪E by the same size calculation. When z≤2 log E
the bounds on z below hold directly. Otherwise one may replace
log Y by Y−1 at cost of an absolute factor.

Use [Matveev's real product bound](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
in rational degree one with the dependence on the number of
factors as in [RectangleExtensions](RectangleExtensions.md).
Specifically for t rational bases with binary logarithmic heights
at most h_i≥1 and exponent bound O(E), the negative log of the
nonzero distance from one is at most

    C^t log(2E) ∏ h_i

for an absolute C. Height here is the log of the larger reduced
numerator and denominator. Zero exponents and unit bases may
be omitted.

## Keeping arbitrary multiplicities

Group the processed correction factors separately by r, keeping
b_r as an exponent. For a partially processed row the rational
base has height at most the sum of its processed indices. A
completed row has height at most 1+log(r+1) plus that sum.
Let S_r denote the sum of processed event sizes at r. The
preceding comparison gives

    z ≤ C^(s+2) log(2E) log q ∏_r (1+S_r).                       (3)

Put K=C^(s+2) log(2E) log q ≥ 3 and let P=K∏(1+S_r).
Each event of size z≤P increases P to at most 2P². Thus
log P+1 at most doubles. At the end P≥E by (3). Every I_r
has at least two elements, since a_r is even by Escape14
and (r+1)/2≡1 modulo four, so an even number of Mersenne
primes is required. Hence L≤3s/2 and

    log E ≤ 2^(3s/2) (1+log K).

If s>2 log j, (1) follows immediately. Otherwise log K=O(log j)
and log E≥j, giving the (2/3) log j bound up to O(log log j).
When j≥q² this already implies (1).

Suppose therefore j<q². Each event log(r+1) with a_r>0 has
size at least 2^(q^(1−o(1))) by the argument in Escape14
applied to the bare r+1. Stop before the first such event,
or at the end if none occurs. At this prefix P≥2^(q^(1−o(1)))
by (3), since E itself meets the bound. For a_r=0 the final
event log(r+1)≤1+Σ_(i in I_r)i costs at most a factor two
in P, increasing log P by at most one. Only the s index
events need the doubling estimate. Consequently

    q^(1−o(1)) ≤ 2^s (1+log K+s),

giving the log q bound as claimed.

## Controlling repeated copies

Instead combine every processed correction into one rational,
including its multiplicity. Its log height is at most B S, where
S is the sum of processed event sizes without multiplicity.
Using only the three bases 2, q and this rational gives

    z ≪ log(2E) log q (1+B S).

Thus each step multiplies 1+S by at most O(B log(2E) log q),
and the final comparison supplies E with one more factor.
Taking logs and using L≤3s/2 gives (2). In particular when
log B≤j^o(1) this forces s≥j^(1−o(1))≥q^(1−o(1)).
The square-root dichotomy follows directly by substituting
s<√j and absorbing log(2j)=o(√j).

## A simultaneous cost in a dense progression

For instance if a positive relative reciprocal fraction in the
progression of Escape14 is blocked, there are at least
exp((1−o(1))√(ln X)) private groups, each containing at least
(1−o(1))√(ln X)/ln 2 Mersenne indices. Here ln denotes natural
logarithm. Indeed each q has ln q≥√(ln X) and the progression
weight is at least exp(−o(√(ln X))) by its modulus bound.
All the indices in these groups exceed q^(1−o(1)) and their
terminal binary payments are disjoint. The result does not
assert an upper bound on the available Mersenne primes or
rule out paths to distinct nonterminal recipients.

## Every repeated child has a separate cost

Let f=e_r>1 for one of the children. Let m count the terminal
indices in the entire r^f+1, including those in r+1. Put
φ=(1+√5)/2. Then

    m ≥ (1−o(1)) log q / log φ.                                   (4)

These sets of indices are disjoint across the repeated children.
The cost (4) overlaps (1) at the indices from r+1.

By UnitExponent this r is mixed. Put H=log r, W=log H, L=log f.
The large multiplicity conclusion of Escape14 applies to every
mixed r, so

    W+L=log(fH) ≥ q^(1−o(1)).

Also H≥j since r≡1 modulo 2k. We can assume m≤3 log q
throughout this proof, since otherwise (4) holds immediately.

First express (r^f+1)/r^f as a product on 2,q,r and the m
correction factors (1−2^(−i)), each with exponent one. As in
the proof of (2) all prefixes are above one and one may merge
all processed corrections into a single rational. Matveev now
gives for the next index z, or fH at completion,

    z ≪ log(2fH) H log q (1+S),

with S the sum of processed indices. The height H here is for r,
and all exponents are O(fH). Therefore

    W+L ≪ (m+1)(W+log(2+W+L)+log log q).

Since W+L≥q^(1−o(1)), the term containing log(2+W+L)
is absorbed on the left. Also W≥log j≥(1−o(1))log q.
Consequently W+L≪(m+1)W and W≥q^(1−o(1)).

Now form the ratio (r+1)^f/(r^f+1). The q exponent α in
this ratio is nonzero. If q does not divide r+1 this follows
from mixedness. Otherwise α=(f−1)ν_q(r+1)−ν_q(f)>0 by
lifting. Write I for the terminal indices in r+1, J for those
in r^f+1 outside I. The ratio is

    2^T q^α ∏_(i in I)(1−2^(−i))^(f−1) ∏_(i in J)(1−2^(−i))^(−1)

for some integer T of absolute value O(fH). None of the
terminal primes is q since q is split. Thus every prefix is
different from one by its q valuation, in any ordering.

Process indices through size H in increasing order and set the
final target to H, leaving larger indices unprocessed. If the
next target is z≤H the absolute log of the prefix is
O((m+1)f 2^(−z)), since the full ratio has log O(f/r).
Combining processed terms separately on I,J gives, by Matveev,

    z ≤ K (1+S_I)(1+S_J),     K=C log(2fH) log q,

where S_I,S_J are the corresponding sums of processed indices.
Small z≤2 log(2(m+1)f) are absorbed directly. All exponents,
including α, are O(fH).

Write x=log(2K(1+S_I)), y=log(2K(1+S_J)). Each step replaces
one variable by at most x+y, leaving the other unchanged.
Starting at x=y=log(2K), the sorted pair is thus bounded
componentwise after t steps by (F_(t+2),F_(t+1)) log(2K)
in decreasing order, for Fibonacci numbers F₁=F₂=1. The
final comparison gives

    W ≤ O(φ^m log(2K)) ≪ φ^m log W,

using W+L≪(m+1)W. Taking logs proves (4). No finiteness
of the set of Mersenne primes is used.

In particular the total number of private terminal indices over
all r^e_r+1 at a blocked q is at least (1−o(1))log q/log φ.
If no r repeats, use (2) with B=1. Otherwise use (4) once.

An exact check tested the sorted Fibonacci comparison on all
131,071 words of lengths zero through sixteen indicating which
coordinate to replace by the sum, with both initial values one.
This checks the recurrence only.
