# Splitting a moving overlap into two contributions

The first result is a standalone elementary lemma. Its application
gives several disjoint lists of fixed Mersenne primes for an even
binary exponent. The proofs below are written arguments, without a
formal or numerical verification claim. They use no prime tables.

## A small Mersenne divisor of the odd quotient

Let p>1 be an integer congruent to 1 modulo four and e>1 odd. If

    L_e(p) = (p^e+1)/(p+1)

is a product of distinct Mersenne primes, then **one of them is
strictly smaller than p**.

Take any prime ℓ dividing e. The factor L_ℓ(p) divides L_e(p)
and exceeds one, so it suffices to treat the prime exponent.
Suppose all prime divisors of L_ℓ(p) exceed p. None divides p+1,
since they are odd. Thus for each such q=2^j−1 the order of p
modulo q is 2ℓ, and

    ℓ | 2^(j−1)−1.

Every j is an odd prime since q>p≥5. Write

    p−1 = u 2^(t+1),      ℓ−1 = w 2^h,      u,w odd,   t,h≥1.

Put L=L_ℓ(p). Using L−1=p(p^(ℓ−1)−1)/(p+1) gives

    (L−1)/2^(t+h) ≡ uw  (mod 2^t).                               (1)

Indeed in (p^(ℓ−1)−1)/2^(t+1+h) the linear term is uw.
The term of degree i≥2 has binary valuation at least
(i−1)(t+1)−ν₂(i)≥t by the binomial coefficient identity.
Also p and (p+1)/2 are both 1 modulo 2^t.

Consequently L is 1 modulo four and has an even number of
Mersenne factors. Expanding L=∏(1−2^j), distinctness and (1)
give minimum index k=t+h. From 2^k−1>p we get u<2^(h−1),
hence uw<(ℓ−1)/2. Since k is odd, ℓ divides one of
2^((k−1)/2)±1. Thus

    (ℓ−1)² ≤ 2^(k−1) = 2^(t−1) 2^h ≤ 2^(t−1)(ℓ−1).

In particular 2^t≥ℓ+1. For every other index j, the two order
conditions imply ℓ divides 2^(j−k)−1, so 2^(j−k)≥ℓ+1.
With D=⌈log₂(ℓ+1)⌉ the same product expansion gives

    (L−1)/2^k ≡ −1  (mod 2^D).

This contradicts (1) since D≤t and 0<uw+1<2^D. Equality q=p
was excluded already by their different residues modulo four.
This proves the lemma. Its use of the least index and the order
condition follows [UnitExponent](UnitExponent.md).

## The group count

Let n be unitary perfect, a=ν₂(n) even, Y=2^a+1, and m the odd
part of a. Use V,H and full prime powers X_p as in
[Gims53](Gims53.md). On a sequence with a tending to infinity
and VH bounded, write

    a=b c,      b even tending to infinity,      c odd.

By [ManySeed2](ManySeed2.md), bounded VH implies bounded τ(m).
Pass to subsequences throughout, in particular fixing the number
and multiplicities of the primes of c. There are disjoint groups
of simple nonseed leaves, each containing infinitely many fixed
ordinary leaves, in the following quantities.

* If c is squarefree there are **ω(c)+1 groups**.
* For arbitrary c there are **at least τ(c)−Ω(c) groups** by
  a separate construction below. Here Ω counts with multiplicity.

The counts are alternatives. For instance if a/rad(m) tends to
infinity we can take c=rad(m) in the first assertion. Otherwise
on a subsequence where a/rad(m) is bounded, retain also the
largest prime of m in b and take c=rad(m) divided by that prime.
This prime tends to infinity by bounded τ(m), giving ω(m) groups.
In particular for 4 dividing a the first assertion applies even
when factors shared by the groups tend to infinity.

## The nested quotients for squarefree c

Order the primes p_1<...<p_k of c. Put b_0=a and b_i=b_(i−1)/p_i,
so b_k=b. Take the raw factors and their leading binary exponents

    F_0=2^b+1,                          N_0=b,
    F_i=(2^(b_(i−1))+1)/(2^(b_i)+1),   N_i=(p_i−1)b_i     (i≥1),

