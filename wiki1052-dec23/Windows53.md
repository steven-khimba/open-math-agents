# Counting leaves across nested ranges of precision

Use binary logs. Let n be unitary perfect, a=ν₂(n), Y=2^a+1,
s=ω(Y), T=τ(oddpart(a)) and L=log T. Put V=(∏_{p|Y} X_p)/Y
for full prime powers X_p of n, and H=∏ h(X_q) over odd
nonseed bases, where h(X)=oddpart(X+1).

**Proposed strengthening of [LargeGroupCost](LargeGroupCost.md).**
Under exactly its factorisation hypotheses, as T→∞,

    log(VH) ≫ T L² log L,      log(n/8^a)+2s ≫ T L² log L.       (1)

Namely a=bc with c odd, τ(c)≥ηT, b≥T^ρ, and log p≤T^(ρ/4)
for each prime p with p²|c, where η>0 and 0<ρ≤1/4 are fixed.
This includes squarefree odd part with a prime factor ≥T^ρ.
The second inequality follows from [ScaleDensity (6)](ScaleDensity.md).
By [Suppliers51](Suppliers51.md) also E+F+G+C ≫ T L² log L
in that note's notation. This is a written proof for review.

## Groups and the rational prefix

Use [ManySeed2](ManySeed2.md) at b,c, discarding gains and
first losses and keeping d|c with d≥√c. There are ≫T such
groups. At index d take roots with ord_p(2^b)=2d and as leaves
the simple odd nonseed primes dividing their successors. Groups
have disjoint vertices. With F_d=Φ_(2d)(2^b), g=bd/rad(d),

    ∏_roots X_p = F_d J/P,      f=F_d/2^(bφ(d))=1+O(2^(−g)),
    U = (∏_roots h(X_p) / ∏_leaves q) ∏_leaves h(q).

Here P=1 or P²|c with P prime, log P≤T^(ρ/4), J is the
augmentation beyond Y, and Σ log(UJ)≤4 log(VH).
Assume towards contradiction along a sequence that log(VH)
is o(T L² log L). All but o(T) groups have log(UJ)=o(L² log L)
uniformly by Markov's inequality.

Write z_v=log(X_v+1). Discard groups having any vertex with
z_v≤T^(3ρ/4) and h(X_v)<√T. There are O(T^(3ρ/4)√T)=o(T)
by distinctness of the pairs (ν₂(X_v+1),h(X_v)).
Choose a surviving group. The number N of leaves and roots
with z_v≤T^(3ρ/4) is o(L log L). Indeed each such leaf and
each such childless root contributes ≥L/2 to log U. Every
other such root has its own smaller leaf.

Let A be the abundance product over this group. Start at
1/(Af)=J/(2^t PU), t=Σ ν₂(X_v+1)−bφ(d), and multiply by the
abundance factors for z_v<B, where B ranges over powers of
two in [T^(ρ/2),T^(3ρ/4)]. The starting log height is
O(T^(ρ/4)+L³) since 1≤A≤2. The resulting rational R_B satisfies

    0 < 1−R_B ≤ O(1+log U) 2^(−B).                            (2)

Indeed equality is excluded by [LargeGroupCost](LargeGroupCost.md),
including at the initial stage. In that proof take the coefficient
bound M=L³=o(g), since the least-prime argument only needs
log U, log J≤M with M=o(g). Excess above one would be
O(2^(−g)) but the log numerator is ≤O(T^(ρ/4)+L³)+NB=o(g).
For the upper bound on the deficit, leaves with h>1 and
originally childless roots with h>1 number at most log U.
Leaves with h=1 have a geometric tail by distinct indices.
Roots having a remaining leaf pair with a different smaller
leaf each. At most N further roots have lost all their leaves,
and childless roots with h=1 have X≤3. Here N≤4 log U/L.
This proves (2) also if the prefix is empty.

## Short proof using the earlier forest lemma

The argument can now use [AdaptiveForest (5)](AdaptiveForest.md)
directly. Take the forest on z_v<A₀=T^(3ρ/4). It is closed
under children. Take R₀=T^(ρ/2), D₀=log(A₀/R₀)=ρL/4,
base two, x_v=X_v and c_v=1 in that lemma. The root coefficients
are h(X_p) divided by all their leaves, and leaf coefficients
are h(q), so the total log cost is at most log U. With the
starting rational above the lemma's P parameter can be R₀.
The deficit condition follows from (2) and the prefix abundance
is ≤2 by unitary perfection. There are ≤N=o(D₀ log D₀) vertices.
The sum of subtree sizes is ≤2N at depth one, contradicting
(5) of that lemma. This proves (1).

The key addition to the earlier [LayerDensity](LayerDensity.md)
argument is to restrict to a range where the pair (binary
valuation, odd output) is scarce enough that each leaf costs
at least L/2 bits for almost all groups. The following independent
derivation of the needed depth-one estimate spells out the
coefficient bounds, adapting the same two-parameter idea.

## A charge summed over two parameters

Independently let w range over powers of two in

    100 log L ≤ w ≤ ρ L/1000.

There are ≫log L choices for large L. Set λ=w/B, x_v=λz_v
and ψ(x)=−log(1−2^(−x)). For the prefix z_v<B call a leaf
frozen if z_v<B 2^(−8w). Charge each leaf min(x_q,ψ(x_q)).
Charge each root

    min(x_p, ψ(x_p) + Σ_{nonfrozen children q} ψ(x_q)).

