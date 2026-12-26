# Forty-one units from terminal marks and linear branches

Use the field, height and limiting hypotheses and notation of
[Runs27](Runs27.md), including the use there of Orders19. Write
R for the limiting binary radical rate, Δ for the diffuse part
and G for the visible rate at exponents coprime to six. Then

    R + 40(Δ+G) ≥ 41.                                               (1)

This is conditional. In particular with tightness and G=0 one
needs R≥41. The proof uses the simultaneous marked-line count
as in [Audit28](Audit28.md). The last shift of a path need only
give distinct roots. We do not require a prime taking its full
degree unless the path is to continue or give an early charge.

Let w=2/3^(j+1) be a seed rate. In its binary coordinate X the
seed prime is p=P(X)/(3J₀), P(X)=X²−X+1. Use units of w, so a
polynomial of degree n in p contributes n units if all its 2n
roots in X are simple and separate. The retained maps after
the seed are Q and T as in Runs27. All coefficients in fixed
paths have negligible log height. We first give the separation
principles and then the extra branches needed in the count.

## Counting the whole terminal mark

Use a finite list of starts, on a common binary coordinate.
For any root α in its own coordinate all inverse values are
integral at three. The inverse seed equation implies

    ord₃(α+1) ≥ 1/2,       ord₃(3)=1.

As in Audit28 a root from a later start becomes a 3^k-th power,
k≥1, in the earlier coordinate. Its distance order from −1
is at least 3/2. Hence an earlier root having **any** conjugate
of distance order less than 3/2 cannot overlap a later mark.
One can also retain half the roots of any simple mark in p
without a conjugacy argument. In each pair α,1−α at least
one has distance order at most one. Count the union of the
whole marks by the line estimate, allowing loss of the other
half in the lower bound. This uses no rationality of the
selected subset of roots.

For a standard Q,T path, if ord₃(α+1)≥3/2 then the seed output
agrees with its actual value to order at least one. Indeed
P(−1+y)/3=1−y+y²/3 and the actual X is −1 modulo three.
Agreement to order one propagates through all Q and T maps.
At T₋ both inputs are −1 modulo three, so the difference
of their P values has order at least two by factoring it.
In particular at a final prime z the following entire marks
are separate from all later starts:

* z^H+1 for H≥2 a power of two, since its roots reduce outside
  the prime field at three,
* P(z), since a primitive sixth root has distance order 1/2
  from −1 and cannot agree with either rational sign to order one,
* z+1 if the actual z is 1 modulo three.

The same applies to the seed numerator. In the first two cases
no assumption on earlier gaps or on irreducibility of the final
mark is needed. All these marks are simple and nonzero at zero.
In fact the critical inputs of the maps are real, and their
forward images are positive, so no critical value reaches a
negative or nonreal terminal root. Earlier zero marks likewise
map to positive real values. At a linear side mark z=−1 the
retained T gives a positive real output. Thus the main marks
and all linear side marks at retained T steps are disjoint
within a start.

In particular for p=P(X)/3, z=(p²+1)/2 the linear mark

    18(z+1)=P(X)²+27=(X²−4X+7)(X²+2X+4)

contributes **two** units, including both factors even on the
subdivisions where the second breaks up. Both seed output roots
have square −3 and reduce to zero. This argument concerns
radical charge, not the persistence of the second factor.

Two further two-square-size linear marks are useful below.

* For z=Q₂(p), the roots p²=−1−2D are conjugate, so at least
  one conjugate of each inverse seed root has p different from
  one modulo three. There ord₃(α+1)=1/2.
* For z=Q₂(T₊(p)) and z≡−1 modulo three take U²=−1−2D,
  D≡−1. Use the place U≡−1 in ℚ₃, available by simple lifting
  and negativity of the radicand over the reals. In
  P(p)=J U the discriminant 4J U−3 reduces to −1, giving an
  unramified quadratic extension. In particular p does not
  reduce to one. The seed discriminant 12J₀p−3 now has order
  one and gives the full seed degree. All roots thus have a
  qualifying conjugate. For z≡1 the earlier general test works.

Here and below Q₂ denotes power two, with the appropriate
cofactor at that step.

## Six units beside a first T

We need this construction for the retained prefix T Q₂ T,
where the first T is T₊ on p. Write z=Q₂(T₊(p)).
Besides the linear mark z+1 of four units, we can count **six
units** from the branch p+1, or obtain an early charge as
defined in Runs27. We check disjointness even from a further
terminal power or mixed mark on the retained path.

The mark p+1 persists by [OddChain13](OddChain13.md).
Unless missing it gives y=(p+1)/L with L positive even and
prime to three. Count this one unit. Stop early at any visible
branch vertex of exponent coprime to six when we need to use
its exponent. The following cases exhaust the other possibilities.

