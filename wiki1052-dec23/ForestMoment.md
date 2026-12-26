# The same power bound for whole and split payments

Let n be unitary perfect, a=v₂(n), X_p=p^v_p(n), and t_p=v₂(X_p+1)
for odd primes in n. All logs except ln are binary. Put θ=𝔄/ln 2,
where 𝔄 is Artin's constant. Let β* be the unique root in (0,1) of

    θ (2^(1−β*) − 1) = β*.                                     (1)

The difference between the two sides is strictly decreasing and
changes sign. In particular β*>0.32303.

**Claim.** With the external inputs specified below, for every fixed
0<β<β* and all sufficiently large a, both of the following hold.

* Select one nontrivial incoming q-part M_q of a single X_p+1 for
  each odd prime q in n, allowing p=2. Put G=∏ X_q/M_q over odd q.
  Uniformly in those choices,

      log G + ∑_{odd p, t_p≥5} t_p ≥ a^β.                      (2)

* Starting at 2, follow all whole odd prime-power payments. Stop
  before any prime supplied by more than one row. Let D be the
  product of payments to those stops from 2 and the reached rows.
  Then

      log D + ∑_{reached p, t_p≥5} t_p ≥ a^β.                  (3)

This strengthens the exponents 0.15242 and 0.21244 in
[TwoSteps](TwoSteps.md). A large value of either term is allowed.
No upper bound on a follows at present.

## Setup and dependencies

