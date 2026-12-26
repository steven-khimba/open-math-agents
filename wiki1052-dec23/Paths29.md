# Simultaneous accounting for a whole tree of marks

Use the binary starts and conditional accounting of
[Runs27](Runs27.md) and [Paths28](Paths28.md). The separation
results below are polynomial statements. In particular they do
not assume any global bound on the number of branches.

After the seed p=P(X)/(3J₀), P(X)=X²−X+1, allow a finite tree
of the following maps on actual large odd primes:

    Q(z)=(z^h+1)/(2D),   T(z)=P(z)/B,   L(z)=(z+1)/M.

Here h≥2 is a power of two, D,B are odd and M is even. For T
use the usual denominators J or 3J for the signs + or − at
three, with J≡1 modulo three. Take either Q alone or any
subset of T,L as children. A fork is a vertex carrying both
T and L. The rules require each selected numerator to be
supported on n up to negligible factors. Internal vertices
use the full displayed map. A leaf may be just the numerator,
with no persistence or visibility assumption. The mark at
each vertex is its zero polynomial equation in X, clearing
the rational denominators. In particular a mark can have many
irreducible factors. Assume the usual negligible log heights
for all fixed coefficients.

**Full marks.** Every mark irreducible over the rationals
in its original X-coordinate can be counted in full at that
start, even against all the other branches, whether or not
their marks are irreducible. If all the marks are irreducible,
the sum of **all** their rates is a lower bound for R. This
includes arbitrary runs of linear steps, arbitrary switching
patterns and every realised fork. No extra subdivision test
is needed for separation itself.

**General marks.** On the path to a mark, break the word just
after every L. Count the blocks ending in L that contain a T
chosen at a fork, writing b for this count. Let c=0 if every
L input on the path is 1 modulo three, and c=1 otherwise.
This includes the final L, if any. For arbitrary marks one can
simultaneously count at least

    2^(−b−c) times the rate of the mark.                            (1)

The last unfinished block costs nothing. Use factor one for
all irreducible marks. In particular with at most one L per
path every leaf keeps at least a quarter of its rate, or half
if the linear inputs have positive sign. For the seed itself
use factor one.

**A stronger side-branch count.** On a Q,T path take any
collection of forks with input z≡1 modulo three and full
irreducible linear marks. If y=(z+1)/M is visible and has
even exponent, count the whole terminal mark y^h+1, with
no loss even if it factors. If y has odd exponent divisible
by three one may instead count at least half the terminal
mark P(y). In units of the rate of z, these give extra charges
including z+1 of at least

    1+h    for an even side exponent,
    2      for an odd multiple of three.                            (2)

The mixed contribution is three if no earlier selected fork
precedes it. Any missing linear child of full persistence
or good exponent can instead be used for the early charges
of Paths28. We give below a full persistence criterion for
the linear child immediately following any T. In particular
it is available at every consecutive pair of T steps along
an admissible Runs27 word. This allows additions to the main
path at every such pair, with no bound on their number.

## The dyadic condition at a fork

All inverse values at roots of these marks are integral at
two and three by the monic equations. At two use the condition

    ord₂(z−1) ≥ 1.

Both Q and T preserve it in the forward direction. For Q use
(1+2u)^h≡1 modulo four. A root on the L side of a fork must
satisfy the condition there, since z=M y−1 with y integral.
The assertion includes a root of z+1 itself, taking y=0.

For a root of a mark on the T side, at the T inversion the
two preimages are z and 1−z. They cannot both satisfy the
condition. Both lift all the way back to roots in X, with
equal numbers of lifts. Indeed these polynomials have simple
roots. Each critical point of a map in its input is real,
its output positive, and each later map takes positive
reals to positive reals. The seed has this property too.
Thus a critical point cannot lead to zero, and the same
positivity gives nonvanishing at X=0. Distinct ancestor and
descendant marks cannot coincide at a root.

If the entire mark on the T side is irreducible, its roots
are conjugate, so none can be shared with the L side. A
common root would make every conjugate a common root, whereas
the reflected choice fails the necessary condition. This
also deals with irreducible internal vertices that have many
branches below them. When asserting full cost for an
irreducible mark on the L side against a reducible T mark,
we count the common roots at that L mark and select only
protected roots of the T mark as follows.

For a reducible mark invert all steps starting from zero.
In each block counted by b, at the **last** fork where T
was chosen, use only inverse choices outside the dyadic
condition. At least half the choices remain, independently
for each prescribed downstream root. By contraposition of
forward preservation, every earlier T fork in the same block
now fails the condition too. In a block with no subsequent
L the endpoint zero already fails it. Thus the retained
roots of a reducible T-side mark miss every mark from the
opposite L side at every divergence. The fraction kept is
at least 2^(−b). No selection was imposed at the seed, which
is not itself a T edge of the tree.

