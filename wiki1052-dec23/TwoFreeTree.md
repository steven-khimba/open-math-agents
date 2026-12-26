# Deleting two steps from each branching tree

Use the notation and trees of [FreeTree](FreeTree.md). In each
tree delete up to two binary step sizes of our choice, in particular
the largest two. Keep all payments U_v from its odd rows to primes
with multiple suppliers. The logarithm is binary. For β=0.36937 put

    Z_i = ∑_{v in tree i} (log U_v)^β + ∑_{undeleted t_v≥9} t_v^β,
    Z = ∑ Z_i,       W_i = 1+Z_i.

Let m count trees with Z_i=0 and exactly two steps of size ≥9.
Both such steps must have been deleted. In particular these trees
make no payments to split primes, although their own seed may have
extra supply.

**Result.** For any fixed δ>0, take any subfamily carrying at least
δa bits of the seed Y=2^a+1 and compute Z,m just on it. For each
fixed ε>0 and sufficiently large a, at least one of the following holds.

* Z ≥ a^(β/2−ε).
* m ≥ a^(1/4−ε).

In particular, one may take 0.18468 and 0.24999 respectively.
This includes the family of all seeds. There is no cap on branching
or on the deleted steps. For example, with bounded total log of
odd split payments, either at least a^0.24999 separate trees contain
two large steps, or the steps after the largest two per tree have
total cost ≫ a^0.18468. This does not bound a in either alternative.

The proof uses the same external analytic inputs as FreeTree and
the [sparse seed lemma](SparseSeed.md). Only the abc-free version for at most five
terms is needed. The result is a written implication of
the stated inputs.

## Reducing to three exponents

Write M for the seed payment and P for the full power at the root
of one tree. We show for every fixed η>0 and some J=J(η),

    log M ≪_η a^(3/4) [W_i^((2+η)/(4β)) + (log(2a))^J].          (1)

With at most one deletion this follows from the first payment
estimate in FreeTree and log M≤a+1, by separating W_i≤a^β from
larger W_i. Take two distinct deleted vertices with costs t,s.

