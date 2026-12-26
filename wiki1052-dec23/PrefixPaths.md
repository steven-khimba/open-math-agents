# Large odd payments from the low end of the product

Let n be unitary perfect, X_v=v^e_v its full prime powers,
a=e₂→∞ and m=ω(n)−1. Logs are binary. A supplier v pays q if
q divides X_v+1. A split prime is an odd prime with two or more
suppliers, counting 2. A whole edge goes from an odd supplier to
an odd nonsplit q, so X_q divides X_v+1.

**Claim under the geometric inputs of [PrefixTorus](PrefixTorus.md).**
Assume m≤C₀ log a. Fix 0<δ<1 and a positive integer k. Set
L=log a and call a base q large if log q≥a^(1−δ). At least
one of the following holds, with constants depending on C₀,δ,k.

* There is a matching of size ≫ L from odd suppliers to large
  split primes, with distinct suppliers and distinct targets.
* There are ≥ c L/(k+1) vertex-disjoint paths of k whole edges, with
  every vertex a large odd nonsplit prime.

Here c>0 in the path alternative can be taken independently of
k. The split matching coefficient and the threshold for a may
depend on k. See the uniform argument at the end.

In particular **there is always a matching of size ≫ log a from
odd suppliers to large odd targets** if targets of either kind
are allowed. These conclusions assume no factorisation condition
on a. They apply even to prime a and powers of two. Both alternatives
remain possible. This is a new argument using the positive expansion
from [ForestDensity](ForestDensity.md), which has different hypotheses.

## A stronger local statement

Write b_v=log X_v, y_v=log v and d_v for the number of whole
children of v. Take H=2^j at integer j between (1−δ/2)L and
(1−δ/4)L. For every fixed η>0 there is a fixed B>1 such that
apart from at most ηL of these j, the band [H/B,BH] contains

* b_v and y_q of an odd supplier v paying a split q, or
* all b_v and y_v along a path of k whole edges on odd nonsplit primes.

To deduce the opening claim choose η<δ/8. One of the two kinds
occurs on order L scales. Retain one residue class of indices j
modulo an integer greater than 2 log B to make the bands disjoint.
The first kind gives a matching since supplier heights and target
base logs are separately distinct. Its payments have multiplicity
at most B². The second gives vertex-disjoint paths with every
exponent at most B². All indicated base logs exceed a^(1−δ)
for large a. In particular with a sublinear split matching, the
second kind is forced on all but ηL scales for any fixed η>0,
after adjusting B. Each endpoint of a maximal matching can cover
only O_B(1) bands.

## Choosing the scale

If the local assertion fails, take a sequence with at least ηL
bad indices for band factors B growing to infinity. Since every
nonsplit prime has only one supplier, ∑ d_v≤m. We can choose one
bad H per example with these bounds.

1. For every fixed M≥1 the number of rows with H/M≤b_v≤MH
   and the sum of their d_v are bounded in terms of M.
2. ∑_{b_v≤H} b_v=O(H). The sum over b_v≤τH divided by H tends
   uniformly to zero as τ decreases to zero. The same holds for
   y_v in place of b_v.

Indeed on adding over the j, each row occurs in O(l+1) bands
[2^(−l)H,2^l H] for fixed l≥0. The total of x/H over j
with x≤2^(−l)H is at most 2^(1−l) for x=b_v or y_v.
By Markov, outside fewer than ηL/2 indices one can enforce both
the count including degrees ≤C₁(l+1)^3 and each normalised lower
sum ≤C₁ 2^(−l/2) for every integer l≥0 simultaneously. Choose
C₁ large using summability. In particular H≫log m and a/H→∞.

For every fixed M, all split targets of suppliers with
H/M≤b_v≤MH have y_q<H/B eventually. Indeed y_q≤b_v by the
odd payment bound and the first kind of configuration is absent.
Their total distinct log base is therefore o(H) by item 2.

## The prefix and its denominator

