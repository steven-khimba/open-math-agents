# A linear matching to large split primes in the sparse regime

Use the hypotheses and external geometric inputs of
[PrefixTorus](PrefixTorus.md) and [SpineFields](SpineFields.md).
This is a proposed written proof, subject to those inputs and
verification of their applications. It does not settle finiteness.

Let n be unitary perfect, a=ν₂(n)→∞, m=ω(n)−1≤C log₂ a.
For every fixed 0<δ<1 there should be ≫_{C,δ} log₂ a pairs
(v,q) of odd primes, with all suppliers v distinct and all targets
q distinct, such that q divides X_v+1, where X_v=v^ν_v(n),
q also receives a payment from a second supplier, possibly 2,
and log₂ q≥a^(1−δ). In fact the selected payments can have bounded
multiplicity. We give the argument below. All logarithms are binary.

## Typical scales with no branching into two infinite paths

Use the notation of [PrefixPaths](PrefixPaths.md). Suppose the
matching conclusion fails. Pass to a sequence on which for each
fixed B>1 only o(log a) of the integers

    (1−δ/2) log a ≤ j ≤ (1−δ/4) log a,      H=2^j

have an odd payment to a split prime with both b_v=log X_v and
y_q=log q in [H/B,BH]. Indeed if a positive proportion did, a
single residue class would give disjoint bands and a matching
with multiplicities ≤B². This reasoning also applies if no fixed
multiplicity cutoff gives a linear matching, by diagonal choice.

One extra selection is needed in addition to the two regularity
bounds in PrefixPaths. In the finite forest of whole edges mark
vertices with two different whole children each starting a path
of length at least r. There are at most m/(r+1) marks. In the
forest of vertices of remaining depth at least r they are branching
vertices. There are at most as many as leaves, and the leaves
have disjoint subtrees of size at least r+1 in the original forest.

We also avoid infinite descending paths with no incoming edge
at the top. This needs a separate selection because an incoming
edge can disappear on passing to the limit. For integer B≥2 keep
only whole edges v→w satisfying b_v≤B y_w. For fixed r let
V(r,B) be vertices starting an r-edge path in this restricted
forest. Pass to a diagonal subsequence with |V(r,B)|/log a
converging for every r,B. The limits increase weakly with B
and are bounded by C. Among V(r,B) at most m/(r+1) are roots
of this restricted forest by disjointness of their subtrees.

For each l≥1 fix r_l large enough that discarding all j with
a mark for r_l or a restricted root of depth ≥r_l in the band
[2^(−l)H,2^l H] costs at most δ 2^(−l) log a/64 for any one
choice of restriction. Each vertex costs at most 2l+1 indices.
Choose a fixed B_l so the limiting count ratio of V(r_l,B_l)
is within δ 2^(−l)/(128(2l+1)) of its supremum. Use B_l for
the restricted roots. For each fixed integer M≥B_l discard also
indices with a vertex in that band in V(r_l,M) outside V(r_l,B_l).
The latter discard costs at most δ 2^(−l) log a/64 eventually,
uniformly for finitely many M because these sets are nested.

Enforce the regularity bounds of PrefixPaths with exceptional
allowance δ log a/32. Impose the preceding exclusions for l,M
up to a slowly growing diagonal cutoff and avoid the split
alternative for a band factor tending slowly to infinity.
Summing the allowances leaves at least one j per example.
Thus no positive-scale row pays a split prime of positive
relative log base.

Use one nonprincipal ultrafilter and the fields L,k,U,K of
SpineFields on this sequence. The vertices now are the odd rows
with 0<ρ(X_v)<∞, understood as sequences along the ultrafilter.
There are finitely many in each fixed compact height interval
inside (0,∞) by regularity, and only countably many altogether.
An edge is retained when it is a whole edge with ρ(q)>0 at
the receiving prime. Its child has positive relative height
bounded by that of the parent. Each vertex has at most one incoming edge. Its full outgoing
whole degree is bounded by item 1 in the scale selection of
PrefixPaths. This includes children outside its band, since
the global sum of whole degrees is at most m. Thus it really
has finite degree, even allowing children of arbitrarily small
positive relative height. The finite forest identities give

    X_v+1 = D_v ∏ X_w,             D_v∈U a positive integer,          (1)

over the retained children. Indeed the omitted whole children
have bounded count and zero relative log base. The split bases
have total log o(H) by the uniform small-base sum bound of
PrefixPaths. This is a radical bound, sufficient for D_v∈U.

