# A gap around the square-root count of direct sources

Use natural logs. In a doubling band X≤p<2X put

    h=log X,      L=log h,      U=exp(h^0.01).

Select any family of simple odd primes p of a unitary perfect n
whose unique supplier b is binary or repeated, so the simple run
from b to p consists of p alone. Write d=ord_p(b)/2. This
integer divides e_b with odd quotient. For each q dividing p+1,
including q=2, let Y=X/q and form the set A_q of **distinct**
pairs (b,d) used by selected rows paying q in this band.

**Result.** Except for selected p≥T of reciprocal sum
O(1/log log T), simultaneously for every prime q dividing p+1,

    d < √Y/U   or   d > √Y U,                                    (1)
    Σ_((b,d) in A_q) (1+log b/h) ≥ √Y U^(1/2).                    (2)

The constants are uniform in n and in the selection. One may
take all X to be powers of two. In particular with sources
b≤X^C and at most B distinct levels d per source in this band,
the incoming degree in the [graph of Escape23](Escape23.md)
satisfies

    I(q) ≥ √(X/q) exp((log X)^0.01/2) / ((1+C)B).

Here B can be taken to be the maximum divisor count of the odd
part of the source exponents. The result counts actual direct
inputs irrespective of outdegrees. It excludes escape at the
square-root threshold in the number of source and order pairs,
even if each source reaches arbitrarily many destinations.

## A shifted divisor gap, uniform in every q

The key estimate is independent of the graph. Outside
O(X/(h L²)) primes p in the band, every q|p+1 satisfies

    Y≥exp(h/L²),       p−1 has no divisor in [√Y/U,√Y U].         (3)

The first condition follows from the
[prime pair sieve](DirectOrderCost.md#counting-in-one-band).
For the second, adapt the
[divisor argument of PairFlow](PairFlow.md#the-order-forced-by-the-partner).
A complication is that the larger complementary divisor can
exceed Y. We count that divisor in a progression rather than
assuming the modulus fits a direct count of p.

Write ω for the number of distinct prime factors. Discard p with
ω(p−1)>1.5L. Indeed

    Σ_(X≤p<2X) 2^ω(p−1) ≤ 2 Σ_(a≤√(2X)) #{p : a|p−1} ≪ X

by Brun–Titchmarsh and Σ_(a≤x) 1/φ(a) ≪ log(2x).
Thus the loss is O(X/h^(1.5 log 2)). Also discard p−1
divisible by any square w² with w>h^5 at cost O(X/h^5).
If p−1=du with d in the interval of (3), then gcd(d,u)≤h^5
has o(L) distinct prime factors by the factorial bound. Hence
either ω(d)≤0.77L or ω(u)≤0.77L for large X.

### Few prime factors in d

For fixed q,d the congruences p≡−1 modulo q and p≡1 modulo d
require gcd(q,d)≤2. The least common multiple is ≤qd≤X/Y^0.4,
so Brun–Titchmarsh gives

    #{p} ≪ X L³/(q d h).                                         (4)

Here the class is reduced and the bound m/φ(m)≪L for m≤3X
follows by Mertens through h and the trivial bound on the number
of prime factors above h.

For z=0.77 the elementary estimate in PairFlow gives
Σ_(m≤V) z^ω(m) ≪ V(log V)^(z−1). On dyadic intervals covering
the range of d we have log V≫h/L². Thus

    Σ_(d in range, ω(d)≤zL) 1/d
       ≪ (1+log U) z^(−zL) (h/L²)^(z−1)
       ≤ h^(0.01−1+z−z log z+o(1)).

Since 1−z+z log z>0.028, summing (4) over these d and
over q with Σ1/q=O(L) gives O(X/h^1.01).

### Few prime factors in u

Keep q,d fixed as above. Write g=gcd(q,d), Q=q/g.
The condition q|du+2 puts u in one class modulo Q, since
d/g is invertible when Q>1. We can write

    u=u₀+Qv,        p=d(u₀+Qv)+1.

The v interval has length comparable to N=Y/d, with
log N≫h/L². Take y=exp((log Y)/(1000 L)).
Let a be the squarefree product of odd primes l≤y dividing u
and not dividing qd. When ω(u)≤zL this a has at most zL
factors and is ≤Y^0.001. For each possible a restrict v to
the unique class modulo a giving a|u. The remaining interval
has length comparable to N/a and log(N/a)≫log Y.

Use the [two-residue upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
on this last variable, omitting primes dividing 2qda. For
all remaining primes through (N/a)^c forbid p≡0, and through
y additionally forbid u≡0. Here c is a fixed small sieve
constant and y≤(N/a)^c for large X. The two classes are
distinct since p=du+1. The count is

    ≪ (N/a) L^C / (log Y log y) + √(N/a)

for an absolute C. Indeed Mertens gives both denominator
factors, and the loss from omitted odd primes is bounded by
∏_(l|qda, l odd)(1−2/l)^(−1) ≪ L^C since qda≤X².
The errors summed over a are O(√N Y^0.001), negligible
compared with N/h³ since N≥Y^0.4. For the main terms use

    Σ_a 1/a ≤ Σ_(i≤zL) (L+O(1))^i/i!
             ≤ exp((z−z log z)L+o(L))

by Mertens and the factorial estimate. As log y≫h/L³ the
count for q,d is at most N h^(−2+z−z log z+o(1)).
Summing 1/d over the full interval costs O(1+log U), and
Σ_q 1/q=O(L). This again costs O(X/h^1.01), proving (3).

## From the gap to the number of distinct pairs

For any selected p passing (3), the half-order d divides p−1,
so (1) follows immediately. A simple q receives from just one
p, so discarding all p with such a recipient costs at most
X exp(−h/L²) in the band by (3). Thus every remaining q
is a vertex in the graph of Escape23. Fix q. When d<√Y/U, the possible
p at this pair divide b^d+1 and hence number at most

    log(b^d+1)/h ≪ (√Y/U)(1+log b/h).

When d>√Y U use the two congruences of (4) with integer
counting. At most 2Y/d+1≪√Y/U possibilities remain by
the lower bound on Y. Thus for any q failing (2), there are
O(Y/√U) selected p passing (3). Sum over q to obtain
O(XL/√U) exceptions. The cost together with (3), divided
by X and summed over the doubling bands above T, is
O(1/log log T).

The proof also permits arbitrary prescribed lists of pairs
per q of total weight less than the right side of (2).
It bounds the rows using a listed pair for even one q, with
the same reciprocal loss. It does not impose this bound on
the actual source levels. Large sets of direct sources,
very large source bases and longer simple runs remain possible.
