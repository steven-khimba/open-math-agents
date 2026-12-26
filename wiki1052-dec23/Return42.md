# Two disjoint counts in a forest returning to an odd prime

Use [ChainWidth's general setup](ChainWidth.md#a-general-version-at-any-prime)
at an **odd** prime p. Write E=e log p for the binary log of
the full block p^e. Choose a forest of m other odd blocks X_v
with a payment P_v from p at each root and from its parent
elsewhere. Keep h_v copies of p in the output of each v. Write

    X_v = I_v P_v,      X_v+1 = O_v p^h_v ∏_{children w} P_w,
    C = (p^e+1)/∏_{roots v}P_v,    I=∏ I_v,     O=∏ O_v,
    W = 2+log(C I O),            D=log(E/W).

Take actual payments, so b=e−Σ h_v≥0. In particular C and each
O_v are even, each I_v odd, and W≥m+3. There is no restriction
on breadth, depth, return exponents or unused payments.

**Proposed unconditional bound.** Uniformly as D tends to infinity,

    m ≥ (2−o(1))D.                                               (1)

Equivalently E ≤ W 2^((1/2+o(1))m) as m grows. This improves the
base 1.8794 in [ReturnRecurrence](ReturnRecurrence.md) to √2+o(1)
when counting all retained vertices in the simple-return setting,
where W≤b log p+3. The earlier bound counts marked vertices only
and can be stronger if many vertices have no selected return.
For bounded numbers of leaves we also get a polynomial bound below.
This does not cover multiple interacting hubs with large payments
omitted from the forest.

## First count by parity

Set s_v=Σ h_w over the subtree at v including v, B_v=s_v log p.
Let N count antichains, including the empty one. We claim

    E ≤ 2 W N.                                                    (2)

Define the integer polynomial
F_v(T)=O_v T^h_v ∏_{children w} F_w(T) − ∏_{strict descendants w} I_w.
Then F_v(p)=P_v times the product of I_w over the subtree,
so C∏_{roots v} F_v(p)=I(1+p^e). In the uncollected expansion
of the left side there is one term per antichain of stopping
vertices, each coefficient even and bounded in magnitude by CIO.
Subtract I and insert the marker exponent e. The constant term
is odd. For consecutive distinct exponents u<v from 0 to e,
the partial sum through u is odd, nonzero and divisible by p^v.
Hence

    (v−u) log p ≤ log((N+1)CIO) ≤ 2W

since N≤2^m. There are at most N gaps, including the possible
gap up to the marker. In particular log p≤2W. This proves (2).
For ℓ leaves, partitioning into ℓ chains gives N≤(1+m/ℓ)^ℓ
by the arithmetic-geometric mean inequality. Such a partition
is obtained by continuing to one child at each non-leaf.

Fix an integer K≥3. Call a vertex large if its subtree contains
at least K vertices, small otherwise. Each antichain uses at most
m/K large vertices by disjointness. If l vertices are small, then

    D−1 ≤ log N ≤ l + m H₂(1/K),                                 (3)

where H₂ is the binary entropy. The usual bound for the sum of
binomial coefficients follows by weighting the subsets with
independent inclusion probability 1/K. Thus if m=O(D), at least
(1−o_K(1))D vertices have to be small, up to an additive constant.

## Second count by the abundance gap

Suppose m=O(D), since otherwise we can restrict to a violating
subsequence with this property. We show that for every fixed K
there are at least (1−o(1))D **large** vertices. The point is
to charge only the subtrees that cannot be expanded at bounded
cost, refining [ReturnDensity](ReturnDensity.md).

Let 0<ε<1/4. Use real log scales t with T=W 2^t, εD≤t≤D.
We first prove that, outside a set of length o(D),

    Σ_{large v, B_v<T} B_v ≥ (1−ε)T.                             (4)

Suppose this fails on at least ηD length for some fixed η>0.
We can find a failing t such that, for fixed small τ>0 and
fixed large M,

    Σ_{B_v<τT} B_v ≤ εT/4,      #{v: τT≤B_v<T} ≤ M.

Indeed each positive B_v contributes at most τ/ln 2 to the
integral of the first sum divided by T, and at most log(1/τ)
to the integral of the count. Choose τ first and then M by
Markov's inequality.

Call the vertices with B_v<T the prefix. This is descendant
closed. Absorb into a starting fraction all prefix vertices
with B_v<τT and all large prefix vertices together with their
descendants. The resulting set A is descendant closed and each
of its maximal subtrees has root either large or below τT.
The remaining prefix vertices, called active here, are small
and number at most M. Put

    U/V = p^b I/(CO) ∏_{v∈A} (1+1/X_v)
        = p^(b+Σ_A h_v) ∏_{v∉A} I_v /
          (C ∏_{v∉A} O_v ∏_{roots of A} P_v).

Use the unreduced integers on the right. Cancellation on the full
forest gives (1+1/p^e)∏_v(1+1/X_v)=CO/(I p^b), so b log p≤W.
Consequently

    log U ≤ 2W+(1−3ε/4)T,         U=p^s H with log H≤W.

Every subtree has abundance ratio less than two, hence by the
same cancellation |log P_v−B_v|≤W. Therefore log X_v=B_v+O(W).
Writing F for the product of active abundances, we get

    0 < V−UF ≤ V (m+1) 2^(−T+O(W)),        V≤2 UF≤4U.            (5)

Indeed the omitted vertices have B_v≥T, and the omitted hub
has log height E≥T. In particular U and V have log at most
(1−ε/2)T eventually.

## Why bounded subtrees cost no additional fraction of T

The union of the subtrees of active vertices has at most MK
vertices. Pass to a subsequence fixing this finite shape, the
active positions and all limits of B_v/T on the union. Retain
positions with positive limit and stop at the first zero-limit
children. The latter have log P_v=o(T). For each retained v use

    y_v = 1/(X_v+1)
        = (p^(−h_v)/O_v) ∏_{stopped children w} 1/P_w
          ∏_{retained children w} I_w y_w/(1−y_w).

This substitution follows from X_w=(1−y_w)/y_w. Each retained
y_v is at most 2^(−cT) for some fixed c>0. Expand F as the
product of (1−y_v)^(−1) at active positions. Process from the top
down. At each position a term uses y_v^r (1−y_v)^(−r−i) where
i is the activity indicator and r the inherited power. Keep
degrees 0 through a fixed J>5/c in the binomial series of
(1−y_v)^(−r−i), then substitute for y_v. Only finitely many
bounded powers arise, as the depth and J are fixed. At each
expansion the relative loss is O(2^(−c(J+1)T)) uniformly for
these powers. All terms are nonnegative, so the resulting F₀
satisfies 0≤F−F₀≤2^(−3T) eventually.

Clearing the bounded powers of all O_v and stopped P_w with
a common denominator Q of log o(T), we obtain

    Q U F₀ = Σ_i a_i p^(−u_i)

with boundedly many positive integer coefficients of log o(T)
and signed integer exponents. This uses log H≤W=o(T), and
includes F=1. Choose an integer shift 0≤j≤εT/(4 log p).
For each term forbid 0<(u_i−j)log p≤R, where R is the log
of four times the sum of coefficients. An admissible shift
exists since R=o(T), log p≤2W=o(T), and the number of terms
is bounded. Now Q p^j U F₀ is an integer plus a remainder in
[0,1/4]. By (5) the strictly larger integer Q p^j V differs
from it by o(1), a contradiction. This proves (4).

## Integrating the large-vertex count

For each t with εD≤t≤D put

    S(t)=Σ_{large v, B_v<T} B_v,        R(t)=(1−ε)T,
    Z(t)=max(S(t),R(t)).

Away from jumps, log Z grows at speed one only where (4) fails,
and otherwise at speed zero almost everywhere. At a jump, insert
equal-sized vertices one at a time. Each insertion adds exactly
T to S at the crossing, so increases log Z by at most
log(1+1/(1−ε)). At the starting endpoint Z≤(m+1)W 2^(εD),
while at the end Z≥(1−ε)E. Thus

    (1−ε)D−O(log(m+2)) ≤ o(D)+(m−l)log(1+1/(1−ε)).

Let ε decrease to zero. This gives the claimed large-vertex
count. Add (3) and then let K tend to infinity to get (1).
The limiting order matters since the expansion first fixes K.

## A consequence with unrestricted interacting components

In a strongly connected component S of the odd payment graph
fix any p in S. Put s=|S|. For each q in S other than p choose
the largest incoming payment from a vertex of S if available.
Let F sum the log weights of all remaining internal payments
to these q. Payments to p are deliberately not charged.
Write H for the maximum full block log in S and a=ν₂(n).

    H ≤ (a+1+F) 2^((1/2+o(1))s)        as s tends to infinity.    (6)

Indeed the log entering S from outside is at most log(2^a+1)
by the topological inventory argument of [Feedback](Feedback.md).
The log leaving, including binary factors, is at most one bit
larger by cancellation. Follow the selected arrows reachable
from p, omitting p. They give a forest by uniqueness of the
selected incoming edge. Retain every return to p. All unselected
inputs at forest vertices and all outputs counted in C O are
either external or charged in F, since no selected arrow goes
from the reached part to an unreached vertex. Thus W≤2a+6+2F.
Apply (1), or (2) when the forest size stays bounded.

To pass from the hub to H, a reached vertex has full log at most
its parent's plus log I_v because the payment is smaller than the
parent. For the unreached vertices all incoming log from the
reached part and outside S is at most F+a+1. If following chosen
parents backwards reaches no selected parent, the log cost up to
that point is bounded by the same budget of unselected inputs.
A cycle of selected parents needs a separate estimate. Choose a
vertex of minimum full log on it. The product entering the cycle
from outside has log at most F+a+1 since every vertex on the cycle
has a chosen parent on it. Its abundance is a rational with this
incoming product as a possible denominator, exceeds one, and has
excess at most twice the cycle length divided by its smallest
block. The minimum full log is therefore at most F+a+1+log(2s).
Follow selected arrows from there to the required vertex, adding
at most F+a+1 in log. This proves (6).

In particular, for a component where all but one vertex have
at most one internal supplier, F=0. In general (6) bounds growth
relative to the combined extra inputs after exempting any one
target. Nothing here bounds F in terms of a alone.

[Strict42](Strict42.md) improves the coefficient two by a
non-explicit positive constant. The [finite controls](check42.py)
check the expansion and parity on 68 forest and return choices
and the absorbed fraction on 213 descendant-closed sets across
the five known examples ([output](check42.log)). These are local
tests, not a verification of the asymptotic proof.