Use the sequence field and U in PrefixTorus for these H. Define

    C = 2 ∏_{odd v, b_v≤H} X_v/(X_v+1).

It has height O(H) by item 2 and m=o(H). Its denominator has log
radical o(H). In fact every outgoing payment to a nonsplit odd
prime cancels, since its whole power is smaller than the supplier
and is in the prefix. The prime 2 costs just one bit. For fixed M the
rows with b_v≥H/M in the prefix have all split targets costing
o(H) by the preceding observation. The lower rows cost at most their total b_v
plus m, so item 2 and then M→∞ prove the assertion.

For each fixed R>1 put

    F_R = ∏_{odd v, H<b_v≤RH} (1+1/X_v).

From ∏(1+1/X_v)=2 including v=2 we have

    0 < C/F_R−1 ≤ 2(m+1) 2^(−RH)                                    (1)

eventually, by bounding one minus the reciprocal product on the
omitted rows by the sum of their reciprocals. The factor at 2
ensures strict inequality. Thus ρ(C/F_R−1)≤−R and ρ(F_R)=0.

## Whole descendants with positive relative log base

Consider any row v with b_v/H tending to a finite positive
limit along the ultrafilter. For each of its bounded number of
whole children w keep it precisely if y_w/H has positive limit.
This rule deliberately uses the **base**, even if the supplier
itself has small base. Retained children have positive relative
log height bounded by that of v, since X_w≤(X_v+1)/2<X_v.
Follow the same rule recursively. There cannot be k+1 retained
edges on a path. Dropping its initial vertex gives k whole edges
on nonsplit primes whose heights and base logs all lie in the
forbidden band eventually, since B→∞. Strict decrease
ensures distinctness. Thus the tree is finite with a fixed shape
along the ultrafilter. At each step item 1 bounds the degree using
a fixed band for that particular vertex. No uniform bound over
all possible trees is needed.

At every vertex in this construction

    X_v+1 = D_v ∏_{w retained child} X_w,       D_v ∈ U.              (2)

Indeed the omitted whole children have total log **base** o(H)
by bounded count. For split primes use the same band
bound as before, since b_v/H has finite positive limit.
The whole residual D_v is an integer of height O(H), regardless
of multiplicities. From the leaves upwards X_v∈k(U).
By item 1 this applies to all factors of F_R for each fixed R.
Thus F_R∈k(U), and (1) with R bigger than twice the limiting
relative height of C forces C algebraic over k(U) by fact 1 of
PrefixTorus. Its denominator bound and fact 2 now give a **fixed**
representation C=∑_{i=1}^s c_i with c_i∈U. The c_i may have either sign.

## Positive expansion contradicts a fixed representation

There is a fixed R₀>1 with a middle row v in F_{R₀} along the
ultrafilter. Otherwise (1) would force ρ(C−1)=−∞, impossible
since C>1 and h(C)=O(H). Fix such a row and let x=lim b_v/H≥1.
Choose an integer j≥1 with −jx distinct from all the finitely
many ρ(c_i). Now fix R>max(R₀,jx+1).

Expand F_R into positive terms of U up to an error of rate ≤−R.
Here are details. Put z_v=1/(X_v+1) for every row in the
finite union of trees involved. Then

    1+1/X_v = 1/(1−z_v),
    z_v = D_v^(−1) ∏_{w retained child} z_w/(1−z_w).

Every z_v has strictly negative rate. For each reciprocal use
the geometric sum from degree 0 to N, with N≥j so large that
(N+1) times the smallest relative height in the finite union
exceeds R. Its absolute error has rate below −R. Substitute
from the leaves upwards. Finite sums and products of bounded
values preserve that error bound, since D_v≥1. No negative
term occurs. The leading term of the expansion of z_v has rate
−x, obtained by using the constant term of each child reciprocal
and the leading term of each child z_w. This follows inductively
from (2). The jth power of that term and the constant terms
from the other outer reciprocals thus give a positive summand
of rate −jx.

