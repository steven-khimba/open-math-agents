# Two incomparable powers in many separate cyclotomic factors

This extends [LargeFork](LargeFork.md). It counts separate pairs,
allows more than one supplier at a retained vertex, and gives a
trade-off even when the unused payments are arbitrarily large.
The method uses Matveev's theorem. Logs are binary except for ln.

Let n be unitary perfect, X_q the full power of q in n, a=ν₂(n)
and H=log a. A payment from v to odd q is the full q-part of
X_v+1, when greater than one. Select at most one incoming payment
per odd q, with no restriction on the choice. Start at 2 and
follow all selected arrows. This gives a forest after removing 2,
since no cycle can be reached with a unique selected parent. Let

    Q = product of all unselected odd payments from 2 or reached rows.

For example, leaving every multiply supplied prime unselected and
selecting the sole payment everywhere else gives the transfer D of
[LongStem](LongStem.md). Leaving all repeated primes unselected
instead gives the traditional transfer to repeated bases. Choosing
a largest payment at each odd prime gives Q at most the product
of all other inputs across the entire graph, even if some components
are unreachable.

For **any** a=bc with c odd, use the factors indexed by d|c,

    F_d=Φ_(2d)(2^b),   N_d=bφ(d),   g_d=bd/rad(d),   rad(1)=1.

Give each reached root r the index ord_r(2^b)/2 and pass that
index to its descendants. Distinct indices give disjoint trees.
Fix Z≥3 and z=log Z. Call an index deficient if it has no two
incomparable reached powers above Z. This includes empty indices.
Let M(Z) count Mersenne primes up to Z.

**Bound.** For sufficiently large a,

    2 Σ_{deficient d} (log g_d − z − 7 log H)_+
       ≤ 3 log(cQ) + z (M(Z)+Ω(Q)) + (2/H) log(2cQ).             (1)

Here Ω counts prime factors with multiplicity and x_+=max(x,0).
In particular, if a sequence satisfies

    c=a^o(1),    Q=a^o(1),    Ω(Q)=o(√(H/log H)),

then for every fixed 0<κ<√(ln 2), there are at least

    2 τ(c) pairwise incomparable powers above 2^(κ √(H log H)).     (2)

Indeed log g_d≥log b=(1−o(1))H. The prime number theorem gives
M(Z)≤(1+o(1)) z/ln z by primality of Mersenne indices. The right
side of (1) is at most (2κ²/ln 2+o(1))H, less than the cost of
even one deficient index. The conclusion counts powers, and counts
simple primes if every repeated base is left unselected.

**A growing number of branches.** If c tends to infinity with
c=a^o(1), then (2) forces an unbounded number of incomparable
powers. For instance c an odd prime gives four powers even if
the prime is fixed, under the other assumptions in (2). The same
counting argument permits larger Q. If b≥a^η for fixed η>0,
Q≤a^K for fixed K and z=o(H), (1) allows only O_(η,K)(1+z)
deficient indices, since Ω(Q)≤K H and M(Z)=O(1+z). All remaining
indices give disjoint pairs. These implications do not assert
that the parameter ranges are realised. In particular the
[subsequent factorial estimate](FactorialTransfer.md) rules out
polynomial Q when a is a growing power of a fixed odd prime.

## 1. The cost of the deficient indices

Write V for the reached odd vertices, M_q for their selected inputs
and J=∏_{q in V} X_q/M_q. Let t_v=ν₂(X_v+1). Cancellation gives

    (1+2^(−a)) ∏_{v in V} (1+1/X_v) = 2^(Σ t_v−a) Q/J.

Since Σ t_v≤a+1, J<2Q. This accounts even for inputs arriving
from components outside the forest.

Write Y=2^a+1. As in [LayerDensity](LayerDensity.md), if a prime
r|Y has index d, the allocated part of Y at r in F_d is its
entire r-part except for one copy in each F_(d r^j) with j≥1 and
d r^j|c. Indeed r divides 2^(bi)+1 exactly at multiples of d among
i|c, and lifting gives the extra valuation ν_r(i/d). The product
of all these later copies divides c. We call them later copies
even if their seed payment was not selected.

