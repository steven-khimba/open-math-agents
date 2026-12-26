# A single infinite path of free heads has irrational abundance

Assume the [rational abc input](ArtinForest.md#inputs-and-provenance)
for every fixed positive error. The argument below needs no Artin
density input. Write all logarithms to base two.

Let p_i be a strictly increasing sequence of odd primes, with
integers e_i≥2 and k_i≥1 satisfying

    p_i^{e_i}−1 = 2^{k_i}(p_{i+1}−1).                              (1)

Suppose p_i≡1 modulo three for all sufficiently large i. Then

    ∏_{i≥1} (2^{k_i} p_{i+1}/p_i^{e_i})                           (2)

converges and is irrational. In fact the primality of the p_i is
only used in the coprimality check for abc below.

In the notation of [Gaps32](Gaps32.md), this gives **finiteness
for u≤1**. More generally, an unbounded family with bounded u must
have at least two infinite paths contributing to a limiting product
after passage to a subsequence. The argument does not prove that a
product of two or more such limits is irrational.

## Growth and the necessary rational approximation

Write L_i=log p_i, S_i=Σ_{j≤i} k_j. Locally omit the index, and
use primes on symbols for the next index, so q=p' and k'=k_{i+1}.
From (1), lifting at two and the oddness of q give

    2^{k+1} | p^e−1,     2^{k+1} ≤ e(p+1),
    L'=eL−k+δ,    0<δ=log(1+(2^k−1)/p^e)=o(1).

In particular L''≥1.35 L eventually, uniformly in the exponents.
Indeed if either e or e' is at least three, its step has growth
at least (2−o(1)) times its starting logarithm, and the other
is increasing. For two squares we need only treat k>0.6L.
For k≥2 write

    T=2^{k−1},    p=|2Tu−1|,    q=1+2Tu²−2u                        (3)

with a signed nonzero integer u. This is possible since 2^k
divides one of p±1. Then u≠1 since q>p. As log|u|=L−k+o(1),
both u and u−1 have absolute value smaller than T. Thus the
two-orders of q−1 and q+1 are at most L−k+O(1). Since 2^{k'}
divides one of them, L''≥2L'−(L−k)−O(1)≥(2−o(1))L.

Each factor of (2) is 1+(2^k−1)/p^e and lies strictly between
one and q/(q−1). Two-step growth gives a tail after i of
1+O(1/p_{i+2}), with an absolute constant once the primes are
sufficiently large. This bound also applies to finite segments.
The partial product through i is exactly

    2^{S_i} p_{i+1} / (p₁ ∏_{j≤i} p_j^{e_j−1}).

Suppose the limit is rational. The difference from this smaller
rational is at least a fixed positive constant divided by its
displayed denominator. That denominator has logarithm at most
L_{i+1}+S_i by the recurrence. Hence L_{i+2}≤L_{i+1}+S_i+O(1),
or, shifting indices,

    S_i ≥ (e_i−1)L_i−O(1).                                         (4)

Also S_{i−1}=O(L_i), since k_j=O(L_{j+1}) by lifting and the
two-step growth bounds the sum. As k_i≤L_i+log e_i+O(1),
(4) bounds all e_i by a constant on this path.

Put B_i=S_i−L_i, bounded below by (4). Its increments satisfy

    Δ_i=B_{i+1}−B_i=k+k'−(e−1)L−δ.                                 (5)

We show that every positive increment of size comparable to L
is immediately more than cancelled. A sequence with all increments
negligible at their own scales will then be impossible as well.

## The abc estimate

Since the exponents are now bounded, k' is at most the larger of
the two-orders of q±1 plus O(1), by lifting. If from q−1, then
k+k'≤L+O(1) by (1). In the other case we claim

    k' ≤ L+o(L).                                                    (6)

Indeed apply abc to

    (2^k(q+1)) + (1−2^{k+1}) = p^e.

If p does not divide 2^{k+1}−1, the three terms are coprime. The
log radical is at most L+k+L'−ν₂(q+1)+O(1), using the odd part
of q+1. The left side of the logarithmic abc bound is at least
eL, and the error is o(L) since e is bounded. This proves (6).

In the remaining case d=(2^{k+1}−1)/p is bounded, k tends to
infinity and p≡±1 modulo 2^{k−O(1)} by lifting. Consequently
d≡±1 modulo the same power and d=1 eventually. Now p=2^{k+1}−1,
so e is even by (1), and q+1=p(p^{e−1}+1)/2^k has two-order one.
This also gives the required bound.

For e≥4, (5) now gives Δ_i≤−L+o(L). For e=3 it gives
Δ_i≤o(L), with approach to zero after division by L requiring
k/L→1 and k'/L→1. But then p=1+2^k w by oddness of e, with
log w=o(L), and q+1≡3w+2 modulo 2^k. Its two-order is o(L).
The q−1 case was already excluded. Thus Δ_i/L is bounded
strictly below zero on the steps with e≥3, if infinitely many.

## A positive increment forces an exact polynomial

Fix η>0 and consider any infinite subsequence with Δ_i≥ηL.
We have e=2 eventually. By (6), k≥(η−o(1))L, and k' comes
from q+1. In (3) we therefore have

    u ≡ 1+Tu²  mod 2^{k'−O(1)},       log|u|≤k'−ηL+o(1).

The notation for this congruence means that a fixed nonnegative
integer can be subtracted from k' in the modulus exponent.

Let C_j=binom(2j,j)/(j+1) be the Catalan numbers. The power
series C(X)=Σ C_j X^j satisfies C=1+XC² by the binomial
expansion of (1−√(1−4X))/(2X). The congruence has a unique
solution at each precision, since subtracting two equations
gives a unit times the difference. Thus u agrees with C(T)
at the stated precision.

After taking a subsequence let log|u|/(k−1) tend to a finite
number ρ≥0. Set m=⌊ρ⌋. Then

    u = Σ_{j=0}^m C_j T^j                                           (7)

exactly for all sufficiently late indices. Indeed the difference
is divisible by 2 to the minimum of (m+1)(k−1) and k'−O(1).
Both exceed log|u| by a positive multiple of k, while the
logarithm of the truncated sum is at most log|u|+o(k).
This proves (7) even for a signed u.

Here m=0 is impossible since u≠1, and m=1 would give
p=2T(1+T)−1 equal to zero or minus one modulo three.
Thus m≥2. It follows that

    L=(m+1)k+O(1),    L'=(2m+1)k+O(1),
    t=ν₂(q+1)=1+(m+1)(k−1)+ν₂(C_{m+1}).

The last identity follows because 1+Tu²−u has first nonzero
term C_{m+1}T^{m+1}. Moreover (q+1)/2^t approaches the odd
part of C_{m+1} in the two-adic integers. This odd part exceeds
one. Indeed ν₂(C_j) is the binary digit sum of j+1 minus one
by summing the factorial valuations, so 2^{ν₂(C_j)}≤(j+1)/2.
For j≥3 the Catalan recurrence gives C_j≥2^{j−1}>(j+1)/2.

If e'≥3, the negative increment at i+1 can be estimated directly
using k'≤t+O(1)=L+O(1) and k''≤L'+O(1). In this case

    Δ_i+Δ_{i+1} ≤ k+L−L'+o(L) = −(m−1)k+o(L).

If e'=2, then k'≤t. For k'<t, lifting gives
ν₂(p_{i+2}−1)=t+1−k'≥2, hence k''≤t−k'+O(1).
For k'=t write v=(q+1)/2^t. Then
p_{i+2}=1+2^t v²−2v. Both v and v−1 have bounded two-orders
by the odd part calculation. Thus k''=O(1) here too.
In either square case k'+k''≤t+O(1), giving the same bound
on Δ_i+Δ_{i+1} by (5) and Δ_i≤k+O(1).

In particular for each fixed η>0, eventually every Δ_i≥ηL_i
satisfies Δ_i+Δ_{i+1}≤−L_i/4. Otherwise an infinite sequence
of exceptions would admit the preceding subsequence, for which
(m−1)/(m+1)≥1/3.

## From paired losses to equality at every step

For any small fixed η, start sufficiently far along the sequence.
Group each increment ≥ηL_i with its successor. The successor
is negative, so no pairs overlap. All remaining increments are
less than ηL_i. At every group start j we obtain

    B_j ≤ O_η(1) + C η L_j

with an absolute C by the geometric two-step growth. Choose
Cη<1/4. A late pair would leave B_{j+2} unboundedly negative,
contrary to (4). Hence only finitely many pairs occur. This
works for arbitrarily small η, so B_j=o(L_j) by the same
estimate and the fixed lower bound. Since L_{j+1}=O(L_j),
we get Δ_j=o(L_j). In particular all sufficiently late
exponents equal two.

Write z_i=k_i/L_i. Then

    z_{i+1}=(1−z_i)/(2−z_i)+o(1),     0≤z_i≤1+o(1).

After one step the values lie in [0,1/2+o(1)], on which the
map is eventually a strict contraction with a common constant
less than one. Hence z_i tends to (3−√5)/2. With φ=(1+√5)/2
we conclude that

    k'/k→φ,       k''/k→φ²,       log|u|/k→φ.                        (8)

## The equality scale is impossible

Keep T from (3) and put U=2^{k'−1}. Write
q=2U v+σ with σ=±1, possible by e'=2. Then

    p_{i+2}=1+2U v²+2σv.

Since e''=2, this prime is ±1 modulo 2^{k''}. As k''>k'
eventually, this forces v≡0 or −σ modulo U.

If σ=1 then u=Ut for a signed integer t, since
U divides u(Tu−1). Here log|t|=o(k) by (8), and
v=TU t²−t. The congruence on v forces t=1 as t≠0.
Then v=TU−1 and p_{i+2}+1=2U(T+v²) has two-order exactly
k', while p_{i+2}−1 has two-order one. This contradicts k''>k'.

If σ=−1 the same Catalan congruence as above gives
u=1+T+tU because T² is divisible by U. Here t≠0 and
log|t|=o(k), again by (8). Expanding gives

    v=(2T²+T³)/U + (2T(1+T)−1)t + TU t².

The first term has two-order d=2k−k'. By (8) both d and
k−1−d tend to infinity proportionally to k. Reducing modulo
2^d gives v≡−t, so v≡0 or 1 modulo U forces t=−1.
But then v−1 has two-order exactly d<k'−1, a contradiction.
This completes the proof of irrationality.

## What this proves for bounded u

Use the maximal odd chains and ordering lemma of
[Gaps32](Gaps32.md), following the chain decomposition credited
there. Join each chain with head 2p−1 for p an odd prime to
the chain ending at p^e. The target exists by the telescoped
odd identity, and e≥2 by maximality. There is at most one edge
in each direction at a vertex (one incoming and one outgoing).
Thus the components are paths and cycles. Each edge starting
at a head above 200 goes to a strictly larger head. Consequently
all cycles, and the possible path terminating at head 3, have
bounded heads. For each fixed head x there are only finitely
many possible chains since the term at index ord_r(2), for
r the base prime of x, would be divisible by r again.

All remaining paths terminate at one of the u heads with
(x+1)/2 composite. Along a path write its nonterminal heads
as 2p_i−1. If two successive heads have this form, the second
chain ends at p_i^{e_i} and has k_i terms, giving (1) and
exactly the factor in (2) for that second chain. Above the
fixed cutoff the p_i increase. At most one of the heads can
be a power of three and at most one p_i can equal three.
Hence any infinite fixed path satisfies the residue hypothesis.

To see the compactness implication, take an unbounded sequence
of solutions with bounded u and pass to a subsequence tending
to infinity. The binary exponents tend to infinity. Indeed a
bounded binary exponent bounds the number of odd rows by
the binary valuation identity. With bounded row count,
successive abundance gaps bound the increasing full blocks,
since a fixed prefix has product strictly below two and a
bounded number of factors tending to one cannot fill the gap.

Pass to fixed counts of the paths and fixed bounded components.
Order the paths by their first heads. Diagonally at each position
on each path, pass to termination, a fixed chain, or a head
tending to infinity. A path suffix starting at a head x above
the cutoff has abundance 1+O(1/x), uniformly in its length.
Indeed each chain at head y costs less than (y+1)/(y−1).
For the nonterminal heads sum the reciprocals using the
two-step growth above. The final head is at least x and
costs only one further factor. This proves both vanishing
of moving suffixes and convergence to the stated product
on infinite fixed paths.

The binary ratio tends to one. Thus two is a finite rational
factor times at most u infinite products (2), absorbing the
first chain and any bounded initial exceptions into the rational
factor. With no infinite product, the finite fixed odd blocks
alone would have abundance two, impossible since the binary
factor still exceeds one in every actual solution. With exactly
one infinite product, the irrationality result gives a contradiction.
This proves the claim for u≤1. For several infinite paths the
denominator in the rational approximation includes all of them,
so (4) has not been established separately for any one path.

This is a written conditional argument, without formal verification.

## Arithmetic replay

The following Python checks passed on 1,421 exact truncations
and 9,464 instances of the last two congruence calculations.
They use formal integers without requiring prime specialisations.
They do not test abc or the limiting argument.

```python
from math import comb

def v(n):
    assert n
    return (n & -n).bit_length() - 1

for m in range(2, 31):
    C = [comb(2*j, j)//(j+1) for j in range(m+2)]
    for k in range(16, 65):
        T = 1 << (k-1)
        u = sum(c*T**j for j, c in enumerate(C[:-1]))
        p = 2*T*u-1
        q = 2*T*u*u-2*u+1
        assert p*p-1 == 2*T*(q-1)
        b = v(C[-1])
        t = (m+1)*(k-1)+1+b
        assert v(q+1) == t
        assert C[-1] >> b > 1
        for kp in [t-1, t]:
            z = 1+((q*q-1) >> kp)
            if kp < t:
                assert v(z-1) == t+1-kp
            else:
                assert v(z+1) == 1+v((C[-1] >> b)-1)

for k in range(10, 101):
    for kp in range(k+2, 2*k-1):
        T = 1 << (k-1)
        U = 1 << (kp-1)
        for s in (1, -1):
            u = U if s == 1 else 1+T-U
            q = 2*T*u*u-2*u+1
            z = 1+((q*q-1) >> kp)
            assert v(z+1) == (kp if s == 1 else 1+2*k-kp)
```
