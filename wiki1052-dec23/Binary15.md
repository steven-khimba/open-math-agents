# Charging a split by its prime base instead of its full power

Use the hypotheses and inputs of [Binary14](Binary14.md), including
its proposed merger argument. This is a conditional written deduction
for review. All logarithms are binary. For a unitary perfect n put
a=ν₂(n), X_v=v^e_v, H_v=log X_v. Among odd rows put

* B = rows branching to at least two odd targets or paying at least
  nine units to 2,
* S = targets receiving payments from at least two different rows,
  including the binary row when it pays them,
* U = targets in S outside B whose payments are not two equal halves.

Then

    Σ_{v∈S outside B} H_v ≪ 1 + Σ_{v∈B∪U} log v,
    Σ_{v∈S} H_v ≪ 1 + Σ_{v∈B} H_v + Σ_{v∈U} log v.                (1)

With the primitive-root density input of [EightSteps](EightSteps.md)
the left side of the second bound can be replaced by a. In particular as a grows, if
the rows in B have total height o(a), the radical of U must have
log height ≫ a. Moreover for some fixed K the same is true
on restricting U to **powers of two from 4 through K**.

The new step is a limit on how many copies can arrive along paths
from a previous split. It uses only the product-of-lines and curve
cases of the stated truncated Vojta input over the rationals, the
Subspace Theorem and the earlier finite path calculations. The
relative conic argument of Binary14 is needed for summation.

## The paths and their incoming powers

From a split outside B with an odd output, follow that output
through whole unary rows outside B until first entering another
split, B or a sink with no odd output. All intermediate powers
strictly decrease. If y=p^k is the incoming packet at the endpoint
and W is the full power at the start, then

    W = 2^h y − D,        1≤D<2^h,                                  (2)

where h is the sum of the binary payments along the path before
the endpoint. We claim uniformly

    log W ≪ log y,           k≤3 for all sufficiently large y.       (3)