In a deficient index retain the path from 2 ending at the last
vertex above Z, including all its ancestors even if some are small.
If no such vertex exists, take the empty path. A boundary vertex
is any first off-path vertex of this index, including off-path
roots. Its entire subtree is at most Z by deficiency. Across all
these indices the boundary subtrees are disjoint. Choose one
terminal descendant of each. Each terminal either contributes an
unselected factor to Q or is a Mersenne prime. Indeed an even
exponent gives successor 2 modulo 8, and an odd exponent greater
than one gives an odd cofactor on dividing by the base plus one.
There are therefore at most M(Z)+Ω(Q) boundary vertices.

On a nonempty path abbreviate F=F_d, N=N_d, g=g_d. Write X_i
for the successive odd full powers, t_i for their binary costs,
and P_i for the selected inputs, **except** at the first vertex,
where we take just its base's part in F. Then

    F=C₁ P₁,      X_i=I_i P_i,     X_i+1=2^t_i O_i P_(i+1),
    P_(l+1)=1,    T_d=C₁ ∏ O_i,    U_d=∏ I_i.

All factors other than powers of two are odd. Each I_i is a power
of the base of X_i, allowing 1. For the empty path put T_d=F_d
and U_d=1. Write T_d=L_d B_d where B_d is the product of boundary
inputs, again using just the part in F_d for a boundary root.
The remaining L_d counts unselected outputs and later copies only.
A later copy of an unselected payment is counted just once in L_d.
Thus, over deficient indices,

    ∏ L_d divides cQ,      Σ log B_d ≤ z (M(Z)+Ω(Q)),
    ∏ U_d divides cJ,      ∏ U_d < 2cQ.                           (3)

The last line adjusts the first input in each path by its later
copies. The use of c in both lines is intentional.

## 2. A path with small extra input

We prove the following local claim for a deficient index with

    g≥H^7,     T=T_d≤a²,     U=U_d≤2^(H²).

Write R for the largest prime divisor of T or 1. Then

    g ≪ √T (R+log(2T)).                                          (4)

The empty case cannot occur, since F has order of magnitude 2^N
and N≥g. For x=2^(−g), Möbius inversion gives

    F/2^N=∏_{s|rad(d)} (1+x^s)^μ(rad(d)/s).

Only s=1 contributes through degree two, since all other s are odd
and at least three. The remaining factors have combined log O(x³)
by geometric summation. Thus |F/2^N−1|≤2x, and in the negative
case F/2^N=1−x+x²+O(x³), uniformly.

Put A_i=∏_{j≤i} I_j, C_i=C₁∏_{j<i} O_j and u_i=N−Σ_{j<i} t_j.
The row identities telescope additively to

    C_i X_i/(A_i 2^u_i) = F/2^N + Σ_{j<i} C_j/(A_j 2^u_j).        (5)

The same identity holds for the terminal state X_(l+1)=1,
A_(l+1)=U and C_(l+1)=T. Thus u_(l+1)≤1+log T. The u_i
strictly decrease, so the sum in (5) is less than T 2^(−u_i).