Use the [forest construction and run modulus](ArtinForest.md).
The [external inputs and their provenance](ArtinForest.md#inputs-and-provenance)
are unchanged. Both arguments use the base-2 Artin density theorem.
Only (2) uses the rational abc inequality. The deductions can also
be read as implications with those results as hypotheses.

Follow the selected payments from 2 for (2), and the whole payments
for (3). Write J_v=X_v/M_v, equal to 1 in the whole case. Define

    2^a+1 = E₀ ∏_{roots r} M_r,     X_v+1 = 2 E_v ∏_{children w} M_w,
    Z = log E₀ + ∑_{reached v} log(E_v J_v),     w_v = 1+log(E_v J_v).

It suffices to prove Z≥a^β. Indeed in (2), Z≤R+2 log G with
R=∑(t_p−1) over all odd primes in n. In (3), Z≤Δ=a+1−V where
V counts reached odd primes. The [elementary path bounds](TwoSteps.md#consequences-for-two-forests)
bound these respective upper estimates by 82 times the corresponding
left side plus 201. Choose any intermediate exponent between β and
β* to absorb the constants.

Assume Z≤a. A regular vertex has one child and E_v=J_v=1. Write
h_i for the lengths of maximal nonempty runs of regular vertices.
By [the forest count](ArtinForest.md#forest-and-cost),

    ∑ h_i ≥ a−3Z,    #runs ≤ 2Z,    ∑_{irregular v} w_v ≤ 3Z.

Choose 0<c<θ with c(2^(1−β)−1)>β. Put T₀=(log a)². For
T≥T₀ cut out every run of length h≥T. Its top payment and the
payment immediately below it are both 1 modulo Q_T, the product
of odd primes up to T−⌈5 log(4a)⌉ at which 2 is primitive.
Uniformly for large a we have log Q_T≥cT. The lower payment is
also 1 modulo Q_h and is greater than 1, so its log is at least ch.

## A sharper count at one threshold

Form the forest on the removed runs by ancestry. The piece C below
each removed run extends down to but excludes its next removed runs.
Write b_C for the sum of w_v in that piece. The pieces are disjoint.
Let L,U,S,B count respectively leaves, unary pieces with b_C≥cT,
unary pieces with b_C<cT, and pieces with at least two children.
Then B≤L. Call the S pieces cheap.

A closed subtree rooted at v has total weight at least log M_v
by iterating M_v≤2 E_v ∏ M_w. Thus a leaf below a run of height h
costs at least ch. On a unary path with J=1 throughout, substituting
1 for the top payment of the next removed run produces an integer
greater than 1 congruent to 1 modulo Q_T. Indeed the upward maps are
x ↦ C_v x−1, with C_v=2 E_v ∏ M_w over off-path children. All C_v
are at least 2 and some C_v exceeds 2 by maximality of the preceding
run. The side subtrees bound the log of the product of multipliers
by b_C. Thus every cheap piece has a path vertex with J>1, and
S=0 in (3).

Set f_T(h)=min(T,h−T) for h≥T and zero otherwise. On each leaf use
f_T(h)≤h−T, and elsewhere use f_T(h)≤T. The saving LT covers BT.
Consequently

    c ∑ f_T(h_i) ≤ ∑ b_C + cTS ≤ 3Z + ∑_{h_i<T} h_i + cTS.     (4)

## Why cheap split pieces are sparse

Fix K≥1 before choosing any abc increment. For all sufficiently
large a, uniformly in T≥T₀, we claim

    KT S ≤ 2 F(KT),     F(s)=3Z+∑ min(h_i,s).                  (5)

In each cheap piece mark the lowest vertex U with J_U>1 on its
path to the unique next removed run. Write h≥T for that next run's
height and y for the payment immediately below it. Composing up from
its top to U gives

    X_U = A 2^h(y−1) + (A−B),   1≤B<A,    log A+log J_U≤b_C.

The last inequality follows by including the disjoint side subtrees
of this path. For x+y'=z the abc bound gives
log z≤(1+ε)(log x+log rad(y'z))+O_ε(1) even with common factors,
by dividing out the gcd as in [ArtinForest (4)](ArtinForest.md#split-unary-pieces).
Take x=A−B and z=X_U. The base prime of X_U divides J_U. Writing
m=log(y−1), u=log A, we have

    h+u+m ≤ (1+ε)(2u+1+m+log J_U)+O_ε(1),
    h ≤ (1+2ε)b_C+εm+O_ε(1).

Since b_C<cT≤ch and c<1, choose ε so that
1−(1+2ε)c>ε(8K+4). For sufficiently large a this gives

    log y ≥ (8K+4)h.                                           (6)

Form the forest on marked vertices by ancestry. Give each mark
its subtree excluding all subtrees of strictly lower marks. These
regions are disjoint. A leaf mark has weight at least log y in its
region, by the closed subtree estimate.

Suppose mark U has just one child mark U'. It must lie at or below
the vertex receiving y. Indeed every mark has a
removed run below it, and there is only one first removed run below
U in its piece. Let W be the first vertex with J_W>1 on the path
starting at that vertex and ending at U' inclusive. It exists since
U' qualifies. There are no intermediate splits between U and W on
this path. Composing up from W to U gives

    X_U = A' M_W − B',       1≤B'<A'.

Write r for the weight in U's region. The path multipliers and all
their side subtrees lie in the region. Thus u'=log A'≤r and
log y≤u'+log M_W. The latter follows by using just the portion of
the composition from W to the vertex receiving y. Apply abc with
increment 1 to B'+X_U=A'M_W. The radicals of X_U and M_W are at
most J_U and J_W. Hence, for a fixed constant C,

    log M_W ≤ 3u'+2(log J_U+log J_W)+C.

Here log J_U≤r. If W is strictly above U', log J_W≤r as well.
If W=U', use log J_W<cT from its own cheap piece, without charging
the next region. Thus log y≤8r+2cT+C. By (6), r≥KT for large a.

At least half the marks are leaves or unary since branching marks
number at most the leaves. Every region boundary cuts at an irregular
vertex, so each regular run belongs wholly to one region or lies
outside all regions. Replacing each run length h_i by min(h_i,KT)
preserves every region bound r≥KT. If any length changes there, it
alone contributes KT. Summing proves (5).

## Integration

Multiply (4) by T^(β−2) and integrate from T₀ to infinity. The three
integrals for one run of height h, extended down to zero, are

    ∫ f_T(h) T^(β−2) dT = h^β (2^(1−β)−1)/(β(1−β)),
    ∫_{T>h} h T^(β−2) dT = h^β/(1−β),
    ∫ min(h,KT) T^(β−2) dT = K^(1−β) h^β/(β(1−β)).

Split the first integral at h/2 and h, and the third at h/K.
On the left the extension costs at most T₀^β/β per run. On the
right only extend the run terms. The constant terms in Z integrate
to O(Z T₀^(β−1)). Using (5) for cTS and multiplying by β(1−β)
gives

    [c(2^(1−β)−1) − β − 2c K^(−β)] ∑ h_i^β ≪ Z T₀^β.

Fix K large enough that the bracket is positive, as allowed before
(5). For Z<a/6 the sum is at least (a/2)^β by subadditivity.
Thus Z ≫ a^β/(log a)^(2β). Taking an intermediate exponent gives
the stated strict power for every β<β*. The case Z≥a/6 is immediate.

## Verification and limits

[Lean](ForestMoment.lean) checks six local inequalities including
the two log estimates given their abc hypotheses, the endpoint
allowance, the two counts and the absorption step. [Axiom report](ForestMoment.log).
[Exact arithmetic and finite checks](check_forest_moment.py) verify
β=0.32303 with c=0.53949 and K=2^64, and test 29,798 marked forests.
[Output](forest_moment_checks.log). The assembly, integrations and
number-theoretic inputs are outside these local checks. There is no
effective starting exponent a claimed. Even in the whole case a
large transfer D can meet (3), leaving finiteness open.