Call the finite expanded sum B. By (1), ρ(C−B)≤−R<−jx.
Fact 3 of PrefixTorus requires the rate −jx terms in C−B to
sum to zero. There are none from C and at least one from B,
all with the same sign. This contradiction proves the claim.
All lists and truncations are fixed before the corresponding
height estimate. In particular there is no uniformity requirement
in the dimension of the external Vojta inequality.

## Keeping the starting count independent of the path length

Here is a quantitative refinement of the **proof**, still with
no effective threshold for a. Fix η=δ/16 and enforce the two
scale bounds above outside at most ηL indices, with one constant
C₁ depending only on C₀,δ. Call such indices regular. Take
K≥2 fixed large enough that h(C)≤KH on every regular index
eventually, using ∑_{b_v≤H} b_v≤C₁ H and m=o(H). Set R=3K.

Only the rows with H<b_v≤RH need to be reconstructed. Indeed
if their trees are all finite in the argument above, and all
split payments on comparable scales have small total log radical,
then F_R∈k(U), and (1) with this R is enough for algebraicity.
By [PrefixTorus (3)](PrefixTorus.md#4-each-collected-laurent-term-has-bounded-height)
the finite representation of C can be chosen with every rate
at least −K. Since C>1 and h(C)≤KH, we have ρ(C−1)≥−K.
Thus there is a row of relative log height x≤K in F_R:
if not, the finite product has ρ(F_R−1)<−K, contrary to (1).
Choose j=floor(K/x)+1. Then

    K < jx ≤ K+x ≤ 2K < R.

The same positive expansion gives a contradiction inside this
single range. Neither K nor R depends on k.

Consequently, for each fixed k there is a band factor B≥R such
that every regular index for all sufficiently large a satisfies
one of the following.

1. An odd supplier pays a split prime with b_v and y_q in
   [H/B,BH].
2. A row with H<b_v≤RH starts k+1 whole edges, with each of
   the k+1 subsequent vertices nonsplit and having both b_w
   and y_w in [H/B,BH].

Otherwise take one violating regular index for each increasing B
with a tending to infinity. The absence of 1 suffices for the
prefix denominator and split radical estimates. The absence of
2 bounds the depth of the retained trees starting in F_R by k.
This is exactly the contradiction just proved.

There are at least δL/8 regular indices eventually. If at least
half have 1, use disjoint bands for the matching as before. If
at least half have 2, take a residue class modulo
r=1+ceil(log R) yielding ≥δL/(16r) distinct starting rows in
the disjoint intervals (H,RH]. Their first children are distinct
since each has only one supplier. Dropping the initial edge
therefore gives at least that many different starts of paths of
length k on large nonsplit primes.

The graph of whole edges is a forest, by strict decrease and
indegree at most one. Choose a residue class of the starting
depths modulo k+1. Paths from different vertices at the same
depth are disjoint by unique ancestry. Distinct starting depths
in this class use disjoint depth intervals. This gives the claimed
c=δ/(16r) independent of k.

In particular if the split matching is o(log a), a fixed positive
fraction of log a vertices must begin whole paths of length
tending to infinity sufficiently slowly. Even the packed paths
can jointly occupy at least c log a vertices. The same subtree
may support many overlapping starts. This is compatible with
m=O(log a) and does not exclude long chains.

## Verification scope

For clarity, the local alternative and fixed-length conclusion
only use the stated arithmetic and geometry. [Eight Lean checks](PrefixPaths.lean)
cover height cancellation, decrease, quotient cancellation, the
child substitution, geometric error, positivity, the uniform rate window and depth separation ([axioms](PrefixPaths.log)).
[Finite controls](check_prefix_paths.py) check 237 prefix comparisons
on the five known examples, 9,000 dyadic sums and 70 synthetic
positive expansions through degree 26 including 1,482 positive
multiples, and 1,230 depth-class packings ([results](prefix_paths.log)). The geometric reasoning,
limit arguments and graph conclusions are outside these tests.