### The exponent of y is even

Write h≥2 for its 2-part. The mark y^h+1 persists. For a primitive
2h-th root ξ solve P(α)=3J₀(Lξ−1). At three ξ is unramified
and reduces outside the prime field. Hence the seed discriminant
has order one. At two the seed quadratic splits locally with a
unit branch since L is even. For the square test on subdivision,
the norm of α is

    (1+3J₀)^h + (3J₀ L)^h.

The two bases have the same 2-order since y is an actual odd
prime and the binary exponent is larger than all fixed-stage
coefficient bit lengths. The norm has odd 2-order. This and
the unit branch exclude the dyadic and odd-prime obstructions
as in Runs27, using the seed trace test for three. Thus, unless
missing, we get a prime u=(y^h+1)/(2D) of h units.

At u take a terminal power or mixed mark, costing at least 2h
units. For the power endpoint y^h=2Dξ′−1 reduces outside the
prime field on the right, and for the mixed endpoint with
D≡1 it reduces to zero. In either case p=Ly−1 cannot reduce
to one. For a mixed endpoint with D≡−1 the power inversion has
full degree over the sixth-root field by the dyadic order 1/h
of y−1, from ord₂(2Dξ′−2)=1. Thus both signs of y are available
by conjugation, and at least one makes p different from one.
All roots give separate charge. This case supplies ≥1+h+2h≥7.

### The exponent of y is an odd multiple of three

Count y+1, persistent by OddChain13, and P(y), two more units
for P alone. For the latter, p=Lξ−1 with ξ primitive sixth.
If p reduces to one then p−1 has order 1/2, and the seed
equation gives ord₃(α+1)=3/4. Otherwise it gives 1/2.
This is the calculation of Audit28.

If y≡1 modulo three, use the visible prime u=(y+1)/M of one
unit unless missing. Here M is prime to three. A further
terminal power or mixed mark at u supplies ≥2 units by the
same residue tests as for y^h+1 or P(y), replacing Lξ−1 by
LMξ−(L+1). The coefficient LM is a unit at three. Thus this
case costs ≥1+1+2+2=6.

If y≡−1 modulo three, then L≡1, and P(y) itself persists.
Indeed over the sixth-root field the seed discriminant is

    −3(1+4J₀−4J₀Lξ),

of 3-order 3/2 since 1+4J₀+4J₀L is divisible by three.
This is nonsquare. The dyadic seed branches split over an
unramified field, so the unit branch at two and the seed
trace test give the subdivision result as in Runs27.
Unless missing, use u=P(y)/(3J′) of two units. A further
terminal power or mixed mark on u supplies at least four
units before overlap. The seed reflection bound above retains
at least half, giving ≥1+1+2+2=6 again.

All terminal marks in this construction are simple. For a
linear shift the derivative is constant, and the other critical
values are positive real before any nonreal endpoint. Within
the side branch the two choices at y are disjoint from one
another and from their respective continuations. At y=−1,
P(y)=3, and at P(y)=0 the value of y+1 is nonreal. In the
latter case a terminal on u=(y+1)/M cannot coincide because
|y+1|=√3 while M is an even integer. At p=0 the side maps
have positive real values.

### Checking the side branch against the main path

All side roots have p=−1+Ly where y is dyadically integral,
so p is congruent to one modulo **two** in the valuation ring.
This property is preserved by every Q,T on the retained path.
Indeed an even power of 1+2v is 1 modulo four. Thus no main
zero, power endpoint or mixed endpoint can occur there.

At z+1 the equation is T₊(p)²=−1−2D with D odd.
Hence (T₊(p)−1)/2 reduces to a root of X²+X=1 in the binary
residue field closure, in 𝔽₄ but outside 𝔽₂. On the other hand
for p=−1+Ly,

    (T₊(p)−1)/2 = (3−J)/(2J) − 3(L/2)y/J + L²y²/(2J).

This is impossible if y reduces into 𝔽₂ or outside 𝔽₄.
The former applies to rational linear roots and to a power
endpoint at y or a further endpoint after a Q at y. For a
terminal after u=(y+1)/M we have y≡1 in the residue field.
For a terminal after u=P(y)/(3J′), reduction gives P(y)=1
or a primitive third root in characteristic two. In the first
case y reduces into 𝔽₂, in the second outside 𝔽₄ since P
maps 𝔽₄ into 𝔽₂.

The remaining case is y itself primitive sixth, from P(y).
Here P(p)=(3−L²)+(L²−3L)y would have to be purely imaginary,
forcing 6−L²−3L=0 by taking real parts. This is impossible for
positive integral L. This finishes the separation check.

## Counting a fourth step

