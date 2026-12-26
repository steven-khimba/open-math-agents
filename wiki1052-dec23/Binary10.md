# A gap above four forces split vertices or large cyclic components

Here is an unconditional extension of [Binary9](Binary9.md) allowing
unbounded lengths of paths through whole payments. All logarithms
are binary. For a unitary perfect n let a=ν₂(n), X_v=v^e_v the
full prime powers and t_v=ν₂(X_v+1) at odd v. Take 5≤T≤a and assume

    every odd row has t_v≤4 or t_v≥T.                              (1)

Call the first rows low, the second high. The directed graph has
an arrow u→v to an odd prime v if v divides X_u+1. Count all
suppliers of each v, including 2. A split vertex has at least two
suppliers.

**Theorem.** Suppose each payment to an odd target v uses at
least 1/K of its exponent, for fixed K. If each simple directed
path in the low graph contains at most D split vertices, and
its strongly connected components have size at most B, then
T is bounded in terms of K,D,B.

The component bound is needed only on low vertices that cannot
reach a high one. In particular with acyclic low graph there
is no bound on total path length, number of branches, number
of mergers, size of n or number of high returns required.
The lower bound on shares is weaker than a common denominator
bound at each target.

**Unary cycles.** For K=2 the component bound need only be imposed on
cyclic components having a vertex with at least two distinct
odd targets. All components consisting of a single directed
cycle with one outgoing odd target per row have bounded size
already, in terms of D. The proof covers cycles through 3 and 5.

Thus for bounded shares in the sense above and a gap tending to
infinity as in (1), even arbitrarily long whole chains do not
suffice. There must be simple low paths with unbounded numbers of
splits or unbounded cyclic components. An additional conclusion
below counts how many low vertices cannot reach any high row.

## A uniform abundance tail at arbitrary depth

Only a bound K on the **number** of suppliers at each odd target
is needed here. Uniformly for Y≥3,

    Σ_{odd v : X_v≥Y} 1/X_v ≪_K 1/log Y.                            (2)

