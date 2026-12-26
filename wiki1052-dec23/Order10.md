# More than logarithmically many shared recipients when simple primes are scarce

Let n be unitary perfect. Write m for its number of odd prime bases,
U for the number occurring to exponent one and k for the number of
split odd primes, counting 2 as a possible supplier. Logs are binary.

**Unconditional result for escaping mass.** The
[disjoint groups estimate](#escaping-abundance-forces-many-disjoint-groups-of-suppliers)
below shows that a tail of natural log abundance at least δ above
T forces at least floor(T^α) distinct split primes exceeding T^α,
each with ceil(T^(cδ)) simple suppliers, all suppliers disjoint
and in a single band [X,2X) with X≥T. Here c>0 is absolute and,
as δ decreases to zero, α can be any fixed fraction below one
times ln ln(1/δ)/ln(1/δ).

**Conditional results.** For every fixed ε>0,

    m ≤ (3+ε)U + O_ε(2^(ε k)).                                          (1)

The prime bases, their exponents and the heights of the powers are
unrestricted. In particular with k=O(log m) the simple primes have
asymptotic lower proportion at least one third. With U ≤ (1/3−δ)m for fixed
δ>0 and m growing, even a **matching** from repeated odd suppliers
to split odd targets has maximum size divided by log m tending to
infinity.

A second version using only the product of two lines gives

    m ≤ 4U + O(2^k).                                                 (2)

The results apply to every prefix ordered by full power, counting
globally split targets used by those rows. They hold for a fixed limiting
collection as in [OpenBoundary](OpenBoundary.md), using its open
targets in place of split primes.

Here (1) uses the rational-point truncated Vojta inequality specified
in [SaturatedPaths](SaturatedPaths.md#result) on products of lines
and on curves. The stated inputs are external. The deductions are
written proofs for review, without formal verification of the geometry.

**A consequence for tight limits.** With the additional geometric
argument of [SpineMatching](SpineMatching.md), a tight fixed limit
with finitely many open targets satisfies

    U(T) / log log T → ∞.

This also holds for sparse growing sets of open targets as detailed
below. In fact there is an obstruction for arbitrary finite odd
collections approaching two, measured just by their own error and
the maximum matching to open primes. The weaker leading coefficient
one below does not require the SpineMatching argument.

## A uniform bound from a product of marked lines

For each integer r≥2 and fixed γ>0 there is an absolute bound
depending only on r and γ for the cardinality of any set of
distinct integers X≥2 with the following property. For every r
distinct entries X₁,…,X_r in the set one has

    log rad(∏ X_i(X_i+1)) ≤ (1−γ) Σ log X_i + O_r(1).                (3)

Here the additive allowance is prescribed in advance and may enter
the bound. It is enough that the property hold for all orderings.

Indeed on each projective line mark 0,−1,∞ and take the reduced sum
of their inverse images on the product. This is a normal crossings
divisor over the rationals. The log canonical divisor has degree one
in each variable. The truncated count at finite primes of a tuple of
integers is at most the left side of (3) plus O_r(1), since each
prime is counted once. The rational-point inequality with error
γ/2 and ample bundle of multidegree (1,…,1) therefore puts all such
tuples outside a bounded height range in a fixed proper closed set.
Enlarge that set by the finitely many bounded tuples.

On the affine chart choose a nonzero polynomial vanishing there.
Multiply by ∏_(i<j)(x_i−x_j). The result vanishes on the **entire**
Cartesian power of the original set, including tuples with repeated
entries. The univariate root bound applied successively in each
variable bounds the set size by the largest individual degree of
this fixed nonzero polynomial. In particular no uniformity of
exceptional loci over a varying list of primes is required.

## Repeated powers with a substantial payment to prescribed primes

Fix c>0. For a finite set S of s rational primes count the distinct
prime powers X=p^e, e≥2, with both properties below.

* Every prime outside S in X+1 has valuation at least two.
* The part Z_X of X+1 supported on S has log Z_X ≥ c log X.

Then for every fixed ε>0 their count is

    O_(c,ε)(2^(εs)).                                                 (4)

The set S may move and may contain 2. The count makes no use of
the restrictions on incoming payments.

To see this take 0<α<1/2 and put l=ceil(αs), treating empty S
separately as there are then no such powers. Group the rows by
the l largest prime factors in S of X+1, counting each prime once.
If there are fewer use their entire list. Write H_i=log X_i.
For any r members of one group the union of their S supports has
log product at most

    (1+1/α)(min_i H_i+1).                                        (4a)

Indeed the common list is supported on the smallest successor.
When its length is l, each outside prime has log at most
(min_i H_i+1)/l. There are at most s such primes.

For each i the base p_i costs at most H_i/2 in log radical.
The part of X_i+1 outside S costs at most
((1−c)H_i+1)/2. The S primes together cost (4a) for the entire tuple.
Thus for r≥4(1+1/α)/c the tuple satisfies (3) with γ=c/4,
assuming 0<c≤1 as is sufficient. The per-group count is bounded
solely in terms of c and α. The number of groups is at most
Σ_(j≤l) binom(s,j). For α sufficiently small depending on ε
this is O_ε(2^(εs)), by the binomial theorem applied with
weight α/(1−α), or the usual binary entropy bound. The ceiling
changes the estimate by a constant depending on α. This proves (4).

## Two successive rows with few valuation-one primes

For any positive integer z let W(z) be the product of primes
occurring to exponent exactly one in z. We claim that for every
fixed θ>0 there exist c>0 and H₀ such that the following is
impossible for powers X,Y of distinct primes of exponents at least
two,

    H=log X ≥ H₀,      θH≤log Y≤H,       Y divides X+1,
    log W(X+1)≤cH,     log W(Y+1)≤c log Y.                        (5)

This needs the curve and two-line inputs but no number-field abc.

Suppose otherwise and take a sequence with H tending to infinity
and both W logarithms o(H). The elementary inequality
rad(z)²≤W(z)·z and rational abc at each successor imply both
exponents equal two eventually. Indeed for exponent at least
three the total log radical would be at most (5/6+o(1)) times
the height. Write X=p² and Y=q². Use the
[generic-sequence convention](VojtaTwoSteps.md#working-with-generic-sequences)
with a nonprincipal ultrafilter. Each fixed rational-point height
inequality is used with error o(H) by taking its fixed positive
error arbitrarily small. All heights on the fixed models below
are O(H) by rational expressions on an affine chart.

If p,q are algebraically independent over the rationals, mark
0,∞ and the two roots of x²+1 on each line. On the product the
log canonical height is 2 log p+2 log q+O(1). Since q divides
p²+1 it need not be counted separately. Truncated count is at most

    log p + log rad(p²+1) + log rad(q²+1) + O(1)
        ≤ 2 log p + log q + o(H).

This contradicts log q≥θH/2.

Consider therefore a fixed smooth projective curve over the rationals
with function field generated by p,q. Its functions P,Q specialise
to these prime values. Both are nonconstant. There are infinitely
many rational points on the model since the sequence lifts on an
open subset. The curve is geometrically integral, since an element
of the rational ultraproduct algebraic over the rationals is constant.
Mark the reduced union of the poles of P,Q. Integrality makes its
finite truncated count O(1) by spreading the two maps out away from
fixed bad primes. Thus 2g−2+s≤0 where g is the genus and s≥1 is
the number of geometric poles in the union. Here a positive-degree
divisor has height bounded below by a positive multiple of H up to
O(1), by comparison with a sufficiently small rational multiple
of the pole divisor of P. It follows that the curve is a projective
line over the rationals, and s is one or two.

Two rational poles are impossible. Choose their positions to be
zero and infinity. A Laurent polynomial with a pole at infinity
and integral values at rational parameters forces the denominators
of the parameters to be bounded. Indeed multiply its equation to
the integer value by a fixed denominator and a power of the
parameter to obtain an integer polynomial of fixed leading
coefficient. The rational root theorem applies. A pole at zero
gives the same bound on denominators of the reciprocals, which
would leave only finitely many parameters.

For either function F=P,Q write d=deg F and z for its value.
If s=2 the two poles must be conjugate, so F has both poles.
If s=1 it has that unique pole. In either case let b be the
number of distinct geometric roots of F²+1. The map F of
degree d has total ramification 2d−2. Its fibres over ∞, i and
−i use (d−s)+(2d−b) of that ramification, so

    b ≥ d+2−s.

On the other hand mark those same three fibres, reduced. On the
parameter line, with rational parameter t, the log canonical
height is (s+b−2)h(t)+O(1). The finite count is at most
log rad(z²+1)+O(1) ≤ log z+o(H)=d h(t)+o(H), where h denotes
rational logarithmic height. As h(t) is comparable with H,
we have equality b=d+2−s. In particular there is no ramification
outside the three indicated fibres.

If s=1 choose the pole to be infinity. Both P and Q are rational
polynomials. Their derivatives have no real roots because their
finite critical values can only be i or −i. Thus Q has odd degree
and has a real root. Moreover Q must be irreducible over the
rationals. The rational parameters have bounded denominators by
the same leading coefficient argument, and their absolute values
grow. A factorisation into two nonconstant rational polynomials
would give a product of two rational numbers with bounded
denominators and both absolute values growing. Such a product
cannot be prime, by clearing the bounded denominators. Since
q divides p²+1, the polynomials Q and P²+1 have a common factor.
Otherwise a fixed rational polynomial Bézout identity evaluated at
these parameters, with bounded denominators cleared, bounds q.
Irreducibility then makes Q divide P²+1, impossible at its real
root.

Suppose s=2. Here b=d. Every geometric root of F²+1 has
multiplicity at least two. To see this, let E be the reduced
divisor of its simple roots. The truncated count of E is at
most half its height plus o(H). Indeed at good primes with
contact multiplicity at least two this follows by counting one
copy only, and the remaining good primes divide W(z²+1).
At a good prime the simple-root divisor and all other zero and
pole components are disjoint, and the local multiplicity is the
order of z²+1 there. Fixed bad primes contribute O(1) to the
count. For all other roots the count is bounded by the height
of their reduced divisor plus O(1). These height upper bounds
also follow by evaluating fixed homogeneous polynomials at
coprime numerator and denominator of t. Summing with the bounded
pole count now gives

    d h(t) ≤ (d−deg(E)/2)h(t)+o(H).

Hence E is empty. The total zero multiplicity is 2d on d points,
so all multiplicities are two. The poles of F²+1 also have even
multiplicities. Consequently F²+1 is a fixed rational constant
times a square in the rational function field, by factoring over
the rationals. The squarefree part of z²+1 is therefore fixed.
It is twice an odd number. The [negative Pell descent](PellSupply.md#parity-labels-and-negative-pell-descent)
excludes any fixed label greater than two along a growing sequence
of distinct prime bases. Applying this to P and Q gives label two
at both. But [Order8](Order8.md#the-exceptional-pell-label) proves
that the successor of a label-two row cannot have as odd divisor
the base of another label-two row. This contradicts q dividing
p²+1 and finishes (5).

## The forest of repeated rows

Use the [closed-child setup of Order8](Order8.md). For an odd row
X call an odd target q closed if exactly one odd supplier pays all
of its required power Y=q^ν_q(X+1) and Y is itself a row. Other
odd targets are open. One may declare additional targets open.
For the odd rows of a unitary perfect number take precisely the
split targets among their odd outputs. Every closed child satisfies
Y≤(X+1)/2<X, so any prefix contains all its closed children.

Fix an integer K≥3. Take θ=1/(2K) in (5), decreasing c below 1/4
if necessary. Draw all closed edges between repeated rows in the
prefix. This is a finite forest with indegree at most one. Set S
equal to 2 together with all k open targets used by the prefix.
Mark a repeated row if its log height is below H₀, if it has a
simple closed child or if it satisfies both conditions of (4).
Write b for the number marked. By uniqueness of the parent at
every simple closed child,

    b ≤ U + O_(K,ε)(2^(εk)).

At every unmarked row X all primes of valuation one in X+1 belong
to S, and log W(X+1)≤log Z_X<c log X. In particular all closed
children are repeated and their total log height exceeds
(1−c)log X. Every leaf is marked. If an unmarked row has at most
K children, one child has log height at least θ log X. That child
must be marked by (5). By unique parenthood at most b unmarked
rows can make such a selection. The number of rows with more than
K children is at most b/K, since in a forest the sum of outdegrees
minus one over nonleaves is at most the number of leaves. Thus

    m ≤ U+(2+1/K)b.

Choosing K≥1/ε proves (1).

## A matching, even after removing a list of targets

Keep K fixed independently of ε. Take a maximum matching of
size h from the marked rows **without
a simple closed child** to their odd open recipients. Every unmatched
such row uses only 2 and the h matched recipients apart from its
closed children. Above the fixed small-height exceptions, its
payment to this smaller set still has the same size, and the
remaining primes still have valuation at least two. Thus (4) gives

    m ≤ (3+1/K)U + (2+1/K)h + O_(K,ε)(2^(εh)).                     (6)

More generally erase in advance any j open targets and form the
matching to the rest. The same proof replaces h in the exponent
by h+j. Fix K so that (3+1/K)(1/3−δ)<1. Therefore when
U≤(1/3−δ)m, even after removing any
O(log m) open targets, h/log m tends to infinity. Otherwise fix
a subsequence bounding (h+j)/log m and choose a sufficiently small
fixed ε in (6). The right side would be at most (1−c_δ)m+o(m)
for a positive c_δ.

Apart from the bounded small-height exceptions, each selected
supplier is repeated, sends at least a fixed fraction c of its log
height to 2 and open primes together, and has no simple closed
child. The particular matched edge need not carry that fraction.

## An alternative using only the product of two lines

For a positive integer z let W(z) be the product of the primes
occurring to exponent exactly one in z. Fix any squarefree W.
For distinct prime powers X=p^e with e≥3 and W(X+1)=W the count
is bounded by an absolute constant, independent of W. Indeed,
for every two of them X,Y all primes in (X+1)(Y+1) occur at
least twice. Consequently

    log rad(XY(X+1)(Y+1))
        ≤ (1/3+1/2)(log X+log Y) + 1.

Apply (3) with r=2 and γ=1/6. This argument does not require the
exponents to agree or even to be bounded.

In the notation of Order8 let V count odd exponents at least three,
and A,C₂ the even rows with squarefree label greater than two or
equal to two, respectively. Every V row without a simple closed
child has W(X+1) supported on S, so there are O(2^k) such rows.
Every other V row selects a simple closed child. The elementary
Pell argument of Order8 lets all but 2^k−1 rows of A select an
odd-exponent closed child, and all but k rows of C₂ select an A
child. Every selected target has a unique parent. Therefore

    V ≤ U+O(2^k),        A+V ≤ U+V+O(2^k),        C₂ ≤ A+k.

Adding proves (2). In this argument a matching to open recipients
from the exceptional V, A and C₂ rows also suffices in place of k,
at cost O(h) extra rows. More explicitly take the rows of V without
a simple closed child, A without an odd-exponent closed child and
C₂ without an A child. Match these to open recipients. Each
unmatched exceptional row uses only matched open recipients in
addition to 2 and its closed children. Applying the same three
exception bounds with h in place of k yields m≤4U+O(2^h).

## Abundance of an arbitrary finite collection

Consider any finite collection of odd prime powers as in the
closed-child setup. It need not occur in a unitary perfect number.
Let h now be the maximum size of a matching from **all** rows to
their open recipients. Suppose

    1+R = 2 / ∏_X (1+1/X) > 1,      L = log log(1/R) → ∞.

If h=O(log L), then under the inputs of (1),

    U ≥ (1−o(1)) L.                                                 (7)

With the additional geometric arguments of
[SpineMatching](SpineMatching.md) and its dependencies,

    U / L → ∞.                                                      (8)

There is no bound on the number, size or exponents of the primes
in the collection. There is also no bound on open recipients
paid by the few matched suppliers. One can equivalently start
with a list of O(log L) exceptional suppliers and O(log L) open
primes covering all payments to open primes, as is immediate
from maximality of the matching.

For both proofs it suffices to consider a subsequence U=O(L).
Then m=O(L) by (6), since its matching size is at most h and
we may take ε sufficiently small. Fix the list of h matched
suppliers and h matched targets. Every other supplier uses only
matched open targets in addition to 2 and its closed children.

### The linear estimate

Repeat the [linear weight proof](Order9.md#using-only-rational-abc)
with no binary row. Stop at height B=log(1/R). Process powers X
up to that height in increasing order and insert events at the
values of the matched open primes up to that cutoff as well.
Break any ties by processing the prime event first. Let
J=1+∑ log q for these events seen so far. Keep as active rows
those whose unique closed parent has yet to appear or which
have no such parent. If A is their product, the prefix abundance
equals P/A with P an integer, by cancellation. In particular P
is supported on 2 and the matched primes seen, together with the
prime factors of the successors of the exceptional suppliers
already seen.

For Y take the smaller of the next row and 1/R, using 1/R if
the rows are exhausted. The omitted factors and R give

    1 ≤ 2A−P ≤ 2(m+1)A/Y.

Indeed the prefix abundance is two divided by 1+R and each
omitted factor. The loss is at most twice the sum of R and
the omitted reciprocals. Hence as in Order9 (6), for small η>0,

    log Y ≤ ∑_active w_X + J + E + O_η(log(2m+2)),

where w_X=(1/e+η)log X for X=p^e, and E sums 2 log X over all
exceptional suppliers processed, whether still active or not.
This covers their full successor radicals. Put

    Z=∑_active w_X + E + (J + C_η log(2m+2))/η,

choosing C_η sufficiently large. Thus log Y≤Z. A prime event
increases Z by a factor at most 1+1/η, since its value is
at most Y when processed. An exceptional supplier costs a factor
at most five. An ordinary simple insertion costs a factor at
most 2+η. At an ordinary repeated insertion, let W be the sum of
the weights of the closed children. Applying rational abc to
X+1 gives

    (1−1/e−η) log X ≤ W + J + O_η(1) ≤ W + η Z.

Since e≥2, w_X≤((1/2+η)/(1/2−η))(W+ηZ). The children are removed
so the growth factor is at most 1+O(η). Finally Y=1/R and
log Y=B. Taking logs gives

    L ≤ U + O(ηm) + O_η(h+1+log(m+1)).

Letting η decrease proves (7).

### Using the geometric argument at intermediate scales

Here are the changes required to use SpineMatching. In its
selection use L in place of log a, m=O(L) as above, and integer
j in [L/4,L/2] with H=2^j. Discard any j for which the log power
of an exceptional supplier or log base of a matched open target
lies in [H/L²,L²H]. This costs O((log L)²)=o(L) indices. Thus
each row of finite positive relative height pays only open primes
of total distinct log base o(H). Indeed it is not exceptional,
and its at most h different open primes have log at most H/L².

All other scale selections there use only the finite forests of
closed edges, m=O(L) and the positive proportion of available
indices. In particular all closed children are in the collection
and their total indegree is at most m. The two regularity bounds
of [PrefixPaths](PrefixPaths.md#choosing-the-scale) apply to
these rows and their bases. Every retained edge is a closed
payment at a prime of positive relative log base. Thus the
factorisations and the infinite-path selection of SpineMatching
are unchanged.

For fixed t>0 off the relative heights let

    C_t = 2 ∏_(log X≤tH) X/(X+1).

It has height O_t(H), and the reduced denominator has log
radical o(H). Every closed payment cancels. The matched targets
used below tH cost at most h H/L² in log radical, and all
exceptional suppliers below tH together cost at most
h(1+H/L²) for their successors. Moreover

    0 < C_t−1 ≤ 2(R + m 2^(−tH)),

so the upper relative log rate is at most −t since B/H tends
to infinity. This is precisely the approximation needed in
[SpineMatching (2)](SpineMatching.md#the-paths-crossing-one-cutoff).
The strict inequality now follows from R>0.

The support tests there are also unchanged. At positive base
rate an incoming payment from below tH must come from a visible
row and be closed. If no such payment occurs the entire power in
the numerator survives. Distinct multipliers along a path still
have no factors from a different vertex's uniquely supplied
prime unless they belong to the designated parent. Finally the
sum of all log(1+1/X) is below one, the bound used to approximate
products of multipliers. These observations supply the hypotheses
from the cutoff onward in SpineMatching, including its argument
when no infinite path survives. Its differential contradiction
therefore rules out the subsequence U=O(L), proving (8) conditional
on that argument.

## Reciprocal tails when the open support grows

For a finite or infinite collection write h(T) for the maximum
size of a matching from rows up to T to their open recipients,
and k(T) for the number of distinct open targets used by those
rows. In particular h(T)≤k(T). For every fixed
0<δ<1, if for all sufficiently large Z

    log(3+h(Z)) ≤ C (log Z)^(1−δ),                                  (9)

then for a constant c>0 depending on C and δ,

    ∑_(X>T) 1/X ≤ 2^(−c (log T)^δ)                                (10)

for all sufficiently large T. This step is elementary.

Indeed choose one closed child per row that has any, inside the
prefix up to Z. Fix a maximum matching there. Except for at
most h(Z) matched suppliers, the resulting chains have minima
Y with Y+1 supported on S, the set of matched open targets
together with 2. On ascending one step, X−1 at least doubles.
Thus uniformly for
1/2≤σ<1,

    ∑_(X≤Z) X^(−σ) ≪ ∏_(q in S) (1−q^(−σ))^(−1)
                     + ∑_(i≤h(Z)) i^(−σ).

Distinct minima have distinct successors and the exceptional
minima are distinct integers. Put s=|S|=1+h(Z) and
σ=1−1/(2 log(2s)). The last sum is O(1+log s), and the
logarithm of the product is
O(1+∑_(q in S) q^(−σ))=O(1+log log(3s)). For q>s their total
cost is at most s^(1−σ)=O(1). For q≤s we have q^(−σ)≤2/q.
The elementary bound ∑_(q≤s)1/q≪1+log log(3s) follows, for
example, by using τ=1+1/log(2s) and bounding
∏_(q≤s)(1−q^(−τ))^(−1) by 1+1/(τ−1) via the integral test.

For Z/2<X≤Z multiply the power sum by (Z/2)^(σ−1).
Under (9) its resulting bound is 2^(−c₁(log Z)^δ), since
log log(3s)=O(1+log log Z). Summing over dyadic intervals
and decreasing c₁ gives (10).

In a tight fixed limit with product two and (9), take any
sequence T→∞ with a maximum matching of size O(log log log T)
from rows up to T to their open recipients. The odd prefix is
strictly below two since the full collection is infinite. Its R
is at most twice the reciprocal tail, so L≥δ log log T+O(1).
Consequently (8) gives

    U(T) / log log T → ∞.

In particular this holds on every sufficiently large cutoff
when h(T)=O(log log log T). The weaker conclusion from (7)
then gives U(T)≥(1−o(1))log log T directly, by applying (9)
for every fixed δ<1. The same deductions hold for sequences
of unitary perfect numbers at cutoffs T≤2^a, a=ν₂(n), if (9)
holds uniformly for Z≥T and the matching bound holds at T.
The omitted binary term adds at most 1/T to the reciprocal sum.

## Escaping abundance forces many disjoint groups of suppliers

This result is independent of the Vojta and geometric inputs.
Use natural logarithms in this section only. Fix 0<λ<1. For
all sufficiently small fixed δ>0 put

    α = (1−λ) log log(1/δ) / log(1/δ).

There is an absolute c>0 with the following property for all
sufficiently large T. Suppose a collection of odd prime powers
on distinct bases satisfies

    ∑_(X_p≥T) log(1+1/X_p) ≥ δ.

Then in some one band [X,2X) with X≥T there are at least
floor(T^α) **distinct** primes q>T^α each dividing p+1 for at
least ceil(T^(cδ)) different simple rows p in that band, with
all these groups of suppliers mutually disjoint. The primes q
may lie outside the collection in this general assertion. For
unitary perfect n they are split primes of exponent at least
ceil(T^(cδ)), and in a limiting collection they are open.

Thus the exponent guaranteed for the number of large common
targets decreases much more slowly than δ as δ tends to zero.
This complements the reciprocal-weight restriction of
[CommonSupply](CommonSupply.md#a-global-bound-using-only-primes-with-many-distinct-suppliers).
The proof uses an upper sieve and an estimate for smooth shifted
primes, and holds for arbitrary choices of the simple rows.

### A bound for smooth successors

Let X≥T, a₀=(1−λ/2) log log(1/δ)/log(1/δ),

    u = √(log X / log T) / a₀,        y = X^(1/u).

Fix 0<η<λ/8. The number of primes p in [X,2X) with all factors
of p+1 at most y is at most

    O_η(X/log X) exp(−(1−2η)u log u + C u)                           (11)

for an absolute C. Take δ small so 1/u≤η. Put t=log u/log y,
which is positive and at most 1/4 uniformly when T is large.
Define the multiplicative function g by g(1)=1 and
g(r^j)=r^(jt)−r^((j−1)t) for prime r. For each such p there is
a divisor D of p+1 between X^(1−2η) and X^(1−η), by multiplying
prime factors until the lower bound is reached. Hence

    ∑_(d|p+1, d≤X^(1−η), P⁺(d)≤y) g(d)
        ≥ ∑_(d|D) g(d) = D^t ≥ exp((1−2η)u log u).

Here P⁺ denotes largest prime factor, with P⁺(1)=1. For a fixed
d in that range the number of primes p≡−1 modulo d is at most
O_η(X/(φ(d) log X)), by the one-class upper sieve on (p+1)/d.
Specifically sieve to a fixed small power of 2X/d, ignoring
primes dividing d. This costs a factor at most d/φ(d) relative
to the one-class bound, and the square-root error is absorbed.
For this and the two-class use below see the
[local upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors).

By multiplicativity and positivity,

    ∑_(P⁺(d)≤y) g(d)/φ(d)
        = ∏_(r≤y) (1+(r^t−1)/((r−1)(1−r^(t−1))))
        ≤ exp(C ∑_(r≤y) (r^t−1)/r)
        ≤ exp(C' y^t) = exp(C' u).

The last step follows from r^t−1≤t r^t log r and the elementary
Chebyshev estimate ∑_(r≤z) log r ≪ z by partial summation.
This proves (11).

Sum the resulting reciprocal bound over X=2^j T, j≥0.
Writing v=log X/log T, the sum is bounded by an absolute
multiple (depending on η) of the integral with measure dv/v
on v≥1, plus the first term, since the integrand decreases.
With u=√v/a₀ this is

    O_η(exp(−(1−2η)a₀^(−1)log(1/a₀)+O(1/a₀))) = o_λ(δ)

as δ decreases. Indeed (1−2η)/(1−λ/2)>1. The bound is uniform
for sufficiently large T depending on the fixed parameters.

### Selecting disjoint suppliers

Put M=ceil(T^(cδ)) and z=X/(M(log X)^3). For cδ<1/10 and small
δ we have y<z. The primes p in the band such that p+1 has a
prime factor q>z have total reciprocal weight

    ≪ (log(2M)+log log X)/(log X)^2.

Indeed write p=dq−1 with d≤3M(log X)^3. The two-class sieve
on q up to 2X/d gives O(X/(φ(d)(log X)^2)) possibilities for
each d. Both primes exceed the sieve cutoff, and ignoring
the second residue at primes dividing d costs at most d/φ(d)
relative to the bound with both residues, up to an absolute
constant from the convergent product of factors 1+O(1/r²).
The square-root errors are absorbed since d≤X^(1/4).
Now ∑_(d≤D) 1/φ(d)≪log(2D), by expanding
d/φ(d)=∑_(l|d) μ²(l)/φ(l) and summing the convergent series
∑ 1/(lφ(l)). This proves the bound. Summing over bands costs
at most C₀ cδ+o_T(1) with absolute C₀. Fix c so this is below
δ/4 for large T.

Assume that in each band a maximal collection of disjoint
groups, each with M suppliers and a different centre prime
y<q≤z dividing all their successors, has fewer than T^α
groups. Remove all the selected suppliers and all suppliers
paying a selected centre. There are at most

    M T^α + 3X T^α / y

such removals by counting multiples. The first term contributes
o_T(1) in total reciprocal weight. The same holds for the second
since log y=a₀√(log X log T) and a₀>α. Indeed the sum of 1/y
over the bands is O_(a₀)(T^(−a₀)) by integral comparison.

Each remaining centre y<q≤z now has fewer than M suppliers,
by maximality. Thus at most Mz=X/(log X)^3 remaining suppliers
have such a factor at all. The reciprocal cost sums to o_T(1).
Every simple row still unaccounted for has smooth successor
as in (11), costing less than δ/4 for sufficiently small δ.
The repeated rows have reciprocal sum O(1/√T), by separating
bases below √T from the larger bases. This contradicts the
hypothesis, since log(1+1/X_p)≤1/X_p. Finally y≥T^a₀>T^α,
so the centres found have the claimed size.

## Local check

For K=3 an exact enumeration of all 5,913 forests on one through
seven ordered vertices, each vertex having either one parent
of larger index or none, tested 41,734 markings satisfying the
leaf and small-degree rules. Every marking satisfied the two
counts of unmarked parents and the resulting bound 3N≤7b for
the repeated forest of N vertices. This is a finite check of the
combinatorics only.

## Scope

The estimates permit arbitrary growth of the number of split
primes, and a positive proportion of simple rows can account for
all the required row counts. Unrestricted finiteness is unresolved.
