# A proposed linear bound for split heights

Use the notation of [Binary13](Binary13.md). The proposed bound is

    Σ_{v∈S} H_v ≪ 1 + Σ_{v∈E} H_v.                                 (1)

Here S counts all split odd targets. E consists of odd branching
rows, rows paying at least nine binary units and splits other than
two equal payments. No other restrictions are imposed. Consequently
a family in which these exceptional rows have negligible total
log height relative to the growing total on splits is excluded.

This is conditional on the rational-point truncated Vojta input
and the relative height argument below, in addition to the earlier
Binary13 inputs. It needs independent review. The new point is a
restriction on mergers, allowing the exponent two in Binary13 to
be replaced by one.

## The merger obstruction

Use clean arcs between equal splits outside E as in Binary13.
Label a vertex by its packet x, with full power x². We claim:

**Above an absolute bound on y, if two clean arcs x→y and X→y
meet at y coprime to 15, there is no clean arc into either x or X from another such
vertex.**

Suppose otherwise along a sequence, using H=log₂ y as scale.
Pass to subsequences throughout, and use the small field k of
rational sequences of height o(H) as in
[VojtaTwoSteps](VojtaTwoSteps.md#working-with-generic-sequences).
Binary13 gives every displayed packet log between a positive
constant times H and O(H). At most one of the two arcs is long.
Choose X on a short arc, so for fixed integers j,D' we have

    X² = 2^j y − D',     1≤D'<2^j.

For x use x²=2^h y−D. If h is unbounded, pass to h tending to
infinity. The prefix and suffix calculation of Binary13 gives

    x² − A² = 2^h (y−R)

with A=1 or 89 and a fixed rational R in (0,1]. Indeed reverse
the bounded suffix, then the run of ones and the bounded prefix,
evaluating at 1 at the run. The two last payments u and u'
are distinct, since equal last payments into the same packet
give the same supplier. The forward suffix applied to 1 gives
R in (2^(−u),2^(1−u)], while D'/2^j is in
[2^(−u'),2^(1−u')). If the intervals touch with R at its
upper endpoint and D'/2^j at its lower, then R=2^(1−u)
and D'=2^(j−u'). Oddness forces j=u', hence u'=1 since
the short arc then starts with a square. Thus u=2. This
case cannot occur: the two last payments are congruent modulo
four, by the modulo five argument below, unless y has base 5.

We may discard arcs ending at the bases 3 and 5 for this claim,
adding their starts to the bounded exceptional list in the
summation below. Thus the claim is for y coprime to 15.
Along either arc every entry before the endpoint is 1 modulo
three and every payment before the last is odd. Starting from a
square the residue modulo five before each payment is 1 since
a step of size 3 or 7 would give 4 and then a multiple of five.
Thus 2^u y≡2^u' y≡2 modulo five, giving the assertion.

## No merger with a positive-rate binary sum

Suppose h/H has positive limit. Then

    x² − A² = U (X²+C),     U=2^(h−j),     C=D'−2^j R ≠ 0.

On the product of two projective lines mark infinity and the
two roots of the indicated quadratic on each factor. If x,X
were algebraically independent over the rationals, the truncated
inequality would give

    log x + log X ≤ log rad(|numerator(X²+C)|) + o(H)
                   ≤ 2 log X + o(H),

because the union of the two quadratic supports adds only a
fixed list of primes. This is impossible as log x−log X∼h/2.
Pass to the smooth projective curve of the two coordinates.
Mark their poles and every zero and pole of U. The truncated
count is o(H) by integrality and the power of two. By the
curve inequality, genus is zero and there are at most two
geometric marked points. There are exactly two since U is
nonconstant, so they are rational as its unique zero and pole.
The curve has rational points and admits a rational parameter T
with U=a T^d for a fixed rational a≠0 and d>0. The coordinates
are Laurent polynomials in T. At our points |T| tends to
infinity and denominators of T are bounded by U=a T^d and
integrality of U. Both Laurent polynomials are ordinary
polynomials: their nonnegative parts have bounded denominators,
whereas any nonzero negative part tends to zero, contradicting
integrality.

