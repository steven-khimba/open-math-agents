# A fixed block of large exponents costs at most one doubling in height

**Conditional result for Erdős 1052.** Uses the rational-point
truncated Vojta input and torus argument in [PrefixTorus](PrefixTorus.md).
The external inputs have not been independently verified here.
All logarithms are binary.

Order the full powers X_i = p_i^{e_i} of n increasingly, including
the power of 2. Put m = ω(n), H_i = log X_i and

    C_i = ∏_{j≥i} (1+1/X_j) = L_i/I_i   in lowest terms,
    D_i = log L_i.

For each fixed r ≥ 1 and ε > 0 there is a constant K such that
if i+r ≤ m and e_i,…,e_{i+r−1} ≥ K, then

    H_{i+r} ≤ (2+ε) D_i + K log(2m).                                 (1)

There is no bound on n, a = ν₂(n), the ratios of consecutive
powers, the supplier graph or primes appearing in C_i. The factor
2 in (1) is independent of r. The elementary iteration instead
allows a factor 2^r. The threshold K depends on r.

An application below forces a positive proportion of bounded
exponents whenever log log n is comparable with m. There is
also a quantitative bound for the entropy of the lengths of
the intervening runs.

## A rational function of independent powers

Take a scale U → ∞. In the rational sequence field at this scale
put k equal to the subfield of height o(U). Use the ultralimit
notation and geometric conventions of PrefixTorus. Let Y_j be a
fixed nonempty list of powers of distinct primes with exponents
tending to infinity and log Y_j/U tending to y_j > 0 and finite.
Let C be a rational sequence with h(C)/U tending to D < ∞ and
set F = ∏_j (1+1/Y_j). Suppose

    −lim log |C/F−1| / U > max(2D, max_j y_j).                      (2)

Then C = F in the sequence field.

