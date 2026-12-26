# A further saving from residue restrictions inside return paths

Use the paths, incoming cost J, total cost B and binary logarithms
of [EndpointInterval](EndpointInterval.md). Thus p is the initial
prime, N=ν_p(n) log p, the interiors are disjoint odd prime bases,
and B=N+1_{p=2}−∑h log p+2J. The final payment is p^h.

Fix 0<δ<1/2. Count an odd prime r≤N^δ as frequent at the endpoints
if it differs from p and at least N^(1/2−δ) different simple last
vertices pay r. Count r as frequent internally if at least that
many different simple nonfinal interior vertices pay it outside
the chosen next link. Here r may equal p. A simple vertex has
exponent one in n. Define S to be the internally frequent primes.

## Result

Suppose at most k primes are frequent at endpoints, k fixed. Put
l=k+1_{p odd} and suppose l≥1. Any of the following suffices.

* |S|≤5, with no restriction on the sizes of these primes.
* S is the union of at most five primes and a set T of primes
  above 17 satisfying ∏_{r∈T}(1−r^(−0.9999))^(−1)≤1.001.
* One of the alternative product bounds in the first cover proof holds.

Then, uniformly as N grows,

    B ≫_{k,δ} √N (log N · log log N)^(1/(2l+2)).                 (1)

If one of the l available odd bases for the endpoint expression
below is fixed, then for some γ>0 depending on that base,

    B ≫ √N (log N)^(1/(2(l+1−γ))).                               (2)

The constant can depend on that base, k and δ. In particular for
p=2 with at most one split odd prime, the former (log N)^(1/4)
factor gains (log log N)^(1/4), even if the split prime varies.
If the sole split prime is fixed, the exponent exceeds 1/4.
If there is no frequent endpoint prime in this binary case,
[EndpointInterval](EndpointInterval.md) already gives √(N log N).

For odd p with no frequently supplied odd prime except possibly
p itself, (1) gives the same fourth-root log factors. If p is
fixed then (2) applies with p as the fixed base.

In particular the near-equality scenario of EndpointInterval at
2 is excluded for **every k from 1 through 5**, using its global
count of eligible odd primes. For any fixed k≥6, near equality
requires at least six internally frequent primes bounded in terms
of k. Indeed after the first five, if the next prime exceeds a
sufficiently large constant depending on k, the remaining product
is ≤1.001. These are necessary conditions only.

## Reducing to a restricted list of multipliers