Indeed fix a dyadic band [Z,2Z) of simple primes v, those with
e_v=1. Each odd prime l≤Z^κ divides v+1 for at most K of
these v. Thus at most K Z^κ exceptions have any such prime
divisor. For the other v sieve the two classes 0,−1 modulo
every odd prime through Z^κ. The standard two-residue upper
bound is O(Z/(log Z)²) for sufficiently small absolute κ.
For example apply the squared weights in
[Binary9](Binary9.md#sieve-and-closure-on-all-low-rows)
with h(l)=2/l at every odd sieve prime. The first moment
and interval error estimates there still apply, and the product
∏(1−2/l) is O((log Z)^(−2)) by Mertens. This is also the
simple sparse-supplier case of the counting method in
[CommonSupply](CommonSupply.md). Sum over the bands. For exponents
at least two the contribution is O(1/√Y), by splitting bases
at √Y. This proves (2), without any assumption on low paths.

## The vertices needed for abundance

Call a low vertex closed if there is no directed path from it
to a high vertex. Every odd edge leaving this set ends inside it.
Suppose each simple low path contains at most D splits. At any
odd edge v→w,

    X_v ≥ (X_v+1)/2 ≥ X_w^(1/K),

and for an unsplit target the last exponent is one. On a
shortest path from a low vertex to a high one, at most D low
targets are split, with at most one more at the end. Thus every
nonclosed low row satisfies

    X_v ≥ (2^T−1)^(1/K^(D+1)).                                    (3)

This estimate has no dependence on the length of the path.
Including the high rows themselves, (2) bounds the reciprocal
sum off the closed set by O_K(K^(D+1)/T) for large T relative
to K^(D+1). Include the binary contribution 2^(−a) as well.
Hence if A is the closed abundance ∏(1+1/X_v), then

    0 < 2−A ≪_K K^(D+1)/T.                                         (4)

We used that the product of all the factors is two, so each
omitted row costs at most twice its reciprocal by telescoping.

If s is the number of closed rows, the elementary integer gap
of [Binary9](Binary9.md#two-elementary-consequences) gives

    2−A ≥ 1/(2 (4 max(1,s))^(2^s)).

In particular for bounded K,D one needs s ≫ log log T as T
grows. The same holds for D≤(1−ε)log_K T−1 for fixed K>1
and ε>0. Neither this count nor (4) requires a component bound.

## Long whole chains from fixed bottoms are bounded

The following consequence of [TwoSteps](TwoSteps.md#a-finite-bound-along-each-path)
is useful. From any finite collection of odd integers y>1,
only finitely many words

    y₀=y,      y_i = 2^u_i y_(i−1) − 1,      1≤u_i≤4,

can have all y_i for i≥1 odd prime powers on distinct bases.
The initial y need not itself be a prime power.

Otherwise finite branching gives an infinite word with this
property. Beyond the at most three rows on bases 3,5,7, the
powers are all 1 modulo three after one step, and all later u
are odd. Modulo five the two maps then act by

    input      u=1       u=3
      1          1         2
      2          3         0
      3          0         3
      4          2         1

Zero is forbidden, and 4 cannot recur. Reaching state 3
would force u=3 forever, which subtracts one modulo seven
and is impossible. Thus eventually every u is one. From a
prime power z on that tail the next entries are 1+2^j(z−1).
Taking j equal to the order of 2 modulo the base of z repeats
that base, a contradiction.

## Bounding the closed set without bounding path length

Assume now the closed components have size at most B. Each
nontrivial strongly connected component has a vertex with
an incoming edge from outside, counting 2. Indeed the product
of all available odd payments of its vertices is less than
the product of their powers. Each vertex of such a component
already has an internal supplier, so this entering vertex is
split. In the directed acyclic graph of components, mark every
nontrivial component and every singleton on a split prime.

A directed path in this quotient meets at most D+1 marked
components. At each entry to a marked component after the
initial one, the entering vertex is split. Inside each component
connect entry to exit by a simple path. Their concatenation
is simple since the components are disjoint, proving the bound.
There are at most KB incoming neighbours of a marked component,
and at most one for an unmarked component.

Only finitely many sink components can occur, uniformly in n.
The same is true of any component whose external targets are
drawn from a fixed finite set of full powers. Let I and O be respectively
the products of all incoming and outgoing odd payments across
its boundary, including the input from 2. Cancellation gives

    1 < ∏_{v in component} (1+1/X_v) = 2^(Σ t_v) O / I.

There is an external input by the strict comparison of products
above, also for a singleton. The outgoing product divides the
product of the available external target powers, so is bounded.
Consequently I<2^(4B) O is bounded. An entering target v has
X_v≤I^K by the share hypothesis. Every other member is reached
in at most B−1 edges, so X_w≤I^(K^B) for the entire component.
In particular, at a sink take O=1. Uniform bounds on the powers
give uniform bounds on their number since bases are distinct.

Starting backwards from all sinks, branching in the reverse
graph is possible only at marked components. Every reverse path
has at most D+1 of these and each has at most KB predecessors.
Thus the total number of marked components is bounded, even
allowing repeated visits to the same component on different
paths. Formally unfold the finite reverse graph from each sink
into a tree and suppress all unary unmarked vertices, then count
marked nodes in the bounded-depth trees.

The number of unmarked components with at least two forward
neighbours is bounded too. Indeed in any finite directed acyclic
graph the sum of outdegree minus one equals the sum of indegree
minus one. Only marked vertices can contribute positively on
the latter side, and the negative terms on the former side
are exactly the sinks. This bounds all forward branching.
It also bounds the maximum outdegree.

Declare all marked components, sinks and forward branching
components exceptional. The remaining components form unary
strings between or above these exceptions. Starting from the
sinks and working backwards, once the immediate lower exception
is bounded, a string entering it has bottom multiplier y equal
to an odd prime power dividing an already bounded target.
Every subsequent payment along the reversed string pays its
whole target, by the definition of unmarked. The whole-chain
argument therefore bounds the entire string. At the next
exception all external targets are now bounded and the preceding
component argument applies again. This induction uses only a
bounded number of exceptional components. It gives a uniform
bound on all closed powers and hence on s. Together with (4)
this proves the theorem.

## Unary cycles with arbitrary whole stretches

Assume all t≤4 on a directed cycle of distinct odd vertices,
each paying just one odd target, the next vertex. Assume K=2
and at most D split vertices on the cycle. This last condition
follows by traversing the cycle once without the closing edge.
There must be a split vertex since unsplit powers strictly
decrease. At a split vertex the two suppliers necessarily pay
equal halves, so write its power as x_i². The x_i, indexed
cyclically over the split vertices only, are odd prime powers
on distinct bases.

For the arc from split i up to but excluding split i+1, let
t₁,…,t_l be the binary payments in forward order. We have
t₁=1. Write

    h_i=Σ_j t_j,       B_i=Σ_{j=1}^l 2^(t₁+…+t_(j−1)).

Successive substitution through the whole powers gives

    x_i² = 2^h_i x_(i+1) − B_i,      1≤B_i≤2^h_i−1.                (5)

Suppose an unbounded sequence of cycles exists. Put
H=max_i log x_i. Then H tends to infinity on a subsequence
since every unsplit intermediate power is smaller than the
previous power, and the number of powers of bounded size is
finite. Constants below may depend on D.

### The initial string of ones

We claim on every arc

    ν₂(B_i+1) ≥ h_i − O(log(2+H)).                                (6)

We record the elementary residue argument in detail. Along
a string of full powers W₀,…,W_L with

    W_j+1=2^u_j W_(j+1),      1≤u_j≤4,

suppose W₁ through W_L avoid the bases 3 and 5. At each
1≤j≤L−1 we have W_j≡1 modulo three and W_j is not 4 modulo
five. Indeed W_j≡2 modulo three or W_j≡4 modulo five would
force the next base to be 3 or 5. In particular u_j is odd
for 1≤j≤L−2. If W_j≡1 modulo five in this range, then
u_j=1 and W_(j+1)≡1 modulo five. The alternative u_j=3
would give W_(j+1)≡4. If W_j≡2 modulo five, then u_j=3
and W_(j+1)≡1 modulo five, since u_j=1 would give residue 4.

When W₀ is a square on a base different from 3 and 5,
one has u₀=1. If L≥2, then W₀≡1 modulo five since a square
is 1 or 4 and 4 would force the next base to be 5. Thus
W₁≡1 modulo five and all steps up to j=L−2 use u_j=1.

When W₀ is on base 3 or 5 we claim L=O(log(2+H)) for
a string on the arc. We can assume L≥5. The following
cases exhaust the possibilities.

* If W₀=3^e with e even, then W₁=(3^e+1)/2 is 2 modulo
  three, impossible. For odd e one has W₁=(3^e+1)/4,
  either 1 or 2 modulo five. In the first case all steps
  from j=1 through L−2 use u_j=1, giving
  3^e=4W₁−1 with W₁≡1 modulo 2^(L−2). In the second
  case u₁=3 and all steps from j=2 through L−2 use one,
  giving 3^e=32W₂−5 with W₂≡1 modulo 2^(L−3).
* If W₀=5^e with e odd, its successor is divisible by 3,
  impossible. For even e one has u₀=u₁=1 since W₀≡1
  modulo eight. Then W₁≡3 and W₂≡2 modulo five. Thus
  u₂=3, and all steps from j=3 through L−2 use one.
  Consequently 5^e=32W₃−7 with W₃≡1 modulo 2^(L−4).

In each case W₀ is congruent to a fixed power of its own
base (3, 27 or 25 respectively) to at least L−4 binary
places. Equality is impossible since it would make W₁, W₂
or W₃ equal to one. For odd p and nonzero e−h, lifting
bounds ν₂(p^e−p^h) by ν₂(p²−1)+log |e−h|. Here e=O(H)
since every row on the arc is at most x_i². The claim follows.

Now split the arc, omitting its terminal split recipient, at
the at most two occurrences of bases 3 and 5. Each occurrence
and its following ordinary string has length O(log(2+H))
by the second calculation. Before the first occurrence, or
on the entire arc if neither occurs, the initial square
calculation makes all but at most two final payments ones.
Hence the number m of consecutive initial ones is at least
h_i−O(log(2+H)), since every payment is at most four.
The initial geometric series gives 2^m dividing B_i+1.
This proves (6).

### Comparison on both ends of each arc

From (5) and (6),

    h_i−O(log(2+H)) ≤ ν₂(x_i²−1) ≤ 1+log(x_i+1),
    2 log x_i = h_i + log x_(i+1) + O(1).

The second equation uses x_(i+1)≥3. Therefore
log x_(i+1)≥log x_i−O(log(2+H)). Going forward from the
largest x through at most D splits gives

    log x_i = H+O(log H),      h_i = H+O(log H).

One of x_i±1 has valuation one, so we may write

    x_i = c_i 2^s_i + ε_i,     ε_i=±1,
    s_i=H+O(log H),            c_i odd positive, log c_i=O(log H).

Now compare the leading terms in (5). The difference

    c_i² 2^(2s_i) − c_(i+1) 2^(h_i+s_(i+1))

has absolute value at most 2^(H+O(log H)), by the other
terms of (5). It is divisible by 2 to at least 2H−O(log H)
places. Thus it vanishes. Oddness implies

    c_(i+1)=c_i²,          2s_i=h_i+s_(i+1).

The cycle forces every c_i=1. The remaining terms obey

    ε_i 2^(s_i+1)+1 = ε_(i+1) 2^h_i − B_i.

The signs agree around the cycle. If positive, then h_i>s_i+1
for every i, contradicting Σ h_i=Σ s_i. If negative, then

    2^h_i < 2^(s_i+1)−1 < 2^(h_i+1).

Thus s_i=h_i, and the leading equality gives s_(i+1)=s_i.
All x_i coincide, so there is just one split. Its x_i=2^s_i−1
is prime, since an odd prime power with exponent greater than
one cannot be one less than a power of two. For even exponent
the successor is 2 modulo eight, and for odd exponent greater
than one its quotient by the successor of the base is an odd
integer greater than one.

We now have a square of a prime paying through whole odd powers
back to that prime. The elementary [quadratic return classification](LowPowerReturns.md#the-quadratic-calculation)
gives only the bases 3 and 7, a contradiction to H tending to
infinity. This proves the claimed bound on unary cycles.
A nontrivial strongly connected component where each vertex
has a single outgoing odd target is precisely such a cycle.

In fact with d split vertices such a cycle has O(d² log(2+d))
vertices. To see the quantitative version, suppose there were
a sequence with H unbounded and
d log(2+H)=o(H). The constants up to (6) are absolute, so
the total possible decrease of log x over the d arcs is o(H).
All subsequent exponents H+O(log H) may then be written H+o(H),
with log c_i=o(H). The leading comparison still gives exact
equality, followed by the same contradiction. Thus
H=O(d log(2+H)), hence H=O(d log(2+d)). Each arc has at most
h_i≤2H+O(1) vertices by (5), proving the claim.

## A bounded number of larger payment values on each path

The first theorem still bounds T if (1) is relaxed as follows.
Allow at most E distinct additional integers in [5,T) among the
low payment values, and suppose each simple low path visits at
most F rows paying these additional values. Keep the original
component bound B on the entire low graph. E and F are fixed.
The additional integers themselves need not be bounded.

First suppose they belong to a fixed finite set. Mark also
every singleton at which such a value occurs. The marked count
on any quotient path is now bounded by D+1+F, and the bound
2^(4B) on component payments to 2 can be replaced by 2^(LB),
where L is the largest allowed low value. The remaining whole
strings still use only steps through four. The proof is unchanged.

Otherwise take a sequence with T tending to infinity. After
passing to a subsequence and ordering the additional values,
each is fixed or tends to infinity. Reduce T to the minimum of
itself and all the latter values. It still tends to infinity.
The new low graph is induced on a subset of the old one.
No strongly connected component can enlarge, and the path
bounds persist. The fixed finite set case gives a contradiction.

## Limits

Large branching strongly connected components, arbitrarily many
splits along a simple low path, arbitrarily small fractional
shares, and many larger low payments remain outside
the respective conclusions. The estimates do not settle
finiteness.


## Finite checks

In-memory exact checks with Python, SymPy and NetworkX covered
the 16 choices of threshold 5≤T≤a on the five known examples.
The external-input identity and size bound passed on the
components containing 162 closed vertices in all, including 14
occurrences of nontrivial components. No low vertex reached
a high one at those thresholds, so they do not exercise (3)
nontrivially. On the two local square returns in LowPowerReturns,
the pairs (h_i,B_i) in (5) were (2,3) and (3,7). The general
combinatorial and asymptotic arguments are written deductions.


The same path inequality (3) passed on 14 low rows reaching
high vertices at the auxiliary thresholds 3 and 4. Separate
integer tests iterated removal of all factors of two after adding
one, stopping at a payment above four, a value divisible by 3
or 5, or one. Among starts 3^e and 5^e with 1≤e≤500 there
were 49 strings of at least five steps. All satisfied the
stated congruence to 3, 27 or 25. For odd x between 7 and
300000 coprime to 15, every string from x² had only ones
before its last payment, including 9,375 strings of length
at least five. These checks do not require prime-power
intermediate entries.
