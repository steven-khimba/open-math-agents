# Following a selected payment through each split

Let n be unitary perfect, a=v₂(n), Y=2^a+1, X_p=p^v_p(n).
Use binary logs. A payment from p to an odd prime q is the
nontrivial q-part of X_p+1, including p=2. Incoming payments
multiply to X_q by ∏(X_p+1)=2n. Select one incoming payment
M_q at each q, of arbitrary size. Follow selected edges from 2.
The reached odd rows form disjoint trees, one for each selected
child of 2. A selected cycle is unreachable by uniqueness of the
selected input. The others need not be included.

At each reached vertex v write

    J_v=X_v/M_v,       X_v+1=2^t_v U_v ∏_{children w} M_w.

Thus U_v consists exactly of outgoing payments that were not
selected, including any to unreached vertices. Fix β=0.36937.
Delete one or two binary steps t_v per tree, or as many as present
if smaller. To minimise the cost take the largest. Define

    Z_i = ∑_{tree i} (log U_v)^β + ∑_{nonroots in i} (log J_v)^β
           + ∑_{undeleted t_v≥9 in i} t_v^β,         Z=∑ Z_i.

Importantly this does not charge the size of any selected payment
at either end. Extra input to each root is also free at that end.

**Result.** Take any family of these trees whose root payments
from 2 have log sum at least δa for fixed δ>0. Sum Z only over
that family. For all sufficiently large a the following hold.

* After **one** deletion per tree, Z ≥ a^0.34234.
* After **two** deletions per tree, either Z ≥ a^0.18468 or
  at least a^0.24999 trees with Z_i=0 each contain exactly two
  steps of size ≥9. If the first bound fails, those trees carry
  all but o(a) bits of the family's root payments.

