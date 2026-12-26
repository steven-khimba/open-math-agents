# Large transfers after setting aside several destinations

Let n be unitary perfect. Write X_v=v^e_v for the full power at each
prime, and draw a payment from v to q of value q^ν_q(X_v+1) if q
divides X_v+1. Stop at 2 and at every odd prime with multiple
suppliers. Additional odd stops are allowed. The interior vertices
on first-stop paths have unique parents and receive their full power.
A step between such odd vertices strictly decreases the full power.
The resulting groups, each consisting of one stop and its interior
descendants, partition the rows.

Start at any stop p, including 2. Fix a set S of at most r odd stops,
including p if p is odd. Ignore **all** transfers ending at 2 or S.
Let V be the product of the remaining transfers from the group of p.
Use binary logarithms. Write

    e=e_p=ku,   k a power of 2,    u odd,    T=τ(u),    E=e log p,
    P=∏_{q in S} log q,     L=P log(3+E).

For odd p set H=T. For p=2 let H count the distinct indices
ord_q(2^k)/2 of primes q dividing 2^e+1 whose paths reach an odd
stop before going back to 2, counting an immediate odd stop too.
Thus H is B of [BinaryProfiles](BinaryProfiles.md) with the option
of extra stops. The following is a written theorem using Matveev's
inequality, independent of abc.

**Result.** Fix r and C≥1. Suppose H→∞ and L≤(log H)^C. Set
h=log H, Z=h^(C+4). Then

    log V ≥ (c−o(1)) H log H,                                    (1)

with c=1 if all prime factors of u are ≤Z, and c=1/2 otherwise.
In fact for each fixed η>0 there are at least (c−o(1))H disjoint
groups of payments, each paying more than H^(1−η) to odd stops
outside S. Thus at least this many distinct supplier and target
pairs are needed, even allowing repeated targets. Here and below
each individual prime part of one successor belongs to a single
group. Multiple paths ending at one physical payment do not occur.

For example, take e to be the product of the first w odd primes
and keep p and S fixed. Then H=(1−o(1))2^w by the odd binary
exponent case of BinaryProfiles or by definition at odd p. The
prime number theorem gives log E=O(w log w) and all factors ≤Z
for C=2 and large w. The product of transfers even after ignoring
the prescribed primes has at least (1−o(1))w 2^w bits.

## A cut with internal payments cancelled