Say a vertex is infinite if its descendant tree is infinite.
By finite branching it then has an infinite child. It has only
one, since two such children would give a mark for the fixed r_l
corresponding to a band containing the vertex in its interior.
Every infinite vertex also has an incoming retained edge.
Indeed in its band l the first r_l steps along an infinite path
all satisfy b_v≤M y_w for some fixed M≥B_l along the ultrafilter.
By the exclusions this vertex lies in V(r_l,B_l) and has a
parent in the B_l restriction. The parent's height is at most
B_l times this vertex's log base and at least its full height.
Hence this vertex has positive log base and the edge survives.
The parent is itself infinite.

An infinite descending path has heights decreasing weakly to
zero by local finiteness. Along it (1) takes the affine form

    X_i = A_i X_{i+1} − 1,

with A_i a positive integer in U times a finite product of
finite tree roots. In particular every infinite vertex has
X_i transcendental over K by the last argument of SpineFields.

## The paths crossing one cutoff

Fix s>0 outside the countable set of relative heights. Define

    C_s = 2 ∏_{odd v, b_v≤sH} X_v/(X_v+1).

It has height O(H) by regularity on fixed bands and the small
tail bound. It has reduced denominator of log radical o(H)
by the cancellation in PrefixPaths. For any fixed t>s also
avoiding relative heights,

    0 < C_t−1 ≤ 2(m+1)2^(−tH),    C_t = C_s / F_{s,t},               (2)

where F_{s,t} is the product of 1+1/X_v in (s,t]. The binary
power lies above every such cutoff.

Let I consist of all infinite children below s whose retained
parent is above s. Write X_i for these frontier powers, p_i for
their primes. Their rates of log base are positive, and each p_i
divides the reduced numerator of C_s: its sole supplier lies above
s. The paths downwards from I are disjoint by uniqueness of the
parent. Every infinite row above s lies on a continuation upwards
from one of them, since its unique infinite descending path must
cross s. Finite trees are computed in K. Thus F_{s,t} is rational
over K in a finite subset of the X_i, by affine substitution.

C_s is algebraic over K in finitely many of the X_i. Otherwise
use the third differential estimate of SpineFields with f=C_s
and g=F_{s,t}. A basis from the finite list of X_i used for g
costs at most twice the normalised sum of all heights below s,
bounded independently of t by regularity. This contradicts (2)
for sufficiently large fixed t. Fix an independent list Y of
frontier powers generating C_s algebraically over K.

In fact every X_i is algebraic over K(Y). If it were independent,
replace X_i and each member of Y by the respective descendants
far down their infinite paths. These are invertible affine changes
over K. The new basis cost tends to zero as the descendants
move downwards. Take twice the sum of the descendant heights h* below γ_i=ρ(p_i). Write X_i=A Z−B
in the new coordinate Z, with A the product of the intervening
multipliers. Neither A nor Z is divisible by p_i. All factors
of A are from rows other than its unique supplier, and Z has
another base. Thus for D₀=∂/∂log Z,

    ν_{p_i}(D₀ X_i/X_i) = ν_{p_i}(AZ/X_i) < 0.

But D₀ C_s=0 and ν_{p_i}(C_s)>0. This contradicts the large-prime
test (1) of SpineFields.

## Multipliers along a path

For i∈I let X_{i,l} be its lth descendant on the path (depth
zero denotes X_i) and write

    X_i = P_{i,l} X_{i,l} − Q_{i,l},       P_{i,l}, Q_{i,l}∈K,         (3)

with P the product of the first l positive integer multipliers.
Choose an integer M_i in L represented by products P_{i,l} with
l tending sufficiently slowly to infinity along the ultrafilter.
For each fixed d these satisfy

    P_{i,d} | M_i,       h*(M_i/P_{i,d}) ≤ ρ(X_{i,d}).                (4)

Indeed the log of a positive multiplier equals the drop of the
log height plus log(1+1/X) of its upper vertex. These errors on
any path sum to at most one by the product identity. To make
the choice, at sequence index n use the greatest l≤n for which
the first l path identities hold on distinct actual rows, with
their indicated integer factors. Each fixed finite set holds
along the ultrafilter. No unbounded expression is claimed to
belong to K. In particular M_i is approximable in the sense of
SpineFields, by (4).

Call a side root any retained child of a path row other than its
one continuing infinite child. These are finite tree roots at
positive log base. By (4) and (1), the support of M_i at primes of
positive rate consists precisely of its side roots. Indeed each
fixed multiplier has exactly the indicated support there, and for
each such prime one can take d with ρ(X_{i,d}) below its rate.
In particular M_i∈K if there are finitely many side roots:
beyond their last attachment the remaining radical costs o(H),
by (4) followed by d→∞. With infinitely many side roots, M_i
is outside K and even outside the radical of K* by the finite
support result of SpineFields. Such M_i on different paths are
multiplicatively independent modulo K*, by disjointness and
the same support result. They are algebraically independent
over K by the approximability argument there.

## Differentiating the affine relations