This extends [FreeTree](FreeTree.md) and [TwoFreeTree](TwoFreeTree.md)
to paths that go through recipients with many suppliers.
They apply directly when the selected edges below roots are whole.
The extension uses [rational abc](Height.md#input-and-scope),
[base-2 primitive-root density](ArtinForest.md#inputs-and-provenance),
[the prime ideal estimate under Dedekind zeta ERH](DenseDivisibility.md)
and [the finite path bound](EightSteps.md#counting-nonunit-steps).
The external formal proofs have not been independently rebuilt here.

### A consequence for all choices, including largest payments

Let F be the sum of the **β-powers of the binary log sizes** of
all unselected payments to odd primes, including those from 2,
on the entire graph. Let T_j be the sum of t_v^β for undeleted
t_v≥9 on the reached trees with j deletions. Then for large a

    2F+T₁ ≥ a^0.34234,                                           (1)
    2F+T₂ ≥ a^0.18468     or the stated two-step exception holds.

Indeed by subadditivity Z≤2F+T_j, counting each unselected
payment at most once at each end. If less than a/2 bits of Y
are selected, F≥(a/2)^β suffices on its own. Otherwise use the
result with δ=1/2. F is minimised by selecting a largest payment
at every prime. One may also take any directed spanning tree from
2. No bound is placed on the size of n or the number of cycles.

For example, with just one t≥9 per reached tree and b unselected
payments in the whole graph, the product of those b payments has
binary log at least

    (a^0.34234 / (2 b^(1−β)))^(1/β)                            (2)

by concavity, with b=0 impossible. For fixed b the exponent on a
is greater than 0.92682. Conversely if no unselected payment exceeds
a fixed power of a, there must be ≫ a^0.34234/(log a)^β of them
in this case. Both conclusions allow the selected payments to be
arbitrarily large. Neither prevents large secondary payments.

## Local estimates

Fix a tree with root payment M dividing Y and full root power
P=p^e, possibly much larger. Put W=1+Z_i, r=1/β and E=W^r.
For one deletion we will show

    log M ≪ min(a^(2/3) E^(1/3),
                 √a [E^(1+η/2)+(log(2a))^J]),                    (3)

and for two

    log M ≪ a^(3/4) [E^((2+η)/4)+(log(2a))^J],                  (4)

where η=1/20000 and J is fixed. With fewer deletions than
permitted, one may always delete more and decrease the cost.
For a singleton use (3) for either conclusion. It implies (4)
by the trivial bound log M≤a+1 for E>a and by comparison for E≤a.

### Removing side subtrees

Keep the paths from the root to the deleted vertices. Apply
[AllRuns](AllRuns.md) with its abc version to the set H consisting
of all other vertices of this tree. Its components in the selected
forest are full selected subtrees. At each side root choose the
pool of all external payments, which includes the original selected
payment. This only decreases J. At every other vertex select its
original parent inside H. The U factors in H are unchanged since
no selected edge from H goes outside H. The result gives

    ∑_{side roots w} (log M_w)^β
        ≪ 1 + ∑_{v in H} [(log U_v)^β+(log J_v)^β]
                + ∑_{v in H,t_v≥5} t_v^β.

To raise the cutoff to nine retain the unary edges with U_v=1,
t_v≤8 and a single selected child taking its entire full power.
If there are k resulting paths, each bottom either has U_v>1,
has t_v≥9, has no child and X_v in {3,7,31,127}, has a child
with J>1, or has at least two children. Bottoms of the last kind
are at most k/2 since the |H|−k retained targets are already
used. Hence k≪W. The [finite path bound](EightSteps.md#counting-nonunit-steps)
gives O(k) nonunit steps on retained links. Thus the right side
is O(W).

Write d_v=U_v times the product of side children's M_w on the
kept paths. We have ∑(log d_v)^β ≪ W. Read upwards to the full
root power, setting the divisor J at the root to 1 from now on.
Steps are

    y ↦ (2^g d y−1)/J,         (y,y') ↦ (2^g d y y'−1)/J

with g=t_v. The second map occurs only at the join of incomparable
deleted steps. At a bottom use the dummy y=1. Each bottom is a
deleted step. Cutting unary pieces at a deletion, a join, g≥9,
d>1 or J>1 leaves O(W) stretches of whole links with steps ≤8.
Within each stretch consecutive ordinary maps link full powers,
so by the same finite bound there are O(W) nonunit maps altogether
in those stretches. Thus the sum of (g+log d+log J)^β on the
undeleted nonunit maps is O(W), including the join. The odd
multipliers and denominators on the deleted steps cost O(E)
in total log as well.

### The remaining variables

Use [SplitRun](SplitRun.md) separately on each unary piece above
a deletion or join. This costs O(E) in total log outside at most
one combined run per piece. Each combined run has the form

    z ↦ 1+λ 2^h(z−1)

with λ positive rational of log height O(E). If h≫E with a large
enough constant, ≫h/log h primes q≤h with 2 primitive divide z−1.
All original and compressed maps agree at the actual inputs.

For a run above just one deleted step t, its input satisfies

    z−1=(A 2^t−B)/C

with positive integers A,B,C of log O(E), since all intervening
maps have positive slope and negative constant. If t=O(E) the
run modulus bounds h by O(E). Otherwise divide out the dyadic
parts in A 2^t−B and apply [dense divisibility](DenseDivisibility.md)
to its odd-prime divisors. Thus

    h ≪ E^(2+η)+(log(2a))^J.                                    (5)

This applies to the single run in (3), the middle run between
two comparable deletions, or both lower runs before a join.
When absorbing a run of this size into a coefficient, use its
original maps, which have total log cost O(E+h).

In (3) keep the deleted step and the final run as variables for
the first estimate, and absorb the run for the second. In (4)
absorb the middle or lower runs and keep the two deleted steps
and the final run. Use h=0 for an absent final run. The total log
cost outside the remaining variables is bounded up to constants by

    B₀=E      in the first estimate of (3),
    B₀=E^(2+η)+(log(2a))^J     in the other two estimates.


### Clearing denominators without charging the root

Let b=1,2 or 3 be the number of variables just retained, with
exponents u₁,…,u_b. It suffices to show

    log M ≪ a^(b/(b+1)) B₀^(1/(b+1)).                            (6)

If this fails, take a sequence with unbounded ratio tending to
infinity. Then B₀=o(a). Put L=⌊(a/B₀)^(1/(b+1))⌋ and use
simultaneous approximation as in [TwoFreeTree](TwoFreeTree.md#approximation)
to obtain positive Δ≤L^b, D=a/Δ and nonnegative indices j_l with

    |u_l−D j_l|≤D/L,      D≥B₀ L,       D≥a^(1/(b+1)).

Replace each 2^u_l by 2^u_l x^j_l in the compressed expression.
Clear denominators by multiplying by the product R of all J_v
on the kept paths except at the root. This suffices by the affine
composition rule and disjointness of the branches. For a merged
run the denominator divides that product over its gap.
The resulting integer polynomial G satisfies

    G(1)=R P,       log R=O(E),       G(0) odd.

It has boundedly many terms and degree N=O(Δ). Each nonzero
coefficient of index i has form c_i 2^v_i with

    log |c_i| + |v_i−Di| ≤ B'=O(B₀+D/L)=o(D).

Indeed the original maps have bounded total log cost after the
variables are removed. A negative offset of an affine block has
numerator at most the product of multipliers and denominators by
the composition bound in SplitRun. At a join multiply disjoint
polynomials, then subtract the denominator. For equal indices
factor out the smallest dyadic power before summing. We have
ΔB'=O(a/L)=o(log M), since Δ≤L^b and B₀ L^(b+1)≤a.
We keep log(2Δ)=o(D) separate for the derivative estimate.

We record why the extra multiplier R is harmless in the abc
argument of [SparseSeed](SparseSeed.md). Here N≥1 and leading
dominance gives log G(1)=DN+O(B'). Splitting at a largest
exponent gap as in [its last argument](SparseSeed.md#an-optional-consequence-of-rational-abc),
the extra radical from R costs only log R=O(B'). With the number
of terms bounded and the abc increment fixed sufficiently small,

    log p ≫ DN.                                                  (7)

For completeness, write G(1)=2^v A+C at a gap i<j of length
at least N/(s−1) for s nonzero terms. Then A>0, C≠0 and
log(A|C|)≤D(N−j+i)+O(B'). Any common gcd divides A by oddness.
After division by that gcd d the radical is at most 2p R(A/d)|C|.
With error fraction 1/(2s), the logged abc estimate gives
(1−1/(2s))log G(1) ≤ log p+log R+D(N−j+i)+O(B'), proving (7).

Put H=1+2^a x^Δ and K=gcd(H,G), normalised by K(0)=1.
The [first short product](SparseSeed.md#two-short-products)
with H/K and G bounds the log of gcd((H/K)(1),G(1)) by
O(ΔB')=o(log M). Here no derivative occurs, so the estimate
uses only the coefficient bound and the fixed term count.
Consequently K is nonconstant.
Every nonconstant factor of K normalised at zero to 1 has
positive value at 1 of log at least D−o(1)>log R. Hence its
value is divisible by p. Two such factors would give p dividing
H'(1)=2^a Δ contrary to (7). Thus K is irreducible.
Write G=K^ℓ Q. The multiplicity ℓ<s by the Vandermonde argument
there. If p divides Q(1), then p divides (x d/dx)^ℓ G at 1.
The second short product with K gives log p ≪ (deg K) (B'+log(2Δ))=o(DN),
again impossible. Consequently Q(1) divides R. Now

    DN+O(B') = ℓ D deg K + O(B')

forces N=ℓ deg K. Thus G is a positive integer multiple C₀
of K^ℓ. In particular

    F(y)=G(2^(−D)y)/C₀

is monic, reciprocal, positive for all y≥0 and has constant 1.
Its nonzero coefficients have magnitude at least one, since they
are algebraic integers equal to rationals times rational powers
of two. More precisely each is an odd integer times a nonnegative
rational power of two, by clearing the exponent in a power of
the coefficient and using integrality. This step allows arbitrary
extra supply to the root, even when P/M is much larger than M.

### The possible signs

Absorb every variable with index zero as its original maps.
This adds O(D/L) to the log cost, plus already counted constants,
so the remaining coefficient costs are o(D). If no deleted step
has positive index, the run input has log O(B₀+D/L), so the
modulus also gives h=O(B₀+D/L). This contradicts log M growing
faster than a/L. If the run is absent or has index zero, G has
a positive root. A lowest variable step has a zero in (0,1).
At that zero its parent is negative, but positive at 1, so a
positive zero propagates to the root. All original divisors are
positive constants. This also handles the one-variable estimate.

Otherwise write k>0 for the run index. The top part is a positive
rational multiple of 2^h x^k (z(x)−1) plus a constant. We do
not assume the tail preserves positivity at 1 on substituting
a dummy input. The polynomial conclusion forces its constant to
be positive. For just one positive step index i, write

    z(x)−1=(A 2^t x^i−B)/C

with positive A,B,C of log o(D). Reciprocity gives i=k, so t∼h.
The leading coefficient of F is 1 and the middle coefficient
has magnitude less than 2 by F(1)>0. Both are therefore rational
powers of two in absolute value. Their ratio shows A/B is a
rational power of 2, hence an integral power allowing negative
exponents. Thus all the primitive-root primes of z(1)−1 except
divisors of B divide 2^m−1 with m=t+log(A/B)∼h. Since log B=o(h),
discarding its prime factors costs o(h/log h) of the primes by
the factorial bound. This forces ≫h/log h distinct q−1 dividing
m, impossible by τ(m)≤2√m.

For two positive step indices the argument in
[TwoFreeTree](TwoFreeTree.md#excluding-all-polynomial-shapes)
works with rational coefficients. On a single path the signs in
descending order are +,−,−,+, making F(1)≤0. For a fork, write

    z(x)−1=U(A 2^t x^i−c)(B 2^s x^j−d)−v−1,

with U,A,B,c,d,v positive rationals. The number Ucd−v−1 can
now have either sign. If positive, the positive interior coefficient
at k must have a positive mate at i+j. Its only possible positive
interior mate is itself, so i+j=k. Then k+i has complement j,
which is absent. This also covers coincident negative terms.
If negative there are at least two distinct negative interior
coefficients and no positive ones, giving F(1)≤0. If zero, the
two extreme interior indices sum to i+j+2k, larger than the
degree i+j+k, even if they coincide. This proves (6).

### Summing over the roots

For one deletion apply the optimisation of [FreeTree](FreeTree.md#two-estimates-for-a-tree)
to (3). It gives log M ≪ a^(1−γ) W with γ=136942/400015>0.34234.
For two deletions use (4) and q=(2+η)/(4β)>1. Each tree with
Z_i>0 has W≤2Z_i. A tree with Z_i=0 is an ordinary whole tree
below its root, with no odd payments leaving it. The zero-cost
arguments of FreeTree and TwoFreeTree therefore apply unchanged,
including the [small-terminal path bound](SeedPathMass.md).
Thus, respectively,

    δa ≤ o(a) + O(a^(1−γ)(1+Z)),
    δa ≤ o(a) + O(a^(3/4) [Z^q + (Z+m)(log(2a))^J]),

where m counts zero-cost trees with two steps ≥9. These yield
the stated alternatives. In the second case the same Mersenne
prime count in [TwoFreeTree](TwoFreeTree.md#what-the-second-alternative-costs-in-mersenne-primes)
follows when Z<a^0.18468.

## Verification

The [finite checks](check_selected_trees.py) enumerate all nine
supplier selections on the five known examples, including choices
with unreachable vertices. They check the two ends of unselected
payments, the cleared denominators and the full root values.
[Transcript](selected_trees.log). The [Lean file](SplitRun.lean)
checks local algebra only. The analytic argument is a written proof
relative to the stated inputs.