## Across binary starts

At three every root α satisfies ord₃(α+1)≥1/2, by the seed
equation. After passing from a later start to an earlier one
the binary variable is raised to a positive power of three
greater than one, so this order is then at least 3/2. If a
mark is irreducible, the two roots α and 1−α over a chosen
seed output are conjugate, and cannot both have this larger
order since (α+1)+(2−α)=3. Thus an earlier irreducible mark
never shares a root with any later mark. For any reducible
mark one may retain half of the roots kept at two by the
same reflection, now choosing ord₃(α+1)<3/2. This does not
change any earlier dyadic condition, imposed only on the
outputs after the seed.

When c=0 no such loss is needed. A putative larger order
forces the seed output to agree with the actual one to
order at least one at three, as in Paths28. Agreement is
preserved through Q,T and now also through L since each M
is a unit there. At the final test a power root reduces
outside the prime field and a sixth root is at distance
order 1/2 from −1. A linear root is −1 while its actual
input is one modulo three. This proves (1).

In using the marked-line estimate take the **whole reduced
union** of the marks on the common refinement. Root selection
is only a lower bound on the degree of that union. It requires
no separately defined rational polynomial on the selected
subset. Nonvanishing at zero preserves the fractions under
further monomial substitutions. As usual the union has
negligible coefficient heights at any fixed finite stage,
and the conditional radical estimate and passage over finite
selections give the asserted costs.

## No loss between power endpoints on different linear sides

We now prove (2). At an earlier fork let the power endpoint
on its L branch give

    z=−1+Mξ,       ξ primitive of order 2h,       3∤M.

Let v=H(z) be a later fork on the main path, so H is a
composition of Q and T beginning with T₊ on z. The later
linear-side power endpoint would require

    v=−1+Nη,       η primitive of order 2k,       3∤N.

First compare z to the odd rational z*=−1+M. Their dyadic
distance order is t=ord₂(M)+1/h>1. Applying the same T to
two inputs congruent to one modulo two preserves such a
distance order, by factoring the difference. A Q of power
2^j increases it by exactly j−1, since at each squaring the
sum of the two inputs has order one. Both chains stay one
modulo two. Thus v differs from the rational H(z*) by a
nonintegral order with fractional part 1/h. Comparing to
the rational −1+N similarly gives fractional part 1/k.
These orders must be identical. Otherwise their smaller
one would be the order of the difference of two rationals.
Hence h=k. This also excludes v itself rational, so an
earlier side power cannot meet a later bare linear mark.

In the common cyclotomic field the automorphism ξ↦−ξ also
takes η to −η. Work at three, where this field is unramified.
The first T₊ sends the two conjugate inputs to equal residues
since

    P(−1+Mξ)−P(−1−Mξ)=−6Mξ.

The difference has order at least one. All subsequent maps
preserve this agreement. For T₋ note that both inputs are
integral with integral outputs, since the hypothesised root
is on both branches. Thus they reduce to −1 by P(X)≡(X+1)²
modulo three, and the difference gains a factor of three
before division. This applies also at the conjugate values,
whose integrality follows from the same monic inverse
equations. But the two final values differ by 2Nη, a unit.
This contradiction proves separation.

A mixed-side endpoint and a power-side endpoint cannot coincide
in either order. The earlier fork value is in the corresponding
cyclotomic field and the later value is obtained by a rational
polynomial. The sixth-root field is ramified at three whereas
the power field is unramified there, and the power field
contains i, absent from the sixth-root field. All linear marks
in (2) are assumed irreducible, so any later linear mark
after a T divergence has all its roots separate from the
earlier side by reflection. The main spine marks without any L
have full cost by (1). Thus only intersections of two mixed
side endpoints remain to be allowed for, and (1) costs at
most a half there. This proves (2).

## A persistent linear mark immediately after a T

Suppose z=T(v), where the preceding path from the seed uses
only Q,T. Include the case z=p with no earlier maps.
For each quadratic earlier than this final one, start its
critical output c=3/(4B) and follow the maps up to v. Assume
the resulting rationals are integral at three and reduce to

* zero or one when the last map is T₊,
* −1 when the last map is T₋.

These are precisely the critical-residue conditions used at
a mixed endpoint immediately after T in Runs27. Then z+1
is irreducible on all subdivisions of Runs27. For z=p use
OddChain13. Otherwise solve P(V)=−B_last. This quadratic
is irreducible by negativity of its discriminant.