For a nonempty set S of at most r odd stops let I be the product
entering S from all other stops along first-stop paths. Multiply
the unitary identities over the groups starting in S. Internal
payments cancel even on cycles. The product leaving these groups
is less than 2I, by abundance since the binary row is omitted.
Consequently

    log I + 1 ≥ ∑_{p in S'} (c_p−o(1)) T_p log T_p,                (2)

for any subfamily S' of S satisfying the hypotheses of (1) at
each starting prime. In fact (1) does not charge the outgoing
copies of 2. Errors are uniform for fixed r,C as the minimum T_p in S' tends to infinity, since there are at most r terms and (1) is uniform for those parameters. The external inflow can itself be from 2.

There is also a version of (2) with coefficient 1/2 requiring
only P≤(log T_p)^C, without any restriction on E_p. If
log E_p≤(log T_p)^4 use (1) with C+4. On the other indices
[CollectiveReturns (1)](CollectiveReturns.md) alone gives
log I+1 ≫_r T_p log E_p / ((1+log T_p) log(2+P log(3+E_p))).
This dominates T_p log T_p by a factor tending to infinity,
uniformly above that cutoff by monotonicity. There are boundedly
many terms, so if these occur one may take a convex combination
of the two lower bounds with weight tending to zero on the
stronger one and still cover their sum with the stated coefficient.
The proof of CollectiveReturns uses only unique parents away
from stops, so permits additional stops as well.

## Layer arithmetic

Choose e=bu' with u' odd. Normally b=k. If a prime l>Z divides u,
put b=kl, u'=u/l instead. The number of available indices is at
least cH. Indeed when p is odd, τ(u/l)≥T/2. For p=2 restrict to
the marked indices in the definition of H. Their images under
d ↦ d/gcd(d,l) are still marked, with fibres of size at most two.

Use the [first-index partition](OddProfiles.md#1-keeping-all-divisor-indices)
of p^e+1 for d|u'. Write

    g=bd/rad(d),    N=bφ(d),    f=Φ_(2d)(p^b)/p^N.

Remove the indices gaining copies and the first losses per prime,
at most 2ω(u). For odd p this is O(h). For p=2 we also have
ω(u)=O(h), since the unchanged squarefree even-support count
2^(ω(u)−1)≤H+2ω(u)+2 follows from [ClosedChains](ClosedChains.md)
when u>1. Each remaining assigned product is p^N f/D, where D=1
or a prime with D≤g. In particular no restriction on the size of
the correction is needed in advance.

Write A for the abundance of the interior vertices in this layer
and v for the part of V paid in this layer, including direct
payments from p. With nonnegative exponents t,j_q, cancellation
gives

    R = D v 2^t ∏_{q in S} q^j_q / p^N = A f.                     (3)

Here the factor 2^t includes the direct payment at 2 for odd p.
All exponents in this expression are O(1+E) since the total
output is at most 2(p^e+1). We have 1/2≤f≤2 and
|f−1|≤4p^(−g) by the Möbius product. Crucially R≠1. At odd p a
nonempty forest pays 2 and an empty forest has R=f≠1. At p=2
each marked layer pays at least one odd prime, which cannot
cancel against a power of 2.

Use the [real product bound of Matveev](https://journals.pnu.edu.ua/index.php/cmp/article/download/5365/8205/24672#page=3)
in degree one. A product of powers of 2 and S with exponents
O_{r,C}(1+E), times a positive rational of logarithmic height Y,
if different from 1, has distance from 1 at least

    2^(−O_{r,C}(L(1+Y))).                                         (4)

The height here is the log of the larger reduced numerator or
denominator. Use the extra rational as one base of exponent one,
drop factors equal to 1 and absorb the constant change of logs.
The argument below uses (4) for products of a fixed number of
ratios as well as a single ratio.

## A terminal unless the abundance is exceptionally small

Restrict to v≤H^(1−η) with 0<η<1. Choose a fixed integer
s>2(C+3) and put W=h^((C+4)(s+2)). Call a layer tiny if
A−1≤2^(−W), including the empty case.

Every non-tiny layer in this restriction contains a terminal
X of log size O_r(W). To see this, link each nonterminal to one
child. The resulting disjoint paths have reciprocal sum at most
3/X per path ending at X, by X_parent≥2X_child−1. Every terminal has

    X+1 = y 2^i ∏_{q in S} q^i_q,       y|v.

If all terminals exceed B, bound each 1/X by B^(−1/2)/√X.
Summing the latter factor over all possible terminals costs
O_r(v) using y≤v and convergent geometric series over the primes.
The natural logarithm of A is at least (A−1)/2. Taking B=2^(4W)
therefore gives a contradiction for large H. Across the layers
there are at most H^(1−η) choices for y and O_r((1+W)^(r+1))
exponent tuples. Distinct layers have distinct terminal powers.
This costs o(H) layers, even for arbitrarily large forests.

For g>Z a tiny layer is impossible. By (4), |R−1| is at least
2^(−O_{r,C}(h^C(1+h+log g))). For g≤2^h this is inconsistent
with |R−1|≤2·2^(−W)+4·2^(−g) since g>Z. For g>2^h we must
first address a possibly huge D. If D>1 it is a prime dividing
u and log D≤log e≤h^C. For this range the exponent in (4) is
therefore O_{r,C}(h^(2C)+h^(C+1)), still o(W) and o(g).
Thus the regrouped case b=kl is finished.

## A rectangle of small prime factors

It remains to show that only o(H) tiny layers with v≤H^(1−η)
and g≤Z occur when every prime of u is ≤Z, with b=k.

First we justify using positive density among all T divisors.
If a positive proportion of H indices occur, then
H≪Z·2^ω(u) since g and the support determine d. Hence ω(u)≥h/2
eventually. For p=2 we then have T=O(H). Indeed write w=ω(u)
and α_i for the exponents in u. [BinaryProfiles](BinaryProfiles.md)
gives H≥(T+∏(1−α_i))/2−O(1+w) using just even support and
the treatment of losses in the final paragraph before Scope there. Adding stops can only mark more indices, since a path to an old odd stop either reaches it or meets a new one earlier. If w is even, T=O(H) follows
directly. If w is odd the parity count is at least T/min(α_i+1).
Putting m=min(α_i+1) gives m^(w−1)≤T/m≤H+O(1+w), so m is
bounded. The odd p case already has T=H.

Thus on any countersequence we have positive density among divisors
of u. Moreover Z·2^w ≫ T, so only O(log h) primes dividing u
have exponent at least two, by the factor 3/2 each contributes
to T/2^w. At least h/3 primes occurring once exceed √h for large h.
Take s disjoint blocks of floor(h/(4s)) such primes and fix the
choices of all other factors by averaging. A positive density of
tuples of subsets of the s blocks give the indicated tiny layers.
On this slice g is constant.

In each block we can choose two distinct subsets so that all 2^s
combinations occur. Indeed for a subset of density δ in a product
of s finite sets the probability that two independent uniform
choices per coordinate give all corners inside is at least δ^(2^s).
Induct on s, conditioning on the last pair, applying the claim to
the intersection of their slices and using Jensen twice. Each
coordinate set here has size tending to infinity, so coincidences
cost o(1). No uniformity in s is needed.

## The mixed difference

Label the corners by x in {0,1}^s and write d_x for the index.
For each block i let l_i be the smallest prime on which the two
subsets differ. Define

    z_x=(−1)^(|x|+ω(d_x)),     m=∏ l_i,     Y=g m log p.

In the product F=∏ f_x^z_x, the exponent of (1+p^(−gt)) for
a squarefree t|rad(u) is

    (−1)^ω(t) ∑_x (−1)^|x| 1_{t|d_x}.

This follows from the Möbius formula, taking the coefficient as
zero if t does not divide d_x. Apart from the sign, it is the
indicator for the fixed primes multiplied by the s differences
of the two block indicators. It belongs to {−1,0,1}. To survive,
t must include a differing prime in every block. The smallest
surviving t is exactly m, with coefficient ±1.

Hence |ln F| is comparable to 2^(−Y). Indeed the first term
has magnitude at least (3/4)2^(−Y) eventually and the remaining
odd exponents cost at most 2^(−Y)/(p^(2g)−1)≤2^(−Y)/3.
By the choice of blocks,

    h^(s/2) ≤ Y ≤ Z^(s+1) h^C = o(W).

Here log p≤h^C for odd p since p belongs to S. The product
R*=∏ R_x^z_x has log differing from ln F by at most 2^s 2^(−W)
in natural logs. It follows that R*≠1 and |R*−1| ≍ 2^(−Y).
The combined exponent of p includes −∑_x z_x N_x, which need not vanish. This is included among the powers of S or of 2 and is O_s(1+E). Its remaining rational coefficient ∏(D_x v_x)^z_x has logarithmic
height O_s(h+log Z) since D_x≤g≤Z. Equation (4) gives
|R*−1|≥2^(−O_{r,C}(h^(C+1))), a contradiction. This proves
(1) and the announced count of large payments.

[Extensions](RectangleExtensions.md) cover growing ignored sets, larger exponents and the cost of concentration on arbitrary further primes.

## Scope of verification

[Lean](LayerRectangles.lean) checks the mixed coefficient factorisation for arbitrary finite dimension, the indicator and leading-term bounds, and a parity inequality ([axioms](LayerRectangles.log)). Run bash check_layer_rectangles.sh.

[Exact controls](check_layer_rectangles.py) exercise the sign
and first surviving term on 1,548 rectangles, 65,151 coefficient
checks, 372 rational product comparisons and 832 finite density
checks ([output](layer_rectangles.log)). The argument uses the
earlier partition and terminal estimates, with finite cases in
[CollectiveReturns](collective_returns.log) and [OddProfiles](odd_profiles.log).
These checks do not formalise the asymptotic proof or certify its
novelty. The estimates allow arbitrary supply from beyond the cut
and small divisor counts even for unbounded exponents.
