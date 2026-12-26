# A lower bound for the size of n from the binary paths

Let n be unitary perfect, a=ν₂(n) and L=log₂ n. Use the canonical
paths in [FourPureGap](FourPureGap.md), with steps X′=2^u X−1.
A **whole binary top** is a full odd prime power supplied entirely
by 2^a+1. List these powers in decreasing order P₁,...,P_k, and set

    D=(2^a+1)/∏ Pᵢ,     Hᵢ=log₂ Pᵢ,     Cᵢ=oddpart(headᵢ+1),
    B=4+log₂ D+max log₂ Cᵢ.

An empty maximum is zero. Only the binary payment into shared
primes is counted in D. Neither the number of other paths nor
their lengths, bases or exponents are restricted.

**Elementary inequality.** For k≥1 and Fibonacci numbers F₁=F₂=1,

    L/B ≤ (64 k² L/a)^(F_{2k+1}).                                 (1)

For k=0 we have B>a. Thus for bounded k and L=O(a), either the
binary row sends a positive proportion of its bits to shared primes
or one of its whole paths sends a positive proportion of a bits
out of its head. This also applies if there are arbitrarily many
paths elsewhere.

**Fixed prime support.** Suppose all odd head outputs in the entire
number are supported on a fixed finite set S of odd primes.
Then for bounded k≥1 and sufficiently large a,

    L/a ≫_{S,k} (log a / log log a)^(1/F_{2k+1}).                    (2)

In particular L/a tends to infinity for bounded k. With no bound
on k, if L=O(a) then

    k ≥ (1/(2 log φ) − o(1)) log log log a,     φ=(1+√5)/2,         (3)

with all logs binary. The estimate uses classical logarithmic forms.
It concerns the size of n, and does not prove finiteness.

## A positive carry at every cut

Write Pᵢ=2^s Cᵢ−Vᵢ by including the first step from the formal
anchor Cᵢ. Thus 0<Vᵢ<2^s and the one-bits of Vᵢ are at cumulative
reverse costs, one per actual vertex including the top at zero.
Choose j≤k with Hⱼ>4B and put N=⌊Hⱼ/2⌋. For i≤j we have s>N
since Hᵢ<s+log Cᵢ. Put Wᵢ=Vᵢ mod 2^N and let mᵢ be its digit sum.
Each marked vertex is at least Pᵢ/2^N, of log size at least Hᵢ/2.
Consequently mᵢ≤2L/Hᵢ. Also each Wᵢ has a second mark at 1 or 2.
Indeed a prime dividing the binary successor cannot be 7 modulo 8,
as 2 would have odd order there. Thus Pᵢ cannot be 7 modulo 8,
and ν₂(Pᵢ+1)≤2. The first step cannot terminate at the anchor
since s>N.

Put E=D∏_{i>j}Pᵢ. Since N≤a we have

    E ∏_{i≤j} Wᵢ − (−1)^j ≡ 0 mod 2^N.

Expand the product as a sum of M=∏mᵢ powers of two weighted by E.
Combine the unique constant term with the correction, obtaining
E−1 or E+1. All terms are nonnegative, and at least one nonconstant
term starts at 1 or 2. On expanding coefficients in binary we have
at most (2+log E)M individual bits. A bit at position ≤2+log E
must carry to position at least N, since the total is divisible by
2^N. Each carry reduces the bit count by one. Hence

    N ≤ 2(2+log E) M.

This is the positive carry principle of [DefectCarry](DefectCarry.md)
applied separately at every height cut. No factorisation of E is needed.

## Combining all the cuts

Set H_{k+1}=B, Rᵢ=L/Hᵢ. If B≥a/2 then (1) is immediate.
Otherwise H₁≥a/(2k), so R₁≤2kL/a. Stop at the first index with
Hᵢ≤4B, using k+1 if necessary. At any earlier j,

    Hⱼ ≤ 6(B+k H_{j+1}) ∏_{i≤j} (2Rᵢ).

If H_{j+1}<B replace it by B and stop there. With this convention
R_{j+1}≤12 k Rⱼ ∏_{i≤j}(2Rᵢ). Thus Zᵢ=32k Rᵢ satisfies
Z_{j+1}≤Zⱼ ∏_{i≤j} Zᵢ. Starting at exponent one, the successive
exponents of Z₁ are 1,2,5,13,..., namely F_{2j−1} at index j.
At the stopping index Zᵢ≥L/B. This proves (1).

## Why a fixed odd support is expensive

