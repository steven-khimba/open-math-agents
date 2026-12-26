# Many sizes of returns force incomparable branches

See [ChainReuse](ChainReuse.md) for a stronger bound polynomial in the width on the logarithmic scale.

All logs are binary. Let n be unitary perfect, so the full prime
powers X_q=q^v_q(n) satisfy ∏(X_q+1)=2n. Put a=v₂(n), and let m
count its distinct odd prime factors. Each odd prime q receives
q^v_q(X_v+1) from each v for which this is greater than one.

Choose one incoming payment M_q for each odd q. Starting at 2 take
the forest reached along chosen arrows, removing 2 itself. No cycle
is reachable by uniqueness of the chosen parent. Write

    F=Σ_{odd q} log(X_q/M_q),       t_v=v₂(X_v+1),
    B_v=Σ_{w in the subtree of v} t_w.

F is smallest when one chooses the largest payment at every q.
The forest may omit other components. For a band [L,U) define its
width to be the largest number of vertices with L≤B_v<U, no one
of which is an ancestor of another.

**Result.** For every 2+2F≤L<U≤a, if the band has width at most
k≥1, then for an absolute constant C,

    log(U/L) ≤ k (C k log(m+2))^k + k.                             (1)

Thus, for F≤a^(1−δ) and any fixed 1−δ<α<β<1, width at most k
on [a^α,a^β) requires, for fixed k and large a,

    m ≥ 2^(c_(α,β,k) (log a)^(1/k)).

For example, two chains covering this band force at least
2^Ω(√log a) odd primes. If m≤(log a)^C₀ for a fixed C₀, the
width in **every such fixed band** must be at least

    (1/2−o(1)) log log a / log log log a.

Indeed for k≤log log a the log of the right side of (1) is at
most k(2 log log log a+O(1))+O(log(k+1)). These conclusions
also hold with leaf count in place of width, since incomparable
vertices have disjoint subtrees. There is no assumption on the
size of n or on the exponents in X_q. Equation (1) does not rule
out a wide forest or large F.

The key is a sign in the expansion from [TreeObstruction](TreeObstruction.md).
On k separate chains, choosing one vertex in every chain gives a
term of fixed sign. It needs a nearby term of opposite sign with
at least one vacant chain. The new term can be extended again.
At well-separated sizes this doubles the number of distinct sums
at every step.

## A general version at any prime

Take the full power p^e of any prime p in n, E=e log p. Retain
any forest of m₀ odd vertices different from p with a payment from
p to each root and along every forest edge. Denote the selected
incoming payment at v by P_v and set I_v=X_v/P_v. Choose h_v≥0
copies of p paid by v, allowing some or all to be omitted. Define

    C₀=(p^e+1)/∏_{roots v}P_v,   X_v+1=O_v p^h_v ∏_{children w}P_w,
    I=∏ I_v,   O=∏ O_v,          W=2+log(C₀ I O),
    s_v=Σ_{w in subtree v} h_w,  B_v=s_v log p.

Here all coefficients C₀,I_v,O_v are positive integers. The result
(1) holds with m₀ replacing m whenever W≤L<U≤E. For p=2 in
the original statement take all t_v as h_v. Then log I≤F and
log(C₀ O)≤F, since every unused odd output at a reached vertex
or at 2 is an unchosen payment. This gives W≤2+2F as needed.

For another application consider [returns to an odd prime](ReturnDensity.md)
along simple descendants. If b=e−Σ h_v and B=b log p, then I=1,
C₀O<2p^b by the product identity, and C₀ and all O_v are even.
Hence B>m₀ and W≤B+3. If at most k leaves cover these returns,
for fixed k and E tending to infinity we obtain

    B ≥ 2^(c_k (log E)^(1/k)).

In fact either B≥√E or one applies (1) with L=B+3 and U=E.
This permits arbitrarily many returns on each path. The earlier
bounded-depth argument allowed arbitrarily many leaves.

## 1. Normalisation and signs

For the subtree T_v define

    c_v=∏_{w in T_v except v} I_w / ∏_{w in T_v} O_w,
    D_v=X_v c_v p^(−s_v).

