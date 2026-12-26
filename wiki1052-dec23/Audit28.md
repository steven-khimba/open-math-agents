# Counting the next numerator without an irreducibility test

Under the field and height hypotheses of [Runs27](Runs27.md), with
its definitions of the radical rate R, diffuse rate Δ and visible
rate G at exponents coprime to six, we have

    R + 33(Δ+G) ≥ 34.                                               (1)

Thus in the tight case with G=0 the bound rises from 15 to 34.
The last numerator of a path can be counted in full even when
its factors do not give a new visible prime of the full rate.
We also count some of the companion factors of odd payments.

## Disjointness by distance from −1 at three

Call a standard mark the seed numerator or a numerator of type
Q or T on a path of [Runs27](Runs27.md). For this paragraph
allow any number of steps with the actual residue rules, without
the gap restrictions. For each fixed path the variable is
X=2^(a/3^(j+1)) at start j. The seed output is

    q₀=P(X)/(3J),        P(X)=X²−X+1,          J≡1 mod 3.

For every root α of any standard mark in its own variable,

    1/2 ≤ ν₃(α+1) < 3/2.                                           (2)

Use the valuation with ν₃(3)=1. Inverse values are integral
at three by the monic equations. The lower bound follows from
(α+1)²=3(Jq₀(α)+α). For the upper bound suppose instead that
ν₃(α+1)≥3/2. Since P(−1+y)=3−3y+y², the seed output is then
within order at least 3/2 of the rational value 1/J. In
particular it is not zero.

Propagate the rational reference 1/J through all subsequent
maps. It is integral at three and follows the actual residues.
Indeed Q sends units to D modulo three, T₊ sends one to one,
and T₋ sends −1 to one, by the expansion at −1. The error
retains order at least 3/2. This is immediate at Q and T₊.
For T₋ the two inputs z,z' are within order at least 3/2 of
one another, with z' rational and −1 modulo three. Thus

    P(z)−P(z')=(z−z')(z+z'−1),       ν₃(z+z'−1)≥1,

compensating the denominator three. Consequently the final
output cannot be zero, since its rational reference is a unit.
For the tested numerator use any allowed denominator of its
type, whether or not a visible output was found. This proves
(2) without any irreducibility assumption.

Each standard mark is squarefree and has no zero root. All
maps have rational critical points and carry real inputs to
real outputs. A critical point of the prefix therefore cannot
map to one of the nonreal simple roots of the final numerator.
Two standard marks on one path are disjoint because setting
the earlier output to zero leaves all later inputs real.

An additional mark at an odd step out of q_i is q_i+1. It
has only nonzero simple roots, since the seed critical point
and every later critical point have positive images, and the
maps preserve positivity. It is disjoint from all standard
marks on this path. An earlier zero leaves q_i nonnegative,
and q_i=−1 leaves later standard inputs real. The additional
marks are mutually disjoint, since the next output at a T
step from −1 is positive. Only add these marks when that T
payment is actually taken.

Every such additional root α has ν₃(α+1)≥1/2 by the same
inverse argument. At least half have order less than 3/2,
since the roots come in pairs α,1−α and their translates by
one sum to three. If the actual q_i is one modulo three then
**all** satisfy (2), since the same propagation would force
q_i(α) to reduce to one instead of −1.

For two starts, the earlier variable equals the later variable
raised to 3^k for some k≥1. Any later root β under discussion
satisfies ν₃(β+1)≥1/2, so expanding the cube at −1 gives

    ν₃(β^(3^k)+1) ≥ 3/2.

It cannot coincide with an earlier root counted by (2). The
argument is pointwise over the algebraic closure, using one
extension of the valuation. It persists on further common
subdivisions. We mark the entire union of the polynomials and
estimate its squarefree degree by these distinct roots. There
is no need to specify a subset of algebraic roots over the
coefficient field.

## How long to continue each path

Use weight w=2/3^(j+1). Follow the three retained steps of
Runs27 at each fixed start, including its rule of peeling
exceptional suffixes. Stop early at a missing mark or an
exponent coprime to six. Otherwise the four retained marks
including the seed have total rate at least 15w. Choose the
fourth step by the same exponent rule, again stopping early
for an exponent coprime to six.

If the proposed four-letter word contains at least two T
letters, mark that fourth numerator **in full** and finish
this path. Its rate is at least 16w. This does not require
irreducibility or peeling of the fourth step, since all its
prime divisors are in n. For each retained T and the proposed
T if present, the actual input q_i has odd exponent divisible
by three. Thus q_i+1 also has all its prime divisors in n.
The same is true of a retained T before a later peeled suffix,
because peeling removes a terminal string and replaces it by
a Q. Never infer the availability of q_i+1 merely from a Q
obtained by peeling.

The first two T letters supply at least 3w of additional
distinct roots. Index the inputs from zero. At i=0 the
entire extra mark counts and has rate w. If the next T has
index one, its input is again one modulo three, giving at
least 2w. At any i≥2 the half-count gives at least 2w.
If the first T has index one rather than zero, its half-count
already gives w, and the next gives at least 2w. Thus the
completed weight in this case is at least 34w.

If the proposed four-letter word has at most one T, its
fourth test is covered by Runs27. The possible words are
QQQQ, TQQQ, QTQQ, QQTQ, QQQT. For QTQQ the seed critical
value agrees through the initial Q, as in the final section
of Runs27. For every other word the general rules suffice.
Use its ordinary visibility or missing-mark test, including
the peeling convention. After peeling, resume from the
shortened word. Each replacement increases the number of
retained Q steps. Between replacements retained length grows,
so this process terminates. On reaching four retained steps
with visible outputs, stop early if the exponent is coprime
to six. Otherwise mark the fifth numerator in full, regardless
of its factorisation, and finish. The total is then at least
63w. In all cases a retained Q selected by peeling corresponds
to a divisor of the actual payment, as required for the marks.

## Summation and audit

Apply the simultaneous radical estimate on the binary line
of [Thirds13](Thirds13.md#simultaneous-accounting) to any finite
list of starts. Take the reduced union of the marks with
zero and infinity. All degrees are fixed for the finite list
at bounded R, and the coefficients have negligible log height.
Taking the squarefree part costs only negligible height by
fixed-degree polynomial arithmetic. The sum of the counted
root rates is a lower bound for R by the marked-line estimate.
For early stops count at least the seed of rate w, including a
missing seed as a mark.

All early charges use one missing irreducible polynomial or
one visible good exponent per start, with rate a power of two
times its w. Distinct starts have different three-orders of
their rates, so their early charges sum to at most Δ+G by the
same missing-mark and visibility arguments as Runs27. Passing
to all starts gives R≥34(1−S)+S for early weight S≤Δ+G.
This proves (1).

I found no error in the degree and accounting arguments of Runs27.
In its exceptional square case the rate after several peels really
must be based on the input before the entire suffix. In the
last TQT test at residue one, the unit after removal of −3
reduces to −1, as required. The initial single-Q gap allowed
in the final localisation does preserve subsequent tracking,
since the seed critical output starts at residue one.
I reran [runs27.py](runs27.py) and matched [the recorded totals](runs27.log)
of 321 irreducibility tests and seven divisibility tests across
100 cases. I also checked squarefreeness of the product of the
seed, all four standard marks and every companion mark q_i+1
for all 16 four-letter words at H=2, seed J=1, and each fixed
pair D∈{1,5}, later J∈{1,7}. All 64 products passed over ℚ.
These checks are finite. The new lower bound remains
conditional on the height and field assumptions.