The estimate on heights when W is a square is [Binary13 (2)](Binary13.md#the-two-square-residues)
and its extension to unclean arcs in the final section there.
That proof uses the split at the start only to obtain a square.
The actual packet size entering that start is immaterial.

For odd exponent e≥3 at a split W=q^e, its odd output is a
power of one prime. If q+1 has an odd factor l, then the odd
integer (q^e+1)/(q+1) is a power of l, which by lifting divides
e. But the quotient is larger than e for q≥3 and e≥3.
Hence q+1=2^t with t≤8. This confines q to a fixed finite set.

On any sequence of these odd powers with log W growing, h=o(log W).
Otherwise all but O(1) of h is in one run of ones, by the finite
part of the [EightSteps argument](EightSteps.md#a-uniform-height-estimate-on-each-path)
as used in Binary13. Reversing the fixed initial steps from this
run gives W≡c modulo 2^(h−O(1)) with c a fixed positive integer
on a subsequence. The Subspace Theorem gives ν₂(q^e−c)=o(e)
as in [Binary13](Binary13.md#removing-the-bounded-number-of-unclean-starts).
This proves the height bound, including when a bounded y is
hypothesised and W is unbounded. Rational abc on W+D=2^h y
then forces k=1 eventually, since log rad(W D 2 y) is at most
(log y)/k+o(log W) and log y∼log W.

## A square cannot send four copies through such a path

Suppose W=x² and y=p^k with k≥4 and y tending to infinity,
allowing k to vary. If h=o(log y), rational abc on (2)
gives an impossibility since

    log rad(2 x D y) ≤ (3/4+o(1)) log y.

Otherwise pass to h comparable to log y using (3)'s height
part. The long-run calculation gives on a subsequence

    x² − A² = 2^h (y−R),       A∈{1,89},      0<R≤1,               (4)

where R is a fixed rational. For clean arcs this is the prefix
and suffix substitution of Binary14. For clarity, in general
the run has cost h−O(1). The bounded initial steps and the
first 5000 entries of the run avoid the finitely many small
bases by the Subspace Theorem argument of Binary13. Thus the
initial calculation there gives A² when the run input is set
to 1. The suffix has bounded cost and sends 1 to R. Composing
the affine maps gives (4) exactly.

On the product of the x and y lines mark ±A and infinity on
the first, and 0,R,infinity on the second. The log canonical
height equals log x+log y up to O(1). The union of the finite
supports costs at most

    log |numerator(y−R)| + log p + O(1) ≤ (5/4) log y + O(1),

since x²−A² has no further prime support apart from fixed primes.
As log x≥(1/2−o(1))log y, the rational-point truncated inequality
forces algebraic dependence over the rationals on a subsequence.

On the normalised projective curve mark all poles of x,y and
all zeros and poles of (x²−A²)/(y−R). Their truncated count
is bounded by integrality and the power of two. As in
[Binary14](Binary14.md#no-merger-with-a-positive-rate-binary-sum),
the curve is rational with the two marked points the unique
zero and pole of this quotient. In a rational parameter T,

    2^h = a₀ T^d,       x=f(T),       y=g(T),

where d≥1, a₀ is a nonzero rational, and f,g are nonconstant
rational-coefficient polynomials. Indeed they are Laurent
polynomials and |T| grows with bounded denominators, ruling
out any negative part by integrality. The rational values of T
have numerator and denominator supported on a fixed prime set.

Write g as a rational constant times a product of distinct
irreducible polynomials with multiplicities. There is only
one distinct factor. To see this, each nonconstant factor
evaluated at T grows in absolute value with bounded denominator.
Outside a fixed prime set the values of different factors are
coprime by resultants. To exclude growth on the fixed set,
apply the truncated inequality on the T-line marking 0, infinity
and all distinct roots of g. Zero is not a root: otherwise
ν₂(g(T)) tends to infinity since ν₂(T) does, contradicting
oddness. If b is the degree of the product of the distinct
factors the resulting bound is

    b log |T| ≤ log rad(g(T)) + o(log |T|).

Thus p escapes the fixed set. For all but one factor this
would leave only fixed-set support. In fact to exclude that
possibility apply the same bound separately to each irreducible
factor, with the fixed-set primes contributing O(1) to the
truncated count. Every factor must therefore contain p, proving
uniqueness. Write g=c P^r with P irreducible of degree l≥1.
The displayed bound with b=l and log p≤(log y)/4 forces r≥4.

## The polynomial obstruction

We have the identity

    f² − A² = a₀ T^d (c P^r − R).

Let m=deg f, so 2m=d+rl. Write f=f(0)+T^d Q, since f(0)=±A
is nonzero, and let q=deg Q=m−d. In particular q≥0.
Set L=A²−a₀ R T^d. The polynomial

    2L f' − L' f

is divisible by P^(r−1), by differentiating f²−L and eliminating
f². It is also divisible by T^(d−1), coprime to P. It is
nonzero because f²/L is nonconstant. Comparing degrees gives

    (r−1)l ≤ m,        d≥(r−2)l,        q≤l.

On the other hand

    c P^r = J + (1/a₀) T^d Q²,       J=R+2 f(0)Q/a₀.

Here J(0)≠0 by P(0)≠0. Differentiating gives T^(d−1)
dividing rP'J−PJ'. This is nonzero by deg J≤l<rl.
Hence d≤l+q≤2l. We conclude r=4.

Finally put T=s² and factor

    (f(s²)−√(a₀c) s^d P(s²)²)(f(s²)+√(a₀c) s^d P(s²)²)
        = A²−a₀ R s^(2d).

Each factor has degree at least d since its coefficient of
s^d is nonzero, using P(0)≠0 and f(T)−f(0) divisible by T^d.
They must both have degree d. Their sum has degree 2m>d,
a contradiction. This proves (3).

## Summing while counting only the prime base at the stops

Trace first only the vertices V=S outside B and U, so these
are equal splits with a single odd output. Follow their arcs
as in Binary14, stopping at B, U or sinks. At an endpoint
p in U the packets reaching it by these arcs have total
log height O(log p). Indeed (3) bounds k absolutely, and
for each k and each final binary payment t≤8 the last full
power must be 2^t p^k−1. This determines the last supplier
and hence the arc by reversing through unique whole inputs
to the first split. There are thus boundedly many arcs at p.
At B use the trivial total H_p, and sinks outside B have
bounded powers.

The proof of Binary14 bounds Σ_{v∈V} H_v by a constant plus
the sum of the incoming packet logs at those stops. This
includes the bounded number of discarded arcs: tracing a
large cut start forward by the growth argument of Binary13
reaches a terminal with final **packet** log at least a
constant times the starting log. Hence

    Σ_{v∈V} H_v ≪ 1 + Σ_{v∈B} H_v + Σ_{v∈U} log v.

Now take just one arc from every vertex of U with an odd
output. Its starting height is O(log y) by (3). At endpoints
in V or B the sum of log y is at most their full log height.
At U it is O(log p) as before, with no restriction on the
other suppliers, and sinks cost O(1) in total. This proves
(1) by addition. In fact the same fixed-packet counting at
B shows that the contribution of nonbranching low splits
can be bounded using only the log radical of B as well.

The final string summation of Binary14 gives the stated
bound for a. For the last assertion of the introduction,
let M=Σ_{v∈U} H_v. By (1), when Σ_B H_v=o(a) we have
Σ_U log v ≫ a and M≪Σ_U log v. Thus exponents above a
sufficiently large fixed K can account for at most half the
log radical of U. Odd exponents in U occur only at the
bounded Mersenne bases proved above, and an exponent-two
split necessarily receives equal halves. Moreover an even
exponent e=2^b r with b≥1 and odd r>1 is impossible in U.
Indeed q^(2^b)+1 has an odd factor and the same lifting
argument as for odd exponents applies to its r-th power
factorisation. This proves the claimed range.

This result leaves open a substantial total on branching
or high rows, and a substantial radical on unequal or
multiple splits of bounded even exponent. It does not
prove finiteness.

## Local controls

For odd primes q<350 and 2≤e≤8 with q^e≤10^10, an exact
replay iterated the odd part after adding one, stopping before
one, an output not a prime power, or a binary payment above
eight. The 75 retained steps had packet exponents one through
four with counts 70,2,2,1. The unique fourth-power packet
came from 239²+1=2·13⁴. Thus the large-y qualification in
the local claim cannot simply be dropped. This computation
tests local paths only. It also checked the Mersenne or
power-of-two exponent dichotomy on every retained starting row.