where f_i=F_i/2^(N_i) denotes the normalisation.
Thus f_0=1+2^(−b), and with x=2^(−b_i),

    f_i=(1+x^(p_i))/(1+x)     for i≥1.

A prime common to F_i and the product 2^(b_i)+1 of the remaining
factors must be p_i, by reducing the alternating quotient modulo
2^b_i+1. If this happens, the order of two modulo p_i is 2d
with d dividing b_i and d<p_i. Thus d divides b, since all the
remaining factors of c exceed p_i. Also b/d is odd. Hence p_i
divides F_0. Lifting gives exactly one copy in F_i. No other
quotient contains p_i, by the same overlap test at its own step
or the earlier step. Thus every overlap is between a quotient
and the base.

Stabilise which overlaps occur and which of their primes are
fixed or tend to infinity. For a fixed overlap p_i remove its
copy from F_i, recording P_i=p_i, and give the copy to the base.
Use P_i=1 otherwise, including P_0=1. Write E=∏ P_i, bounded
along the subsequence.

For a moving overlap p=p_i the full exponent e=ν_p(n) equals
ν_p(Y)≥2 eventually, since V is bounded. It is odd eventually.
Indeed at an even exponent every odd prime divisor q of X_p+1
is 1 modulo four. Any attached simple nonseed q then has
h(q)=(q+1)/2 bounded by H, and their product is bounded since
they are distinct. The remainder of (X_p+1)/2 after removing
all such leaves is bounded by VH² by the payment argument
below. This contradicts p tending to infinity.

Assign one virtual root of size p to F_i and the residual part
of size p^(e−1) to F_0. The exact contributions are

    part            odd output        binary cost     abundance
    quotient        (p+1)/2                1           1+1/p
    base            L_e(p)                 0           (1+p^(−e))/(1+p^(−1)).

Their products for size, odd output and abundance and their
summed binary cost agree with the original root. In particular
the residual abundance tends to one from below. Every other
seed has its usual full root, assigned wholly to its group.

## Accounting and passage to the limit

At every part attach the simple odd nonseed primes q dividing
its odd output. Their supplier is unique by unitary perfection,
even after splitting an output into factors. At a part write u
for its odd output divided by the product of its leaves. Write
q+1=2^j D_q with D_q odd. In each group put

    J = (product of part sizes)/(F/P),
    U = ∏ u · ∏ D_q,
    t = sum of part binary costs + sum of leaf indices j − N.

Here F,P,N refer to that group. The J are odd integers supported
on actual unsplit roots, each with strictly fewer copies than
in its full block. Indeed a moving overlap uses exactly its
original valuations on the two sides. With A the product of
the indicated abundances and 1+1/q for all leaves, we have

    A f = 2^t P U/J,      ∏ J=VE,      ∏ U≤VH².                    (2)

The products over J and U are across groups. For the last bound,
the unused odd outputs go to V or to repeated nonseeds. For
each repeated nonseed X, X≤h(X)² by the proof of (3) in
[Gims53](Gims53.md). Leaf outputs D_q use the separate simple
nonseed part of H. This argument also applies before splitting.

The finitely many virtual contributions tend to one. All other
abundances are at least one with product at most two, so we can
fix the bounded integers P,U,J,t in each group on a subsequence.
Diagonalise the roles of fixed leaves and fixed full roots.
The latter have stabilised leaf lists. There are boundedly many
exceptional leaves (D_q>1) and childless full roots since each
costs a factor at least three in U. Ordinary leaves are Mersenne
primes with distinct indices and uniformly vanishing reciprocal
tail. Full roots with a leaf above a cutoff can be charged to
one such leaf each, and those whose nonempty leaf lists are
below the cutoff are bounded in number for each cutoff. This
gives a uniformly vanishing reciprocal tail for the full roots
too. Thus the product of the fixed abundances is exactly
2^t P U/J. In particular its value is between one and two.