At a last T₊, V reduces to a root of P(V)=−1 in the unramified
quadratic field at three. For every earlier quadratic inversion
the norm of its discriminant down to ℚ(V) is a nonzero rational
multiple of C−V, with C the propagated critical output, by the
minimal polynomial computation in Runs27 once downstream
degrees are full. Its residue norm without the multiplier
is P(C)+1≡−1. Thus this unit is nonsquare. A rational factor
of odd order already gives nonsquareness by valuation, and
one of even order is square locally since the residue degree
is two. At a last T₋ the discriminant −3(1+4J_last) has order
one. The inverse V has distance order 1/2 to −1, so C−V
has order 1/2 as well. A rational multiplier cannot turn it
into a square in this ramified quadratic field.

For the intervening power inversions choose V reducing to
zero at two, one of the two simple branches of P(V)=−B_last.
Until the first backwards Q all quadratic inversions have
nonbinary residue and are unramified locally. Indeed P sends
both binary elements to one, and the first input is zero.
Thus the first Q starts with distance order zero from one
and local index one. Thereafter the full-degree power and
unit-branch induction of Runs27 applies without change.
If no Q occurs, the seed roots are units in an unramified
completion. In either case the seed branches and trace test
of Runs27 give the required binomial irreducibility after
subdivision. This verifies the extra persistence assertion.

The tree theorem does not force a full mark to be visible,
or require that a visible proper factor have another one
of the displayed forms. It permits arbitrary height and
branching at the level of fixed finite selections, but
does not by itself rule out an infinite sequence of new
coordinates after splitting.

## Whole power runs out of the side branches

There is a useful continuation that does not require the
dyadic ramification index to persist through an affine map.
After the seed allow arbitrary earlier Q, T₊ and affine steps
with 3-unit denominators. If the **input** to a new power
mark is produced by

* a Q, or
* a T₊ immediately followed by L,

the entire new mark is persistent. Also allow an initial L
directly on the seed as the input map. In particular any
number of power steps after a T₊, L pair are allowed, even
when earlier visible branches have already used the same
pair. The extra condition in this paragraph excludes prior
T₋ maps other than the seed.

To prove this, use the rational norm of every inverse
radicand, in the manner of the last section of
[Paths27](Paths27.md). For an earlier Q use critical output
1/(2D), and for a quadratic use 3/(4B). Include the seed.
They are all integral at three, and remain integral through
the allowed later maps. Propagate each to the input of the
tested power. At a last Q its value C is a unit since each
residue has even power zero or one, and the critical output
of that Q is itself a unit. At a last pair T₊, L the T₊ sends
every residue to zero or one, and its own critical output is
zero modulo three. Adding one and dividing by M gives a unit.
At an initial L on the seed the seed critical residue is one,
also giving a unit.

If a power or quadratic inversion failed by a square, its
norm over the rationals would give C^h+1 a rational square
for h the tested power, by the monic minimal polynomial
at the critical output. The residue two is impossible.
All earlier denominators entering this norm are raised to
even powers. The inverse field contains i, excluding the
negative-four-times-fourth-power exception as well. This
proves every global degree by induction. At the seed the
absolute norm and dyadic unit branch of Paths27 apply,
since the tested mark is a power and the actual input is
odd. They exclude the even subdivision obstruction and leave
only cubes. The same seed trace calculation excludes those.
Thus a visible continuation gives the full power degree,
and a missing mark pays it in diffuse charge.

As a consequence, on the Q,T₊ spine of a finite tree one
can retain **all** successive even-exponent payments on
every eligible linear side, and include a terminal power
or mixed mark at each new endpoint. The realised full
marks on the power runs are irreducible, and (1) retains
at least half of each possibly reducible terminal if all
linear inputs are positive modulo three. Here the eligible
linear marks are those already known to persist, for example
by the preceding linear criterion or at the seed. Distinct
paths may have different lengths and cofactors.

## Finite controls

For X indeterminate I used the seed P(X)/3 and maps Q₂ with
D=1, T₊ with J=1 and L with M=2. For all words of lengths
one through four ending in Q or TL, plus the single L, all
54 resulting square endpoints were irreducible over ℚ.
For the separate sign comparison I took all words H of
lengths one through four on Q₂,T₊ beginning with T₊.
For each M,N in {2,4,8} and h,k in {2,4}, the two polynomials

    (X+1)^h + M^h,       (H(X)+1)^k + N^k

were coprime over ℚ in all 540 tests. These formal examples
do not assume realised prime values and do not test the
subdivision or limiting arguments.