Use the union of a path from the root to each deleted vertex.
If the vertices are comparable, this is a single path. Otherwise
it is two lower paths meeting at a join, then one path to the root.
We read upwards. Outside this union all subtrees are intact, with
no deletion. The proof of [the side-tree estimate](FreeTree.md#charging-the-side-trees)
applies verbatim with these side roots. Thus on the union, with
d_v the odd output excluding all children in the union, we have

    ∑ (log d_v)^β + ∑_{undeleted t_v≥9} t_v^β ≪ W_i.

The bottom inputs are 1. Unary maps are y ↦ 2^g d y−1 and the
join is (y,y') ↦ 2^g d y y'−1. A join cannot itself be a deleted
vertex in the incomparable case. Its cost g+log d is O(E) where
E=W_i^(1/β). All undeleted unary nonunit steps have sum of costs
to the power β bounded by O(W_i), by cutting at d>1 and g≥9,
at the join and at the deletions and applying the finite path
bound of [EightSteps](EightSteps.md) on the remaining stretches.

On each uninterrupted unary piece between the deletions or
above them, set aside one longest long run of unit steps if one
exists. The [gap argument](FreeStep.md#1-bounding-the-gaps-between-runs)
bounds the rest of each piece by O(E), using the one-sided estimate
on both sides of that run. There are at most three such pieces.
An empty piece or one without a long run has no run set aside.

In the comparable case the run between the two deletions has
input z with z−1=F 2^t−G, for positive integers F,G of log O(E),
where t is the lower deleted step. In the incomparable case the
same holds separately for each run below the join, with t or s.
This follows by composing the unary maps from the lower end
through the deletion and the O(E) intervening cost. Each of these
runs has length O_η(E^(2+η)+(log(2a))^J) by
[DenseDivisibility](DenseDivisibility.md#application-to-chains-of-odd-prime-powers).
Indeed use the ordinary run modulus if the deleted step is O(E),
and otherwise remove powers of two from F and G as in FreeStep.

Let h be the set-aside run above the higher deletion or the join,
or zero if absent. We have t+s+h≤a+1. All other costs, including
the odd factors at the deletions, have sum

    O_η(B),      B=E^(2+η)+(log(2a))^J.                           (2)

The use of J here and below allows increasing a fixed log power.

## Approximation

Suppose log M/(a^(3/4) B^(1/4)) tends to infinity along a sequence.
Then B=o(a). Put L=⌊(a/B)^(1/4)⌋. Pigeonhole L³+1 multiples of
(t,s,h)/a in L³ cubes to get 1≤Δ≤L³ and nonnegative i,j,k with

    D=a/Δ,      |t−Di|, |s−Dj|, |h−Dk| ≤ D/L.

Thus D≥BL and D≥a^(1/4). Form the polynomial G by replacing
2^t,2^s,2^h by 2^t x^i,2^s x^j,2^h x^k in the tree expression,
using the run map z ↦ 1+2^h(z−1). In particular G(1)=P.
The expression is multilinear in these three quantities with
integer coefficients of log absolute size O(B). This follows by
composition, since a block of other unary maps has form U y−v,
0≤v<U with log U bounded by its cost, and we multiply disjoint
blocks only once. There are at most eight terms.

For each resulting index r each contributing term has power
of two with exponent Dr+O(D/L). Factor out the least of these
powers before adding coefficients of equal index. Consequently
the bound called B in SparseSeed can be taken to be

    B' = O(B+D/L+log(2Δ)) = o(D),      ΔB' = O(a/L)=o(log M).

Here ΔB≤L³ B≤a/L and Δ log(2Δ)=O(a/L), increasing J in (2)
to at least 1. The constant term cannot vanish by oddness of P.
The degree is O(Δ). The sharper term count is at most five.
Indeed two successive step multipliers give a leading term
minus a term from the second multiplier minus a constant. Two
parallel multipliers give at most four terms from the product.
The final run and tail multiply by a monomial and add a constant.

Let C₀ be the positive content of G. Apply SparseSeed to G/C₀
with the adjusted payment there. We first rule out the four-term
exception. If k>0 then G(0)>0 since the remaining tail has the
form V y−w with w<V. There is a negative coefficient whenever
a step index is positive, as detailed below. If k=0, four terms
are possible only with two incomparable positive-index steps.
In this case G(0)>0 since each branch at zero gives a negative
integer, the join gives a positive integer and the succeeding
ordinary maps preserve positivity. The mixed terms are negative.
Thus four terms with positive constant and all coefficients
positive never occur. It follows that

    F(y)=G(2^(−D)y)/C₀

is monic, reciprocal and positive for y≥0, with constant 1 and
nonzero coefficients of absolute value at least one.

## Excluding all polynomial shapes

A deleted step with index zero has cost at most D/L. Treat it
as an ordinary map, leaving the polynomial unchanged. All costs
outside the remaining variables now total o(D).
If both step indices are zero, the input z to the last run has
log O(B+D/L)=o(D). The common prime modulus of a long run gives
h=O(1+log z)=o(D), so k=0 too. This contradicts log M≫a/L
since in this case log P=O(B+D/L)=O(a/L).

If k=0, we incorporate the run as ordinary unary steps. There is
at least one remaining variable step. At some positive real x a
lowest such step gives zero, being a positive multiple of x^i
minus one. In the comparable case every later map preserves
nonpositivity. In the incomparable case choose a branch with a
variable and take x where its value just before the join vanishes,
which exists since it has form A 2^t x^i−c with A,c>0. The join
then gives −1. In either case G(1)>0 forces a positive real root,
impossible.

Suppose k>0. The final maps after the run have form V y−w with
0≤w<V. Hence

    G(x)=V 2^h x^k (z(x)−1)+V−w,          V−w=C₀.               (3)

Here z(x) is the polynomial for the input to the run. With just
one variable step remaining we have z(x)−1=A 2^t x^i−C,
where A,C are positive integers of log o(D), relabelling if needed.
This includes a constant branch folded into a multiplier. Monicity
of F gives VA/C₀ a power of two. The middle coefficient of F is
negative, and its magnitude is less than 2 since F(1)>0.
The odd-part bound applied after division by C₀ implies VC/C₀
is a power of two too. Here C₀ is odd and divides both VA and VC.
By reciprocity i=k, so t/h→1. Apart from primes of C, every odd prime dividing z(1)−1
therefore divides 2^m−1 for one integer m=t+log A−log C ∼ h.
Discarding primes of C costs o(h/log h) such primes, by log C=o(h)
and the factorial lower bound on a product of distinct primes.
For ≫h/log h primes q the run forces q−1 to divide m by
[AllRuns](AllRuns.md#uniform-modulus-by-excluding-two-squares),
contradicting τ(m)≤2√m.

For two positive step indices on the same path we have

    z(x)−1 = A 2^(t+s) x^(i+j) − C 2^s x^j − R

with A,C,R positive integers, by composing maps with negative
constant shifts. The two negative coefficients of F have distinct
indices, and each has magnitude at least 1. Thus F(1)≤0.

Finally let the steps be incomparable. Then

    z(x)−1=U (A 2^t x^i−c)(A' 2^s x^j−d)−v−1,

where A,A',c,d are positive integers and U≥2, 1≤v<U.
The join and all following maps up to the run give U,v.
Put R=Ucd−v−1≥0. If R>0 then the lowest nonconstant coefficient
of F is positive whereas the second highest is negative. This
violates reciprocity. If R=0 the only interior indices are
k+i and k+j, allowing coincidence. In a reciprocal polynomial the
smallest and largest interior indices sum to the degree. Here their
sum i+j+2k exceeds the degree i+j+k, again impossible.
This exhausts the possibilities and proves (1).

## Summing

Trees with Z_i=0 and at most one large step carry o(a) bits in
total by [the zero-charge analysis](FreeTree.md#trees-with-zero-charge).
Each tree with Z_i>0 contributes at least one to Z and W_i≤2Z_i.
Set q=(2+η)/(4β)>1. By (1) and the superadditivity of x^q,

    δa ≤ o(a) + O_η(a^(3/4) [Z^q + (Z+m)(log(2a))^J]).

Take η small enough that β/(2+η)>β/2−ε. If both alternatives
fail the right side is o(a), as required.

## What the second alternative costs in Mersenne primes

Write L=log(2a). If Z<a^(β/2−ε), the summation actually shows that
the m trees carry all but o(a) bits of the selected seed payments
and m ≫ a^(1/4)/L^J. In particular this applies with the numerical
threshold Z<a^0.18468, choosing η=1/20000 since

    β/(2+η)=36937/200005 > 0.18468.

Each such tree has at least one leaf. At a leaf with U_v=1,
X_v=2^t−1 is a Mersenne prime. Indeed an even exponent of the odd
base gives X_v+1 congruent to 2 modulo 8, and a proper odd exponent
gives a nontrivial odd cofactor after division by the base plus one.
Primality of 2^t−1 forces t prime. The trees are disjoint, so
selecting one leaf per tree gives distinct exponents t with
sum at most a+1. At least m/2 of them satisfy t≤2(a+1)/m,
and fewer than m/4 are below m/4. Thus for constants c,C>0
at least c a^(1/4)/L^J distinct Mersenne primes dividing n have

    c a^(1/4)/L^J ≤ t ≤ C a^(3/4) L^J.                         (4)

Also, except for at most four trees containing a leaf of step size
≤8, these trees have only one or two leaves. A one-leaf tree is
a path with a Mersenne terminal and one other large step. A
two-leaf tree has a single binary branch, and the two large steps
are precisely its Mersenne terminals.

Let π_M(X) count prime exponents t≤X giving a prime 2^t−1.
An unbounded sequence with Z<a^0.18468 would therefore imply

    limsup_{X→∞} log π_M(X) / log X ≥ 1/3,

by taking X=C a^(3/4) L^J. In particular **any** upper bound
π_M(X) ≪ X^(1/3−κ) with κ>0 would remove the second alternative
when the first fails. That upper bound remains
an additional hypothesis. The [Wagstaff
conjecture, §5.3](https://pure.tue.nl/ws/files/1573122/200210549.pdf#page=104)
predicts order log X for this count. No such prediction is used
in the proof. Large remaining payments or third steps would
still need to be controlled.

## Checks and limitations

[Python controls](check_two_free_tree.py) compress all 15 pairs of
vertices in the seed trees of the five known examples and 100,868
synthetic pairs, including 75,318 incomparable pairs. None of the
15 actual pairs exercises an incomparable branch. The synthetic
checks test product identities. An additional 729 tuples exercise
polynomial shapes and reciprocal symmetry. See the [output](two_free_tree.log)
and the [separate checks for the sparse lemma](sparse_seed.log).
[Lean](TwoFreeTree.lean) checks ten local identities and inequalities,
including separation of exponents and the numerical threshold.
[Axiom output](TwoFreeTree.log). The asymptotic implications,
root-of-unity arguments and analytic inputs are not certified by
these checks.