For the fixed basis Y over K, let D be the ordinary partial
derivative at one member X_j of Y, fixing the others. Then

    D X_i = 0   or    D X_i ∈ (M_i/M_j) U.                           (5)

Indeed replace each basis member by its lth descendant and
differentiate X_{i,l} with respect to X_{j,l}. The logarithmic
partial has normalised height at most twice the sum of the
normalised basis heights plus twice ρ(X_{i,l}), tending to
zero. Conversion to the ordinary partial costs at most
ρ(X_{i,l})+ρ(X_{j,l}) extra. By (3) the result is
(P_{j,l}/P_{i,l}) D X_i. Using (4) proves that the fixed
nonzero ratio D X_i M_j/M_i has log radical o(H), since its
normalised log radical is bounded by the sum of errors for
each l. This proves (5).

Every X_i has some nonzero derivative by transcendence over K
and characteristic zero. All these derivatives are algebraic
over K(Y). By (5) all M_i are algebraic over the field generated
over K by Y and the M_j for its basis members. This field has
finite transcendence degree. Consequently only finitely many
paths in I can have infinitely many side roots.

## The remaining frontier is finite too

Choose a maximal independent sublist from the remaining X_i
(those with finitely many side roots), then extend it using
the other frontier powers to a basis Y' for all of them over K.
It is finite by algebraicity over K(Y). For a remaining X_i
the only possibly nonzero derivatives in this basis are in the
first sublist, since each remaining X_i is algebraic over the field
generated by this sublist over K. These derivatives belong to K by (5), which works for any
such basis. Subtract the linear combination of the basis
elements with these derivatives as coefficients. The difference
is algebraic over K by characteristic zero, hence in K.
Thus these X_i are nonconstant affine linear polynomials in Y'.

The valuation at p_i kills K and all nonzero rational functions
of the other basis members when using X_i as a basis member.
Indeed exchange a basis entry with nonzero coefficient for X_i
and use (1) of SpineFields with descendants as before. In
particular, among polynomials over K in Y', positive valuation
at p_i means divisibility by that affine linear polynomial X_i.
This follows by expanding in X_i, since every nonzero coefficient
in the remaining variables has valuation zero.