Multiplying the equations within T_v gives D_v=∏_{w in T_v} X_w/(X_w+1).
The row equation also gives D_v=∏_{children w} D_w−c_v p^(−s_v).
Consequently

    ∏_{roots v} D_v = Σ_A (−1)^|A| c_A p^(−s_A) = R(1+p^(−e)),
    R=p^(e−Σ h_v) I/(C₀ O),     c_A=∏_{v in A}c_v,   s_A=Σ_{v in A}s_v.

Here A ranges over antichains, including the empty set. Each subtree
either stops with its negative term or continues into all children.
The rational R is the reciprocal of the abundance contributed by the
forest and by p, so 1/2≤R<1. The denominator of R divides
C₀ O p^max(0,Σ h_v−e). The p-power displayed is at most 2I
since R≥1/2. For each A its subtrees are disjoint, so c_A≤I and
its denominator divides O.

Fix W≤L<U≤E. Drop vertices with B_v≥U by setting their negative
terms to zero. Since B_v does not increase down a path, the remaining
product is precisely

    ∏_{B_v<U} X_v/(X_v+1).

It exceeds R. Its excess is at most (1+2m₀ I) 2^(−U), since the
exact full product exceeds R by R p^(−e) and each omitted factor
has loss 1/(X_v+1)≤1/X_v≤2 I 2^(−B_v). Here D_v≥1/2 by the full abundance identity.

Group the terms by their antichain A inside the band, allowing
arbitrary compatible choices below L. The resulting coefficient
of p^(−s_A) has sign (−1)^|A|. Indeed the remaining sum over
vertices below L that are incomparable with A is a product of D_v
at the roots of a descendant-closed subforest and is positive.
For the empty A this product is strictly greater than R even after
all vertices of the band have been dropped. Thus after subtracting
R the constant term is still positive.

Multiply by the denominator of R times O times p^j, where
j=floor(m₀ L/log p). This clears all coefficients because the
total height contributed by vertices below L is at most m₀ L.
Writing M=m₀+2 and b₀=16 M L, we have a sum

    0 < Σ_A d_A p^(−s_A) ≤ 2^(b₀/2−U),                           (2)
    Σ_A |d_A| ≤ 2^(b₀/2),    d_A nonzero integers of sign (−1)^|A|.

Indeed the clearing multiplier is ≤2^(3W+m₀ L). Before clearing,
the absolute sum of coefficients is ≤1+2^m₀ I. Both bounds follow
from L≥W≥2. In particular an empty band requires U≤b₀/2.

## 2. Cancellation with carries

Suppose the band is a disjoint union of j≥1 chains with no
comparabilities between different chains. Put N=M^j and H=(N+1)b₀.
There are at most N terms in (2), since a chain contributes at most
one vertex to an antichain. Sort the terms by height s_A log p,
keeping ties. Append a marker at U in its correct sorted position.
Separate consecutive entries whenever there is a gap larger than b₀.

Every cluster strictly below the marker cluster sums to zero.
Indeed cut at such a gap with last lower height h. The lower sum
is a multiple of 2^(−h) since p^(h/log p) is an integer and all
lower denominators divide it. The upper terms together have
absolute value ≤2^(−h−b₀/2), and so does the bound in (2)
because U>h+b₀. Hence the lower sum vanishes. Subtract successive
lower sums to prove the assertion for each cluster.

A term at height x<U−H therefore has a term of opposite sign
within H. This argument allows arbitrary carries and exact ties.
In particular a term selecting all j chains has a neighbour
selecting at most j−1 chains.

## 3. Generating many distinct sums

Use the central interval [4H,U/(16j)). If it is empty we already
have log(U/L)=O(j log M). Divide it into bins with ratio 64j,
allowing a shorter final bin. Starting from the largest bin, take
the shortest run of bins containing a vertex from every chain and
repeat, stopping with an incomplete remainder if necessary. Call
the complete runs blocks. Use every other block starting with the
first, so successive used blocks are separated by a full bin.
If their endpoints are [l_i,u_i), then u_(i+1)≤l_i/(64j).