Write x=f(T), X=g(T). Substitute T=s² and factor over the
algebraic closure:

    (f(s²)−√a s^d g(s²))(f(s²)+√a s^d g(s²)) = A² + a C s^(2d).

Since f(0)=±A, f(T)−f(0) is divisible by T^d. Thus each
nonconstant factor has degree at least d. If both are nonconstant
they both have degree d, impossible since f(s²) has degree at
least 2d. If one is constant the other is a constant multiple
of the right side, and subtraction makes g(s²) a monomial of
degree d. Then X² is a fixed nonzero rational multiple of U,
impossible for odd X and unbounded h. This proves h=o(H).

## A conic with conjugate poles

Now put

    x² − U X² = F,        U=2^(h−j),       F=U D'−D.

Both coefficients belong to k since h=o(H). F cannot vanish:
the odd D,D' then force h=j, D=D' and x=X. Moreover h−j
must be odd, since otherwise factoring the difference of two
rational squares gives two nonzero factors of product F, with
denominators of log o(H) and one factor of positive log rate.
Thus the smooth conic over k has two conjugate poles at infinity,
as √2 is not in the rational sequence field.

Write W for either x or X. Its degree-two projection on this
conic has two simple poles and branch values whose squares are
F if W=x and −F/U if W=X. No rational sequence r with 0<r<1
can have square equal to that branch square. For W=x,
F is integral when h≥j, and otherwise its two-adic valuation
is the negative odd integer h−j. For W=X interchange the arcs.
In the case r=1
we allow a double fibre and count its support just once.

## A third arc

Suppose a clean arc z→W exists. It has z²=2^m W−D'' with
1≤D''<2^m. If m=o(H), adjoining z to the conic gives a
degree-two cover ramified at both poles and the two distinct
zeros of W−D''/2^m. Thus this curve has genus one by
Riemann–Hurwitz. Marking the poles gives positive log canonical
degree but negligible truncated count, a contradiction.