Suppose one group has only finitely many fixed ordinary leaves.
All its fixed vertices then form a finite list. Remove them in
a sufficiently late solution. The remaining abundance times f
is exactly one. As in [Split54](Split54.md), the updated U is

    U' = ∏_{kept parts} u · ∏_{kept leaves} D_q
         · ∏_{removed full roots} X_p
         · ∏_{removed leaves of kept parts} q.

Indeed no virtual part was removed and every leaf of a removed
root was removed. Oddness gives PU'=J. A removed full root has
too many copies of its base for J. If only leaves were removed
their primes are absent from J. Hence nothing was removed.

Now Af=1. Since the virtual contributions tend to one and f
tends to one, every actual root and leaf tends to infinity in
size, uniformly within the group. A fixed prime dividing J would
be a full root base with bounded exponent. In fact for a fixed
odd seed r of order 2d, lifting gives ν_r(Y)=ν_r(2^d+1)+ν_r(a/d),
bounded by bounded τ(m), and V is bounded too. Thus J=1,
forcing P=U=1.

For the base group, every residual output L_e(p) is therefore
a product of distinct Mersenne primes. By the lemma it has a
leaf q<p, different for every residual part. Its abundance
1+1/q more than cancels the factor (1+p^(−e))/(1+p^(−1)).
Consequently A≥1, impossible since f_0>1.

For a quotient all parts have positive abundance increment,
including any virtual p. Each has a leaf since U=1 and its odd
output exceeds one. All leaves are ordinary. We would have

    A=(1+x)/(1+x^(p_i))≤1+x,       x=2^(−b_i).

Every index j exceeds b_i because otherwise its leaf alone
contributes at least x/(1−x) to A−1. Pair every part to a
distinct leaf q. Its size is at least 2q−1. The sum of 2^(−j)
over odd prime indices above b_i is at most (2/3−1/32)x,
since among b_i+1,b_i+3,b_i+5 one is composite for large b_i.
Thus ln A≤(3/2+o(1))(2/3−1/32)x, contradicting ln A∼x.
This finishes the first assertion.

In the limiting lists the virtual parts have disappeared.
Consequently prefix spacing as in [FourCost54](FourCost54.md)
uses the same P,U,J of (2) and only the fixed full roots.
The charge for any small recipient must still be checked for
the actual seed set. In particular five is not a seed when
four divides a.

## An alternative count by merging all overlaps

For arbitrary odd c take the T=τ(c) raw factors indexed by d|c

    F_d=Φ_(2d)(2^b),        N_d=bφ(d).

Use the first-index allocation of [ManySeed2](ManySeed2.md).
For clarity, the first index of a seed p is d=ord_p(2^b)/2.
For r dividing c, p divides 2^(br)+1 exactly when d divides r,
and then its valuation is the first valuation plus ν_p(r/d).
Factoring over divisors shows that p occurs in F_d and once
more in each F_(d p^j) with j≥1 and d p^j dividing c. Hence
merging every pair of indices sharing a prime costs at most
Σ_{p|c} ν_p(c)=Ω(c) merges. Each component now has coprime
support relative to the others.

Use the product F of each component and the sum N of its N_d.
By Möbius inversion each individual normalisation equals

    ∏_{r|d} (1+2^(−br))^μ(d/r).

Thus f=F/2^N tends uniformly to one by bounded T. These groups
use full roots only, P=1 and ∏ J=V. The limit and deletion
argument of (2) still applies, and initial equality again
forces J=U=1. A merged component contains a repeated seed since
some prime is shared between two raw factors. Its full odd
output would be a product of distinct Mersenne primes, impossible
by [UnitExponent](UnitExponent.md) since seeds are 1 modulo four.

For a singleton put g=bd/rad(d), x=2^(−g). The displayed product
has leading term (1+x)^μ(rad(d)) times 1+O(x³), as all other
contributing exponents are odd multiples of g at least 3g.
If f>1 equality is impossible. Otherwise A=1+x+O(x³), and the
same odd-index estimate as above with b_i replaced by g excludes
equality. Thus all the asserted groups have infinitely many fixed
ordinary leaves. This method does not give a separate group for
every lost copy of a repeated prime.