The sum of these charges divided by w, over all B,w and all
prefix vertices, is O(N). For a single vertex the diagonal
term sums over B to O(1) before division at fixed w, by geometric
decay on both sides of x=1. For an edge write Δ=log(z_p/z_q)≥0.
By subadditivity of the minimum it suffices to sum

    min(x_p, ψ(2^(−Δ) x_p)) / w.

A contributing edge has Δ≤8w. At fixed w, x_p<w doubles
between consecutive scales in reverse order. Up to x_p≤1+Δ
sum x_p, and above this use ψ(2^(−Δ)x_p)≪1+Δ. The bound is

    O((1+Δ)/w · (1+log⁺(w/(1+Δ)))).

Summing over dyadic w≥max(1,Δ/8) gives O(1) as claimed.
Since there are ≫L log L parameter pairs, some pair has total
charge o(w). Fix it. We derive a contradiction to (2).

## Absorption and the remaining series

For each root attaining the minimum at x_p, absorb its factor
and all its children into the initial rational. Also absorb
each remaining leaf attaining its minimum at x_q. This includes
all frozen leaves and all roots with z_p<B 2^(−4w), since
ψ(x)>x for x<1. The sum of absorbed z values is o(B), using
Σ_{q child of p} z_q≤2z_p by q+1≤q². Write the new rational
as I/D in lowest terms. Then

    log I, log D = o(B),     log oddpart(I) ≤ log J+log U.

Indeed the child primes cancel out of the absorbed root
successors against the child denominators. For each unabsorbed
root write

    X_p+1=C_p ∏_{nonfrozen children} q.

Thus Σ log C_p ≤ 2N+log U+NB 2^(−8w) since root binary
valuations are ≤2. Write q+1=D_q 2^j with D_q odd.
We have Σ log D_q≤log U. Write R_B=I W/D, with W the
product of the remaining abundance factors. Expand each
remaining root in geometric powers v_p≥0 of 1/(X_p+1).
For each nonfrozen child of such a root substitute

    q^(−v_p)=(q+1)^(−v_p)(1−1/(q+1))^(−v_p).

Include the child's own abundance if not absorbed. Thus for
each such child the series in 1/(q+1) after extracting
(q+1)^(−v_p) has exponent −(v_p+e_q), e_q=1 if unabsorbed
and 0 otherwise. Also include standalone unabsorbed leaves
with v_p=0. Denote the series index by h_q≥0, with only
h_q=0 allowed at zero exponent. All terms are positive integer
binomial coefficients times 2^(−H), where

    H=Σ v_p log C_p + Σ (v_p+h_q) z_q
      ≥ Σ v_p z_p + Σ h_q z_q.

The sum of ψ(x) over the variables used is o(w), by the
charges paid at remaining roots and leaves. Hence the number
of terms with H≤B/16 is at most 2^(w/16+o(w)), by summing
2^(−λH) without coefficients and bounding by geometric series.

## Clearing denominators and shifting

In the small terms H≤B/16, v_p≤2^(4w) and v_p+h_q≤2^(8w).
Thus multiplication by

    Q=(∏ C_p)^(2^(4w)) (∏ D_q)^(2^(8w))

leaves only binary denominators. Each binomial product has
log ≤N 2^(8w), since each coefficient is ≤2^(v_p+h_q).
Consequently for each small term of I Q W we can write it as
an integer coefficient times an integral power of two, with
coefficient log at most

    log oddpart(I) + log Q + N 2^(8w) ≤ B 2^(−2w).

Here we left the binary part of I in the power of two. The
bound follows from N≤L², B≥2^(ρ L/2), 100 log L≤w≤ρ L/1000
and the preceding bounds on C_p,D_q. In particular log Q=o(B).

For each such term forbid shifts j in [0,B/128] at which the
power after shifting has exponent in [−B 2^(−2w)−w−2,−1].
There are at most 2^(w/16+o(w))(B 2^(−2w)+w+3)=o(B)
forbidden integers. Choose an allowed integer j. The shifted
small terms sum to an integer plus a nonnegative remainder
o(1), since every term with negative exponent is ≤2^(−w−2).

The unshifted tail of W with H>B/16 is ≤2^(−B/32) times
the series with H halved and unchanged coefficients. This
latter series is bounded by 2. Indeed the leaf factors become
(1−2^(−z_q/2))^(−e_q), and each root has geometric ratio

    C_p^(−1/2) ∏_{nonfrozen children} (2^(z_q/2)−1)^(−1)
       ≤ 2^(−z_p/2+N),

since z_q≥B 2^(−8w) for each used leaf, and z_p≥B 2^(−4w)
for each used root. These lower bounds dominate N and log N,
so the product is 1+o(1), including for empty lists.
Multiplying the tail by I Q 2^j still gives o(1).

Hence I Q 2^j W is an integer plus a nonnegative remainder
below 1/2. By (2) it is strictly below the integer D Q 2^j
and within O(1+log U) D Q 2^(j−B)=o(1) of it. This is
impossible and proves (1).

The frozen cutoff is essential to this version. Cutting at
B divided by a polynomial in L instead would not in general
leave enough shifts for the exponentially many small terms.
No step bounds T, s or n absolutely.