If m has positive rate we instead have

    z² − B² = V(W−R'),     V=2^m

with B=1 or 89 and a fixed R' in (0,1], as before. We first
show that z is algebraic over the conic field over k. Otherwise
use the product of the conic and the z-line, marking on the
conic the two poles and the reduced fibre over R', and on the
line infinity and ±B. If the fibre has r distinct geometric
points, its height is (r/2) log W+o(H). The two poles cancel
the canonical degree on the conic. The total log canonical
height is therefore

    (r/2) log W + log z + o(H).

The truncated count is at most (r/2) log W+o(H), since
outside the primes of bad reduction and 2, the two sets of
zero contacts coincide, and the pole count is negligible.
This is a contradiction.

On the resulting curve mark all poles of x,X,z and all
zeros and poles of V. Again the count is negligible, so at
most two geometric points are marked. The preimages of the
two conic poles already use both and are conjugate over k:
there is exactly one geometric point over each. A nonconstant
V would have its unique zero and unique pole there, impossible
by conjugation. But V is not in k and k is relatively algebraically
closed in the rational sequence field. This proves the claim.

### Relative height input

The preceding conic and curve arguments use the generic total
model method of [ThirdStep10](ThirdStep10.md#independence-for-two-different-small-pell-labels)
and [VojtaTwoSteps](VojtaTwoSteps.md#working-with-generic-sequences).
In detail descend all coefficients and relations to a finitely
generated subfield of k and resolve a projective total model
over a smooth model of those coefficients. Work over an open
base where the smooth fibres, reduced horizontal markings,
normal crossings and maps have good models. The excluded base
divisors cost o(H) in height and prime count because the base
coordinates are small. Vertical corrections to canonical and
boundary divisors likewise cost o(H), being bounded by pullbacks
of effective base divisors. Ample heights on each fixed model
are O(H) by rational expressions, and the points are generic
by the choice of function field, including equations witnessing
any dependence when descending. This applies the rational-point
truncated inequality to the total model. A positive degree on
a generic curve gives positive height rate by comparing a
sufficient multiple to the pole divisor of a coordinate of
positive rate, clearing vertical poles. For the conic fibre
height formula, twice its reduced fibre divisor is linearly
equivalent to r times the pole divisor of W by genus zero.
The degree-zero canonical plus poles is also trivial. These
relative uses of the inequality are proposed deductions and
require independent verification.

## From the obstruction to (1)

Cut unclean arcs and arcs ending on 3 or 5 at equal splits
outside E. There are boundedly many. Cut outgoing arcs also
at bounded packet heights, with a threshold large enough for
the merger obstruction and Binary13 growth estimates. These
cuts have total starting log height O(1+Σ_E H_v), by the final
forward tracing argument of Binary13 for the bounded number
of unclean or small-base cuts, and by distinctness for the
bounded-height cuts.

In the resulting reverse trees, a two-child vertex has only
leaves as its children by the merger obstruction. Before that
last fork the tree is a single chain. Log packet heights on
a chain sum to O(1+log y) for final packet y, since every
two forward arcs grow log height by a factor at least 1.49
and a single step loses at most O(1). The two leaves cost at
most the same order. For roots entering E add these estimates
over packets, whose logs sum to at most the full log height
of the target. Other roots are the cuts and the bounded sinks.
This proves (1), and the same chain estimate gives

    |S| ≪ 1 + Σ_{v∈E} Σ_{y paid into v} log(1+log y).

For the bounded number of extra cut starts use the maximum
terminal packet height reached by tracing forward, as above.
The bound still allows arbitrary total exceptional height.
It does not establish finiteness.

## Covering the full binary budget

With the additional primitive-root density input of
[EightSteps (6)](EightSteps.md#a-uniform-height-estimate-on-each-path),
write a=ν₂(n). Then

    a ≪ 1 + Σ_{v∈E} H_v,
    log₂ n ≪ 1 + Σ_{v∈E} H_v².

For the second inequality one can use Binary13 alone with the
density input and omit the proposed merger obstruction.

Indeed remove S and E and also the bounded sinks with t≤8.
The remaining odd vertices form disjoint unary strings, each
with one outgoing packet y into a removed row at the bottom.
There are no cycles by strict decrease at whole targets.
Read each string backwards from y by w↦2^u w−1 through steps
u≤8. Its maximum log height is O(log y) by EightSteps,
discarding the first step if necessary. Since w−1 grows by
at least 2^u at each step, the total u on the string is
O(log y) and the total log height O((log y)²). Sum over
incoming packets at each removed row. Their logs sum to at
most its log height, and their log squares to at most its
squared log height. Include the removed rows themselves via
t_v≤1+H_v and use Σ t_v=a+1. The first estimate now follows
from (1), and the second from Binary13.

In particular if no odd row branches, every split is into two
equal payments and every binary payment is at most eight, the
second estimate alone bounds n absolutely. More generally the
first estimate excludes total exceptional height o(a) as a grows,
even with unrestricted payment sizes and multiplicities.

## Local control

Starting at x² for odd 7≤x≤300000 coprime to 15, iteratively
take the odd part after adding one. Stop before a payment over
eight, an entry divisible by 3 or 5 or the value one. Allow
composite entries and retain every possible end packet.
Among 164,788 distinct packets there were 111 unordered pairs
of paths to the same packet with different final payments.
All differed by exactly four as required. In 29 pairs at
least one starting root was itself an end packet. This checks
only the residue restriction, and illustrates why the proposed
merger obstruction is asymptotic. It is not a test of the
relative height arguments.