**No extra inputs high on this path.** For u_i≥g/4 the left
side of (5) differs from 1 by at most 2x+T 2^(−u_i), and it
cannot equal 1 by parity. If I_i>1 then X_i=q^e with q≤U.
Also e=O(a) from (5), since u_i≤N≤a and log U≤H².
Apply [Matveev's bound as stated by Ddamulira, Gómez and Luca](https://arxiv.org/pdf/1707.07519#page=4)
to q^e 2^(−u_i) (C_i/A_i)−1, omitting the rational factor if 1.
The degree is one, the log heights with the usual positive floor
are O(H²), O(1), O(H²), and the logarithm of the exponent bound
is O(H). Thus the log absolute difference is at least −O(H^5),
impossible for g≥H^7. Hence I_i=1 at every such row. This is the
only use of a logarithmic form. It can be omitted for paths with
all inputs whole, including the first allocation.

## 3. Rounding over a common interval

For every integer v in [g/4,g/2], choose the unique i with
u_i−t_i<v≤u_i. This covers the interval by the terminal estimate.
Set y=X_i if v=u_i and y=(X_i+1)/2^(u_i−v) otherwise. The
latter is even. By (5) and A_j=1 for j≤i,

    C_i y = 2^v + 2^v(F/2^N−1) + δ,
    δ = Σ_{j : u_j>v} C_j 2^(v−u_j),         0≤δ<C_i.

The middle error has absolute value less than 1. Integrality
therefore gives 2^v≤C_i y≤2^v+C_i. Unless equality holds on
the left,

    y=floor(2^v/C_i)+1.

Equality would give C_i=1 and y=2^v, a skipped position. The
odd part of X_i+1 must then be 1, so i is the last row, O_i=1
and T=1. All I_j are 1 as well. In this case u_(l+1)=0 since
X_i+1=2^u_i, and F/2^N<1 by (5) at the terminal state.

**Excluding this exceptional case.** With every C_j=A_j=1 and
terminal exponent zero, the same formula now covers all integers
1≤v≤N. As F/2^N=1−x+x²+O(x³), we have N≥2g (the negative
sign requires rad(d)>1). At v=g+j for 1≤j≤g−2 the positive
remainder after 2^v−2^j in 2^v F/2^N is strictly between 0 and 1.
Thus y=1+2^j(2^g−1) is odd, an actual row at every such j.

The [charged layer argument](../erdos1052-research/research/erdos1052/erdos1052-charged-layer-count.md)
uses this pattern for primes. For distinct prime-power bases,
if 28 does not divide g there are two rows divisible by 29, since
2 has order 28 modulo 29. Otherwise take j=g/7 and A=2^(g/7).
This row factors as

    A^8−A+1 = (A²−A+1) (1+A²(A³−1)(A+1)).

The second factor is 5−2A modulo the first. Their gcd divides
19 since 4(A²−A+1)+(2A+3)(5−2A)=19. But A is a square modulo
19 and no square satisfies A²−A+1=0 there (a root would
have cube −1, a nonsquare). The factors are coprime and both
greater than one, again impossible.

Consequently on each interval of constant C_i every odd value of
floor(2^v/C_i)+1 is a path row and these values have pairwise
distinct prime bases. Sections 2–3 of [PathPeriod](PathPeriod.md)
give length O(√C_i (R+log(2C_i))) for this interval. In detail the
short interval alternative gives O(√C_i). Otherwise the order in
that argument is O(√C_i). For C_i>1 the witness is a Mersenne
number of index O(log(2C_i)). A witness prime not dividing C_i
costs at most this index times the order, while one dividing C_i
costs at most R times the order. For C_i=1 use the witness 3.
Distinct C_i increase by factors at least three, so summing the
geometric series proves (4).

## 4. Adding the costs

Let w_d=(log g_d−z−7 log H)_+. For g_d<H^7 it is zero.
If U_d>2^(H²) use 2w_d≤2H≤(2/H) log U_d. If T_d>a² use
2w_d≤log T_d. Otherwise (4) applies and R≤max(Z,L_d), since
each boundary input is at most Z. Taking logs, log(R+log(2T_d))
is at most z+log L_d+log H+O(1). Thus for large H,

    2w_d ≤ log T_d + 2 log L_d + (2/H) log U_d.

Now sum and use (3). This proves (1).

## Verification

The [local Lean lemmas](LayerFork.lean) check an additive step,
rounding, factorisation, the gcd identity and residue tests
([axioms](LayerFork.log)). The [replay](check_layer_fork.py)
covers 1,034 forest and factorisation choices on the five known
examples and 6,874 cuts, including paths with extra inputs.
Constructed integer paths also test the exceptional rounding and
negative blocks ([output](layer_fork.log)). The estimates,
application of Matveev and general theorem are written proofs.