Start with the empty antichain of height zero. At each used block
keep each available antichain of size <j and also form a new one.
Fill its missing chains using vertices in the block. The height
increases by between l_i and j u_i. Replace this full term by a
neighbour of opposite sign from Section 2. The new antichain again
has size <j, and the net increase lies between l_i−H and j u_i+H.

All these uses of Section 2 are valid. At any stage total movement,
including a possible final filling before replacement, is at most
Σ_i 2j u_i≤(U/8)/(1−1/(64j))<U/4 and H≤U/64. Each increase
is at least l_i/2 and at most 2j u_i. After each step the heights
are separated by at least l_i/2. This holds for the two choices
from a common start. For distinct starts the previous separation
is at least 32j u_i and exceeds twice the maximum increase.
Induction therefore gives at least 2^g distinct antichains of size
<j after g used blocks. As there are at most M^(j−1) such choices
up to a factor j (choose a vacant chain), there are O(j log M)
complete blocks in total. For j=1 there can be no complete block,
since only the empty antichain has size <1.

## 4. Induction on the number of chains

For a band made of at most j mutually incomparable chains, let D_j
bound the maximum possible log(U/L), keeping M fixed. Every subband
is eligible for Sections 1–3 with its own endpoints and new H.
By (2) we can take D_0=O(log M). For j=1 the central interval
contains no vertex and D_1=O(log M) by the empty-band bound.

For j≥2 the two discarded end intervals together have logarithmic
length O(j log M). In each complete block delete its last bin.
The rest misses at least one chain by minimality, and so has
length at most D_(j−1) in logarithmic units. The final incomplete
remainder also misses a chain. A deleted bin costs at most log(64j).
Consequently, for j≤m₀,

    D_j ≤ C₁ j log M (D_(j−1)+log(64j)+1).

Increasing the absolute constant gives D_j≤(C j log M)^j for all
j≥1, by induction (take C large enough to absorb the additive
terms). If there are fewer chains than allowed, use their actual
number.

Finally the vertices in a general band form an induced forest with
all paths between comparable band vertices retained. Its leaves
form an antichain so there are at most k leaves, and hence at most
k−1 vertices with two or more children in the band. Remove the
logarithmic bins of ratio two containing any such branching vertex.
The at most k remaining intervals are each unions of at most k
mutually incomparable chains. Their combined length plus at most
k removed bins gives (1).

## 5. A single chain forces a linear cost

When the entire retained forest is one chain, the sharper bound

    E ≤ (m₀+1)(3W+2)

holds without any scale restriction. In particular at an odd p
with a single simple return path in the sense above, B≫√E
even if any number of intermediate vertices also pay p.

Indeed multiply the normalisation formula by D=O times the
denominator of R to get

    D(1−R) = Σ_v D c_v p^(−s_v) + DR p^(−e).

All terms on the right are positive with integral coefficients at
most 2^(3W). Take distinct heights from {0,E} and the B_v between
them, in increasing order. For each adjacent x<y the residual
after subtracting terms of height ≤x from the integer left side
is positive and at least 2^(−x) by its denominator. Thus

    y−x ≤ 3W + log Σ_{h≥y} 2^(y−h),

where h ranges over all right-hand heights with multiplicities,
including any beyond E. Use log u≤u for u≥1. For each h the
sum of 2^(y−h) over y≤h is at most 2, as the distinct heights
are spaced by at least log p≥1. Summing proves the claim. In the
simple odd case m₀<B and W≤B+3 give the stated consequence.

## Checks and limitations

[Lean](ChainWidth.lean) checks a normalisation step, the last local
gap argument, separation and doubling of the number of centres
([axioms](ChainWidth.log)). The [finite replay](check_chain_width.py)
checks 689 choices of forests and returns in the five known examples,
including 593 with extra incoming copies. It checks signs at 10,541
cutoffs and separately exercises carrying identities and 528 synthetic
doubling steps ([results](chain_width.log)). The asymptotic theorem
is a written argument. No claim is made that the finite examples
attain its large-scale regime.