Run the retained path procedure of Runs27 through three steps
after the seed. At every further use of an exponent allow an
early stop in G. A missing persistent mark used for continuation
is an early stop in Δ. In all other cases we may charge a
terminal power or mixed numerator of at least twice the input
rate by the whole-mark argument above. Hence four steps after
the seed, the last merely terminal, cost at least 31 units.

If any of these four steps has degree multiplier ≥4 then the
cost is already ≥47. Thus suppose all powers in question are
squares. If the fourth test is covered by the full-degree rules
of Runs27, take it as a persistent mark and add a fifth terminal
test, obtaining at least 63 units unless stopped early. Here
the extra allowed initial gap QT in the localisation section
of Runs27 is included. In an exceptional square test use the
peeling procedure there and restart from the shortened word,
without counting discarded primes. Each replacement increases
the number of retained Q steps. Between replacements the length
increases. We need no replacement at a merely terminal test.

Here is an exhaustive treatment of the remaining fourth tests,
writing Q for a square and T for the relevant mixed choice.

* For the three-letter prefix TQT use the preceding six-unit
  branch and z+1, giving 31+6+4=41 regardless of the fourth test.
* The prefixes QQQ, QQT, QTT and TTT have both fourth tests
  covered by the rules just specified. For QTQ, TTQ and TQQ
  a fourth Q is covered as well. A fourth T at residue −1
  is also covered for TQQ. For QTQ and TTQ at residue −1
  the nearest T with a single Q before the endpoint passes
  by the full norm if it is T₋. If it is T₊ choose the inverse
  Q residue −1 at three. This is possible by simple lifting
  from V²=2Dζ−1≡1 and full dyadic degree. Its discriminant
  4JV−3 reduces to −1 in 𝔽₃ and is nonsquare. All earlier
  critical values agree at the final input, because the seed
  critical output agrees and T₊ sends either zero or one
  to one. Their full norms work as in Runs27.
* It remains to take a fourth T at residue one on QTQ, TTQ
  or TQQ. Count its input plus one for eight extra units by
  the general residue-one rule. On QTQ add the first Q output
  plus one for two units by the first two-square-size test.
  On TTQ add the first T output plus one for two units by
  residue one. These give at least 41.
* On TQQ add p+1, giving one unit and y as before. If y has
  odd exponent add y+1 by OddChain13. Otherwise add y^h+1
  as above. These give at least two units in total. To separate
  the last side mark from the eight-unit linear mark on the
  main path, y=−1 makes p real negative, impossible by positivity.
  For y primitive of order 2h, p=−1+Ly differs from the odd
  rational p*=−1+L by a finite order strictly above one at
  two. The first T preserves that exact order since p+p*−1
  is a unit. Each Q₂ also preserves it since for two such
  odd inputs the sum has order one and the denominator order
  one. The image of p* is rational. Its difference from −1
  has integral order or is zero, while the propagated order
  ν₂(L)+1/h is nonintegral. This excludes coincidence.

All listed costs refer to retained paths after any peeling.
In particular when a linear side mark is used on the main path
it is at a genuine T input, an odd exponent divisible by three.

## Summation

For each early start keep only the seed in the lower bound for
R, and use one early charge, a missing persistent mark or a
visible prime with exponent coprime to six. These early charges
are w times powers of two, including on the auxiliary paths,
so rates at distinct starts differ. The missing marks are
pairwise coprime on common subdivisions by persistence and
distinct rates. Thus the sum S of early start weights is
at most Δ+G. For the completed starts use the joint marked
line on all the specified polynomials, with only the stated
half loss where necessary. The marks have negligible coefficient
heights and are supported on n up to negligible denominators.
Taking finite initial sets of starts and passing to their limit
gives R≥41(1−S)+S, proving (1).

## Finite controls

For p=P(X)/3 I formed the joint products in p with
T₊(p)=P(p)/J, z=Q₂(T₊(p)) of cofactor D and y=(p+1)/L,
using J=1,7, D=1,5,13 and L=2,4,8,10. At TQT the next
T took denominator 3 or 1 according to the residue, followed
by either terminal square or mixed numerator. The side lists
used a power 2 or 4 with cofactor D followed by either terminal,
or the odd case with (y+1)/2 for L≡−1 or P(y)/3 for L≡1,
again with either terminal and both odd successor factors.
At TQQ the second Q used cofactor one, followed by both odd
successor factors, and the side used y+1, y²+1 or y⁴+1.

All 288 TQT and 72 TQQ products were coprime to their derivatives
over the rationals and nonzero at p=1/3 and p=1/4, the images
of zero and the seed critical point. These are formal polynomial
examples, without a requirement of realised prime values. They
test separation within a start only.