First, the Y_j are multiplicatively independent modulo k* by
their disjoint prime supports. They have log radical o(U), so
are algebraically independent over k by the torus argument in
[PrefixTorus, part 3](PrefixTorus.md#3-separating-rates). The
approximation proof there in part 1, applied just to this tuple,
makes C algebraic over k(Y_j). Otherwise its precision would be
at most 2D. In part 2 the finite étale conclusion comes before
the denominator assumption is used. It gives

    C = A(t)/B(t),     t_j = p_j^{floor(e_j/s)}

for some fixed s ≥ 1, with coprime polynomials A,B over k.
Here Y_j = p_j^{e_j}. Indeed each of the finitely many torus
characters generating the extension has some fixed power equal
to a monomial in Y times a small constant. Take s divisible by
all these powers and divide each character by the corresponding
monomial in t. The result has a small power, hence is small.
In particular Y_j is t_j^s times a member of k*. The t_j are
again algebraically independent.

We use the following height identity for this reduced pair,

    D = max_{t^b occurring in A or B} Σ_j b_j y_j/s.                 (3)

Here is a justification including cancellation in the reduced
fraction. At the real place each polynomial has log rate equal
to its maximum term rate by part 3 of PrefixTorus. Clear all
small coefficient denominators at cost o(U). At the primes
p_j, one of A,B has a term independent of t_j by coprimality.
Part 4 of PrefixTorus, specifically its local term comparison
on the small set of supporting primes, bounds the positive
order at p_j of that polynomial by o(U) in weighted units,
using this term. Thus no appreciable common factor is lost
there.

At other primes use the torus with the coordinate axes as
boundary. Its truncated count and log canonical height are both
o(U). On the open torus the common zero locus of A,B has
codimension at least two by coprimality. Principalise their
ideal on a resolution retaining the reduced inverse boundary.
Every divisor of the principalised ideal over the open torus
has positive log discrepancy, since it is exceptional over a
smooth variety with no boundary there. On a total model one
can first shrink the small-parameter base so the pair is
regular and coprime on every geometric generic torus chart,
then work over a good open of that base with the same
codimension bound. The discarded base is covered by a divisor
of height o(U). The log discrepancy has height o(U) by
saturation under resolution, as in [SaturatedPaths](SaturatedPaths.md).

For precision, take the total model to be a smooth projective
small-parameter base times the product of lines, with the
complement of the good base open covered by a resolved base
boundary. Resolve the common ideal after clearing coefficient
poles and homogenising the pair to the same multidegree.
Components of its divisor lying over the old boundary are
bounded by a fixed multiple of the pullback of that boundary.
At primes other than the p_j the sum of those boundary local
heights is o(U), since the torus coordinates are units and
the base has small height. All remaining components are
bounded by a fixed multiple of the effective log discrepancy.
At these primes the evaluated order of the ideal is the
minimum order of the two polynomial values, up to base and
metric errors of total weight o(U). This follows by using the
affine coordinate frames where all t_j are units and accounting
for the common coefficient denominators on the base. This
proves the asserted negligible common factor and (3).

Choose a term t^b of B of maximal rate. Its rate is D by
(3), since C tends to 1. For each j, some term of A or B must
have exponent at most b_j−s in coordinate j. Indeed, otherwise
in B F the term coming from t^b/Y_j cannot cancel. Any other
term giving that character and omitting 1/Y_j would have to
come from a term of B with j-exponent b_j−s. If it uses
1/Y_j and other inverse factors, its B term would exceed
the maximal rate, since all y_i are positive. Nor can A have
the stated character. Its rate D−y_j in A−BF contradicts
(2) by part 3 of PrefixTorus. Since all exponents of A,B are
nonnegative, b_j ≥ s for every j. Hence

    D ≥ Σ_j y_j.                                                      (4)

If C differs from F, ordinary rational separation gives precision
at most D + Σ_j y_j ≤ 2D, a contradiction. This proves the
claim. The argument does not require the denominator of C to
have small radical.

### A finer alternative when the initial radical is small

In the proof above the transcendental case actually bounds
the precision by lim log rad(num(C) den(C))/U. Indeed this
is the full old count on the C-line with its two axes, while
the Y-lines cost o(U). Consequently if C ≠ F and the precision
P is strictly greater than max_j y_j then either

    P ≤ lim log rad(num(C) den(C))/U,

or else (4) holds and P ≤ D + Σ_j y_j. Here num and den
mean the reduced positive numerator and denominator for C > 0.
The second case also gives D ≥ Σ_j y_j independently of P.
All limits are taken on the chosen ultrafilter.

## Proof of the block estimate

If (1) fails for arbitrarily large K, set U = H_{i+r}.
Then log(2m) = o(U), and D_i/U has limit at most 1/(2+ε).
Pass to limits for all the r intervening heights divided by U.
Move factors of rate zero into C by dividing C_i by their
abundance factors. This changes its height by o(U). Take the
positive rates strictly below one as the Y-list and leave all
rows of rate one in the omitted suffix. There is at least one
omitted row. By the product formula for the abundance and
log(2m) = o(U),

    0 < C/F − 1 ≤ 2^{−U+o(U)}.

If the list is empty this contradicts rational separation from
one immediately. Otherwise (2) forces C = F, again impossible.
This proves (1).

## Counting runs of large exponents

Let n tend to infinity through unitary perfect numbers. Pass
to a subsequence on which the following limits exist,

    θ = lim (log log n)/m,
    x = lim_{K→∞} lim #{i : e_i < K}/m.

One can always do this by a diagonal extraction. Then

    θ ≤ x g(1/x) ≤ x (1 + log(1/x))       for 0 < x ≤ 1,             (5)
    θ = 0                                 for x = 0.

Here g is linear between consecutive nonnegative integers,
g(0) = 0 and g(r) = log(2r) for positive integers r. For
example θ ≥ 1/2 forces x ≥ 1/8, θ ≥ 3/4 forces x ≥ 1/4 and
θ ≥ 0.9 forces x ≥ (0.9−log(3/2))/(2−2log(3/2)) > 0.379.
For x ≥ 1/2 this calculation gives θ ≤ 1. In particular
if all but a vanishing fraction of exponents escape every
fixed bound, then log log n = o(m). Conversely θ bounded away
from zero forces a positive fraction of bounded exponents
uniformly, with some fixed bound depending on that separation.

Indeed H_i ≤ D_i + log(2m) follows from C_i−1 ≥ 1/I_i
and 1−1/C_i ≤ m/X_i. Also D_{i+1} ≤ D_i + H_i by clearing
the rational factor. Consequently m tends to infinity, since
D_1 = 1 and bounded m would bound all heights. Fix an integer
k and ε > 0. Take the maximum K required for (1) at lengths
1,…,k. Add a fixed multiple of log(2m) to all D_i to form
V_i, sufficient to have

    H_i ≤ V_i,      H_{i+j} ≤ (2+ε)V_i

for every 1 ≤ j ≤ k whenever the preceding j rows starting
at i have exponents ≥ K. Thus a piece of r ≤ k+1 rows whose
first r−1 exponents are ≥ K multiplies V by at most
2+(r−1)(2+ε) ≤ (2+ε)r. This follows by adding the individual
height bounds. The last row may have any exponent. Grouping
it with the preceding run avoids charging a separate doubling.

Only the first h = m−1 rows need be processed to estimate H_m.
Let l be the number of exponents < K among them. Start a new
piece after each such row, splitting also when the current
piece reaches length k+1. Let r_1,…,r_b be the positive piece
lengths. Thus b ≤ l+1+floor(h/(k+1)), and summing the log
costs gives the more precise estimate for h > 0

    log H_m ≤ log V_1 + b log((2+ε)h/b)
                − b KL(uniform_b || (r_j/h)_j).                      (6)

Here KL is relative entropy in bits. This is simply the identity
obtained by summing log((2+ε)r_j). In particular uneven lengths
reduce the bound.

For the limiting calculation pad the list with zeros to
B = l+1+floor(h/(k+1)) entries. The successive slopes of g
are nonincreasing, starting with 1,1,log(3/2),…. Concavity
bounds the total contribution by B g(h/B) + b log(1+ε/2).
Divide by m and use log log n ≤ log H_m + log m. For each k
we may increase K to at least k. First take the subsequence
limit, then let k grow and ε tend to zero. Since
log V_1 = O_{k,K,ε}(1+log log(2m)), we obtain θ ≤ x g(1/x),
with the continuous interpretation at zero. Concavity of the
logarithm gives g(u) ≤ 1+log u for u ≥ 1. This proves (5).

The bound leaves families with many bounded exponents, and also
families with log log n = o(m), unrestricted. It gives no
absolute upper bound for a.

The same counting proof is local. For any interval of rows
with starting log numerator D, log of
the largest height in that interval is at most
log(D + K′ log(2m)) plus the run cost on the right of (6)
after deleting log V_1. Here K′ depends only on k and ε.
Indeed the geometric proof of (1) only needed positivity of
the remaining factors and the bound m on their number.
One may even take an arbitrary ordered sublist of increasing
full powers and compute its own initial reduced numerator.
This permits use inside a component after deleting payments as
in [ComponentLedger](ComponentLedger.md), with D bounded by the
external input plus one for a component of odd rows.

## Finite checks

An inline Python test enumerated every binary pattern of
lengths 1 through 13 at k = 1,2,3,5,8,13. It verified the
piece count, relative entropy identity and
concavity bound for all 98,292 choices using floating logarithms
with tolerance 10⁻¹⁰. On the five unitary perfect numbers used
in [Entropy5](Entropy5.md), exact rational arithmetic verified
the one-row bounds for X_i and the numerator of C_{i+1}, and
108 suffix comparisons with a strict positive tail, including
the rational separation inequality. These tests concern the
finite accounting, not the geometric inputs or the existence
of a computable threshold K.