Any prime receiving from several sources is a top base and must
receive from some head. Thus every prime in D belongs to S.
For r in S let X=r^e be its full power when present and H=log X.
The r-part of any head payment divides X, as does its binary payment.
Hence B≤4+2∑_{r in S} H. We prove uniformly for growing H that

    L ≫_S H log H / log log H.                                    (4)

Follow the path backwards from X, even if X is internal. Include
the step from the head to its formal anchor C, supported on S.
At total reverse cost s we have X+V=2^s C, 0<V<2^s.
By the real logarithmic forms bound of Matveev,
log C=O_S(log(3H)). Indeed 0<1−X/(2^s C)<1/C, the ratio uses
only 2 and S and every exponent has magnitude O(H+1). Here s≤H+1
since the first actual row is at least three, and subsequent steps
at least double the excess over one. Thus s≥H−O_S(log(3H)).

At cumulative cost d<s the next cost position d′ satisfies
2^d′ | X+v, where v is the sum of the marks through d and
1≤v<2^(d+1). By Yu's valuation bound applied to r^(2e)/v²−1
while d≤H/2, where v<X for large H,

    d′ ≪_S (1+d) log(3H).

Both logarithmic forms estimates are as in
[AllRuns](AllRuns.md#how-to-replace-abc), using
[Bugeaud, Theorems A and G](https://www.birs.ca/workshops/2012/12ss131/files/bugeaud_LFL.pdf#page=6)
with a fixed number of inputs. Starting at d=0 takes at least
(1−o(1)) log H/log log H steps to pass H/2. Each starting vertex
has log height at least H/2, proving (4).

If B≥√a then some H≫_S B, so L/B ≫_S log a/log log a.
For B<√a this holds already from L≥a. Together with (1) this
gives (2). For k=0 the same argument gives L/a ≫_S log a/log log a.
Under L=O(a), (1) therefore requires F_{2k+1} log(64 k² L/a)
at least (1−o(1)) log log a, giving (3) by F_j≤φ^j.


## Varying primes and a cut that cancels all internal payments

Let R be the set of top bases paid by at least one head, r=|R|.
These are precisely the other tops, so k+r is the number of paths.
Let U=max({1}∪{log p : p∈R}). No fixed-support assumption is needed.
Write s_p for the full cost of the path ending in X_p, including
the step from its formal anchor. Set T=∑_{p∈R}s_p.

**Conclusion.** With absolute constants,

    B ≤ 4+T,    T log(1+T/r) ≪ L log(2+U log(3L))                  (5)

when r>0. For r=0 we have B=4. In particular for any fixed bound
on the number of paths and on L/a there is δ>0 such that, for
all sufficiently large a, some head successor has a prime divisor

    p ≥ 2^(a^δ).

One can take p to be the base of a path in R of greatest cost.
This assertion allows arbitrary directions of payment among the
heads, including cycles. The prime need not have several suppliers.

Indeed the exact odd ledger gives

    ∏_{p∈R} X_p = D ∏_{all paths i} Cᵢ.

All internal payments have been cancelled. Since X_p<2^s_p C_p,
where C_p belongs to the path ending at X_p, cancellation gives
log D+∑_{whole binary paths i} log Cᵢ ≤ T. This proves the
first inequality, including empty sets.

Write L_p for the sum of log heights on the path ending at X_p.
For any p∈R, write H=log X_p, e=ν_p(n), s=s_p. As before H≥s−1.
For large s, take all reverse positions d≤s/2 before the formal
anchor. The same application of Yu to p^(2e)−v² has absolute
constant and gives

    1+d′ ≤ K (1+d) (log p) log(3L)

for absolute K, since e≤L and v<2^(d+1)<X_p. Thus the number of
actual vertices before passing s/2 is at least
log(1+s/2)/log(K (log p) log(3L)). Each has log height ≥s/2−1.
Enlarging the absolute constant for bounded s gives

    s log(1+s) ≪ L_p log(2+(log p) log(3L)).

Sum over disjoint paths and use convexity of x log(1+x) to
obtain (5). Under the two fixed bounds, (1) or k=0 forces B≫a,
so T≫a. A greatest cost s among R is then ≫a. The last displayed
inequality forces log(2+(log p) log(3L))≫log a, as claimed.

More generally if L=O(a), k is bounded and U=a^o(1), then
r≥a^(1−o(1)) by (5). Thus even with unboundedly many paths,
subpolynomial bit lengths of head recipients force almost linearly
many such recipients in this regime.