Clear denominators in a minimal polynomial of C_s over K(Y')
and divide out its content to obtain a primitive polynomial in
K[Y′][T].
Its constant coefficient is a nonzero polynomial in Y'. At p_i
all coefficients have nonnegative valuation and C_s has positive
valuation. Hence this fixed constant coefficient is divisible
by X_i. These linear factors are pairwise nonassociate since
X_j for a different frontier prime has valuation zero at p_i.
There are only finitely many. This proves finiteness of I,
without assuming bounded jumps between neighbouring rows.

## The remaining doubly infinite paths

The infinite vertices form finitely many doubly infinite paths
without merging or branching. Each continues to arbitrarily high
levels by local finiteness, and each crosses s exactly once.
There must be at least one such path. Otherwise all F_{s,t}
would be built from finite trees in K, which contradicts the
[positive expansion in PrefixPaths](PrefixPaths.md#positive-expansion-contradicts-a-fixed-representation)
with cutoff sH in place of H. The proof uses only (2), a prefix
of bounded normalised height with small denominator radical and
finitely many middle rows for each fixed t.

For t≥s off the height set write X_i(t) for the highest row at
or below t on the ith remaining path. Thus X_i(s)=X_i. Then

    C_t = b_t ∏_{i∈I} X_i(t),       b_t/b_s ∈ K*.                      (6)

Indeed on crossing a path step X' = A X−1, the prefix acquires
the factor X'/(A X). Every other new row belongs to K.
Also X_i(t)=A_i(t) X_i−B_i(t) with coefficients in K,
A_i(t)>0 and B_i(t)≥0. In particular

    A_i(t) / X_i(t) ≥ 1/X_i.

The factor b_s has small denominator radical. Its numerator
support at positive-rate primes is made up of finite tree
roots only, distinct from all side roots below X_i. To see this,
a positive-rate prime in that numerator must have its full row
below s. If it receives a payment from a row below s, the
supplier has positive height and the recipient is nonsplit
by (1) and the absence of split payments at comparable scales.
The payment then cancels its full power. If the row is infinite with no such
payment, its retained parent is above s so it belongs to I.
Its entire power has already been removed in b_s.

In fact b_s is approximable by multiplicative factors in K.
Its reduced denominator belongs to U. For the numerator keep
the contributions of rows with b_v≥τH for fixed τ>0.
There are boundedly many. Those with zero relative log base
give members of U, even with partial multiplicity. For the
others just proved to survive, the entire power survives by
unique supply from outside the prefix, or by having no payment
at all from inside. These powers are finite tree roots in K.
The omitted factors cost arbitrarily little normalised height
as τ decreases by regularity. If there are only finitely many
surviving positive-rate primes, the rest cost o(H) in radical
by the same argument. In this case b_s∈K. Otherwise its support
at infinitely many finite tree primes, separate from the M_i,
shows b_s is multiplicatively independent modulo K* from the
M_i outside K. Hence all the latter, together with b_s if
outside K, are algebraically independent over K.

## Two differentiations at the upper cutoff

Let E be K with these finitely many independent approximable
elements adjoined. Suppose some X_i is transcendental over E.
Choose a basis among the X_i over E containing this X_i, and
differentiate with respect to it, keeping the others and E
fixed. Call this ordinary derivative D. It extends uniquely
to algebraic extensions in L.

Formula (5) holds for this basis over E as well. In its proof
one includes the independent approximable generators of E
beside the descendant coordinates. Their cost in the derivative
estimate is zero by the approximation argument in SpineFields.
In particular D X_j∈E for every j, so D² X_j=0. The same holds
for X_j(t) since the affine coefficients are in K. By (6),

    D(D C_t/C_t) = −∑_j (D X_j(t)/X_j(t))².                        (7)

These are squares in a field of real sequences. Their sum has
absolute value at least 1/X_i² by the chosen direction and the
bound for A_i(t). Its rate is at least −2ρ(X_i).

On the other hand the second differential estimate of SpineFields
on this **fixed basis** gives ρ(Df)≤ρ(f)+M throughout the
relative algebraic closure, uniformly in f. Apply this twice to
C_t−1, which has rate at most −t by (2). Since ρ(C_t)=0,
the left side of (7) has rate at most −t+2M for t>0.
Choosing a sufficiently large fixed t is impossible. Thus
every X_i is algebraic over E.

## Differentiation in the remaining directions

If E=K this already contradicts transcendence of the infinite
vertices. Otherwise let D be the logarithmic derivative in any
one of its independent generators, over K. The estimate for
D X_{i,l}/X_{i,l} now costs at most 2ρ(X_{i,l}) since all
basis coordinates are approximable. By (3) and (4),

    D X_i = 0    or    D X_i ∈ M_i U.                                (8)

Indeed the ordinary value D X_{i,l} has normalised height
at most 3ρ(X_{i,l}) and D X_i=P_{i,l} D X_{i,l}.

If the differentiated generator is different from M_i then
D X_i∈M_i U would be a nonzero constant for D. This is
impossible for an algebraic X_i. Take its trace to E divided
by the extension degree. This gives a rational function of the
differentiated generator z whose derivative z d/dz is that
constant. The constant Laurent coefficient at zero of such
a derivative must vanish. Therefore only the derivative in
M_i itself can be nonzero. Since X_i is transcendental over K,
at least one logarithmic partial over K is nonzero (the common
constants in an algebraic extension of a rational function
field are algebraic over the constant field). Thus M_i is among
the independent generators, for every i.

Fix one i and differentiate in M_i. Now D b_t=0 by (6) and
the independence or membership in K of b_s. For j≠i we have
D X_j(t)=0. Hence

    |D C_t/C_t| = |D X_i| A_i(t)/X_i(t) ≥ |D X_i|/X_i.

This has a fixed finite lower rate. But again differentiation
of C_t−1 gives an upper rate at most −t+M, a contradiction.
This excludes the small matching sequence.

## Scope

The conclusion gives a linear matching when the number of odd
prime bases is O(log a), including a prime or dyadic a. It
provides no upper bound inconsistent with such a matching.
The case with m/log a unbounded is also unresolved.

## Local version and verification scope

In fact for each η>0 there is a fixed B such that at most
η log a indices j of the indicated interval lack an odd payment
to a split prime with both b_v and y_q in [H/B,BH]. Otherwise
start with at least η log a failures for factors B tending to
infinity and make the regularity and forest exclusions inside
them, with the discard allowances scaled down using min(η,δ)
in place of δ. All count ratios and limsup choices can still
be made along that subsequence. The rest of the proof uses
only the single selected scale with its exclusions. The same
proof works in any fixed subinterval [α log a,β log a] with
0<α<β<1, with allowances scaled to its length. It needs H
growing faster than log a and a/H→∞.

[Six Lean checks](SpineMatching.lean) cover affine substitution,
normalisation, the sum of squares lower bound, contact accounting,
the rate comparison and a change of coordinates ([axiom report](SpineMatching.log)).
[Finite controls](check_spine_matching.py) include 68 surviving
and 103 cancelled whole powers in the known examples, 12,600
restricted forest and depth combinations, 41,181 affine steps and
1,200 exact second logarithmic derivatives of products
([results](spine_matching.log)). These are local checks only.
The geometric arguments, asymptotic graph selection and assembly
are written mathematics and require independent scrutiny.