Let L→∞ with L=o(log N) and suppose B≤c₁√(NL) for the small
absolute constant in [the endpoint proof](EndpointInterval.md#a-bound-on-the-weight-carried-by-any-one-u).
Keep its subcollection of simple paths of total weight ≥N/2,
with H=h log p≤√(14NL), v=log(4AC)<L. On these paths all
inputs are whole. In order from the first interior prime to the
last, write

    Q_i+1=o_i Q_(i+1) for i<s,       Q_s+1=u p^h.

Each o_i is even. Each o_i and u is at most 2^L. Omit paths
meeting a base ≤max(7,2^L), then paths paying any odd prime
outside the appropriate frequent list in the o_i or u. By
disjointness this costs at most

    O(2^L (1+N^(1/2−δ)) √(NL)) = o(N).

The definitions use the original paths throughout. Each internal
o_i now has only odd factors from S. The terminal Q_s+1 has
the form 2^t times a product of powers of at most l odd primes,
namely the endpoint list and, if odd, p. A missing slot can
be filled with an unused odd prime with exponent zero. In (2)
a fixed dummy is also permitted if a slot is vacant throughout.

For a fixed order 2d of p modulo Q₁ put z=P u p^h/R as in
EndpointInterval. Here P starts at 1 and R at 2. On reading o
replace (P,R) by (Po,R+Po). The coordinate x=R/P starts at 2
and undergoes

    x ↦ f_o(x)=1+x/o,       1<x≤2,       Q_s+1=z x.              (3)

The last identity refers to the final coordinate. For any one
choice of u there is at most one path per class z. More generally
it suffices to determine Q_s+1, since endpoints cannot repeat.

## A uniform cover for the coordinate

For the first proof set σ=99/100. For the empty word and all possible reversed
internal words w we claim

    ∑_w M(w)^(−σ) ≪ 1,           M(w)=∏_{o in w} o.               (4)

Include any finite word obeying the following residue constraints
from some allowed starting state, even if it is never realised.
The reversed order reads the last internal link first, with
prime values evolving by y ↦ oy−1. Every such prime avoids 0
and −1 modulo any of 3,5,7 outside S, since it is large and
its successor is supported on the next large prime, 2 and S.
For the terminal prime this last assertion needs care. Its
successor may use the endpoint list or p. We therefore allow
the initial y=Q_s to avoid **only zero**. At the first step
in either calculation we may simply sum over every letter
without a residue restriction, at bounded cost. All later
states obey the full exclusions.

If 3 is absent from S, all states after the first step are 1
modulo 3. Subsequent letters satisfy o≡2 modulo 3. For each odd
part this fixes the parity of the positive binary exponent.
With c=1007/1000, x₀=c/2, we have c^100>2. The letter sum is
at most

    x₀/(1−x₀²) ∏_{r∈S}(1−r^(−σ))^(−1).

It suffices that this be ≤0.995. For two or fewer odd primes
≥5 the product is at most the one for 5 and 7. Replacing their
negative powers by c³/5 and c³/7 gives a bound below 0.993
for the whole expression. The unrestricted first letter also
has bounded total weight.

If 3 is present, assume 5 and 7 absent and

    ∏_{r∈S except 3}(1−r^(−σ))^(−1) − 1 ≤ 1/80.                 (5)

This includes one additional prime ≥101 since 101^(−σ)≤c⁷/101.
There are 15 states y modulo 35 with gcd(y(y+1),35)=1.
For the letters 2^i 3^j use weights (c/2)^i (c²/3)^j, i≥1,
j≥0, bounding the desired weights from above. Sum transitions
to allowed states using the powers modulo 35, both periodic
with period dividing 12. The two geometric tails are summed
exactly. Write T_y(v) for the resulting sum against a nonnegative
vector v, defined even for starting units outside the 15 states.
For all other odd factors m>1 only the initial residue changes,
from y to my. Thus a pointwise upper bound for one iteration is

    v'(y)=T_y(v)+(1/80) max_{t unit mod 35} T_t(v).

The [rational computation](check_endpoint_cover.py) starts at
ones. After 12 iterations the maximum is below 0.856
([log](endpoint_cover.log)). Monotonicity and homogeneity give
geometric decay every 12 steps. Sum over starting states and
lengths, with the first unrestricted letter as above, to get (4).
The same proof works with only 3 in S.

For any D≥1, the coordinates of **all** the finite words can
therefore be covered by O(D^σ) intervals of length ≤2/D.
Indeed at most O(D^σ) reversed prefixes have product M≤D.
Each acts on the unread coordinate by t ↦ b+t/M. Include
the point for stopping at this prefix. If the next letter o
gives Mo>D, then b+(1+t/o)/M lies between b+1/M and
b+1/M+2/D, regardless of the remaining word. This handles
the unbounded alphabet without truncating the path lengths.
Applying log to x∈[1,2] and translating on the circle keeps
the same bounds up to absolute factors.

## Cover for five primes and a sparse remainder

For this proof take σ=0.9999. The same covering argument applies
once (4) is established. Here we retain the residue modulo an
odd prime **even if it is allowed as a multiplier**. In exchange
we require the current prime to avoid only zero, always valid
after deleting the paths through small bases.

Let M be a product of consecutive odd primes starting with 3 and
ending at most at 17. Start v at the indicator of units modulo M.
For each step apply the operator

    v_new(y) = 1_{gcd(y,M)=1} ∑_o o^(−σ) v(oy−1 mod M),

over all even positive o supported on 2 and S. The n-th iterate
counts the available length-n words by weight. A uniform bound
strictly below 1 on its maximum for some n forces geometric
decay in blocks by positivity, proving (4) after summing over the
finitely many starting states. No distinctness or primality test
beyond avoiding zero enters this upper bound.

The [integer enclosure](check_endpoint_pairs.py) considers
membership of 3 and 5 among the five allowed primes, then
branches on the next prime only when necessary. At each node
the allowed primes dividing M are exactly the included ones.
Every unknown prime is larger than the last sieving prime.
For the remaining k slots, the product of geometric sums is
bounded by using the k smallest possible remaining primes.
Multiply this upper bound by 1.001 for the optional set T.
For any product greater than one
from these remaining primes, the action is only to
replace y by another unit modulo M before the known multipliers
act. Hence we add the maximum over unit starting states times
the geometric product minus one, meaning (product−1)·maximum.
This works even if the remaining primes vary with n.

Here are the rounding details. Put C=10^8 and c=1.0001, so
c^10000>2. Bound b^(−σ) by c^bitlength(b)/b for each tested
prime b. The compulsory first 2 uses c/2. For each optional
geometric series, including further powers of 2, the weight w
rounded upwards to units of 1/C is ≤0.51. Start with the shifted
array v(y−1). To sum over exponents 0 through 31 apply

    f(y) ↦ f(y) + w^(2^i) f(b^(2^i)y mod M),      i=0,...,4.

All arrays include nonunits at this stage. The formula simply
groups the five binary digits of the exponent, and works even
when b divides M. Before starting the next series add the input
maximum divided by C, rounded up, to bound the omitted tail by
0.51^32/0.49 < 1/C times the input maximum. Only after including
the mandatory 2 is the unit restriction imposed on y. All array
rounding is upward with checked integer products. The check
certifies a strict contraction of the exact operator by an upper
bound on one block starting from ones. Iteration of rounded
arrays to arbitrarily small scales is unnecessary.

The [replay](endpoint_pairs.log) lists the included primes, number
of unassigned slots, modulus, block length and upper bound in units
of 1/C. Every branch finishes with modulus at most 255255.

## Counting exponents by rotation

Fix a class z and one available odd base r, and fix the exponents
of all the other odd bases. There are O_l(L^(l−1)) choices for
those exponents. Indeed cofactor exponents are ≤L and if p is
odd then h log p differs from log z by at most L+1 by (3).
Put w=log r. The exponent j of r lies in an interval of length
≤(L+1)/w, possibly far from zero. For each j, (3) determines
at most one binary exponent t, since 1<x≤2. Moreover

    j w modulo 1 lies in a translate of the cover of log x.

We show this allows O(L/log L) choices uniformly. For w≥log L
use the interval length alone. Otherwise put α=w−floor(w) and
Q=floor(√L). By the pigeonhole principle there are coprime
integers b,d with 1≤d≤Q, 0≤b≤d and |dα−b|≤1/Q, reducing
the fraction if necessary. In any d consecutive indices the
points jα are within 1/Q of a translated grid of mesh 1/d.
The translation absorbs the starting index. Use the cover
with D=d. Each arc meets O(1) such points, so the count is

    O((L/w+d)d^(σ−1)) = O((L/w)d^(σ−1)).

Use [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
over the rationals on r/2^floor(w) and 2, with exponents d,−b.
The product differs from one by unique factorisation, and its
difference from one is O(1/Q). The two logarithmic heights
are O(w) and O(1), so log Q ≪ w(1+log d). Normalising r
before applying the theorem keeps both exponents ≤d. Hence

    d^(σ−1) ≪ exp(−c log L/w)

for an absolute c>0. Since t exp(−ct) is bounded for t≥0,
the count is O(L/log L). For fixed r it is O_r(L^(1−γ))
for some 0<γ<1. This is the only external logarithmic forms
input to the improvement.

## Summing the classes

We have at most O_l(L^l/log L) paths per class, or O_r(L^(l−γ))
in the fixed case. Distinct classes at a fixed d have H separated
by at least (log N)/4 and H≤√(14NL)/(e/d), as in
[EndpointInterval](EndpointInterval.md#a-bound-on-the-weight-carried-by-any-one-u).
Summing the resulting arithmetic bounds over e/d costs
O(NL/log N) total weight per unit of class multiplicity. At
least N/3 weight remains. Thus

    L^(l+1) ≫ log N · log L,    or    L^(l+1−γ) ≫_r log N

in the respective cases. Choose L a sufficiently small fixed
multiple of (log N · log log N)^(1/(l+1)) or
(log N)^(1/(l+1−γ)), respectively. Both are o(log N). The
contradiction proves (1) and (2).

## Verification and limits

[Lean](EndpointCover.lean) checks the affine identities, the
interval at the first overflowing letter and the modulo-three
step ([axioms](EndpointCover.log)). The transition sums use
exact rationals or integer upper enclosures with NumPy. The cover and the asymptotic
deductions are written arguments. A large internal prime set
can invalidate (4), and B has no corresponding upper bound.

    bash check_endpoint_cover.sh
    python3 check_endpoint_cover.py
    python3 check_endpoint_pairs.py

[ReverseColumns](ReverseColumns.md) removes the restriction to five
internal primes for every fixed bound on their number and improves
the gain when the whole set of frequent primes has bounded size.
